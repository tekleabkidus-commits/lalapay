import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import pg_host_probe as probe
import precheck

ROOT = Path(__file__).resolve().parents[1]
# Synthetic kernel text for parser regressions. Actual observations use the precheck CLI.
MATCHING = b"""uid=1102
gid=1102
groups=1102
Uid=1102:1102:1102:1102
Gid=1102:1102:1102:1102
CapInh=0000000000000000
CapPrm=0000000000000000
CapEff=0000000000000000
CapBnd=0000000000000000
CapAmb=0000000000000000
NoNewPrivs=1
Seccomp=2
core_limits=0:0:bytes
net_ifaces=lo
cgroup=0::/
memory.max=268435456
memory.swap.max=0
pids.max=32
visible_swap_entries=0
/=overlay:ro,relatime
/var/lib/postgresql/data=tmpfs:rw,nosuid,nodev,noexec,relatime
/run/postgresql=tmpfs:rw,nosuid,nodev,noexec,relatime
data_owner=1102:1102:700
socket_owner=1102:1102:700
"""


class HostProbeTests(unittest.TestCase):
    def test_unlimited_swap_mismatches_even_without_visible_devices(self):
        controls = probe.evaluate(MATCHING.replace(b'memory.swap.max=0', b'memory.swap.max=max'))
        self.assertEqual('OBSERVED_MISMATCH', controls['memory.swap.max']['status'])
        self.assertEqual('OBSERVED_MATCH', controls['visible_swap_entries']['status'])

    def test_mount_identity_privileges_limits_and_interfaces(self):
        for old, new, field in [
            (b'Uid=1102:1102:1102:1102', b'Uid=1102:1102:0:1102', 'Uid'),
            (b'groups=1102', b'groups=1102 0', 'groups'),
            (b'/=overlay:ro', b'/=overlay:rw', '/'),
            (b'/run/postgresql=tmpfs:', b'/run/postgresql=ext4:', '/run/postgresql'),
            (b'nodev,noexec', b'nodev,exec', '/var/lib/postgresql/data'),
            (b'nodev,noexec', b'nodev,noexec,exec', '/var/lib/postgresql/data'),
            (b'1102:1102:700', b'1102:1102:755', 'data_owner'),
            (b'0:0:bytes', b'0:unlimited:bytes', 'core_limits'),
            (b'net_ifaces=lo', b'net_ifaces=eth0,lo', 'net_ifaces'),
            (b'pids.max=32', b'pids.max=max', 'pids.max'),
            (b'CapEff=0000000000000000', b'CapEff=0000000000000001', 'CapEff'),
        ]:
            with self.subTest(field=field):
                self.assertEqual('OBSERVED_MISMATCH', probe.evaluate(MATCHING.replace(old,new))[field]['status'])

    def test_absence_and_unbound_cgroup_never_match(self):
        for old in (b'0::/', b'0::/child'):
            raw = MATCHING.replace(b'cgroup=0::/', b'cgroup=' + old).replace(b'memory.swap.max=0\n', b'')
            self.assertEqual('UNAVAILABLE', probe.evaluate(raw)['memory.swap.max']['status'])
        outside = probe.evaluate(MATCHING.replace(b'cgroup=0::/', b'cgroup=0::/child'))
        self.assertTrue(all(outside[k]['status']=='UNAVAILABLE' for k in ('pids.max','memory.max','memory.swap.max')))

    def test_duplicate_unknown_and_non_ascii_rejected(self):
        for extra in (b'uid=1102\n', b'extra=0\n', b'garbled\n', b'uid=\xff\n'):
            with self.assertRaises(ValueError):
                probe.evaluate(MATCHING + extra)

    def metadata(self, **overrides):
        return {'status':'OBSERVED_METADATA','metadata':{'Id':probe.SELECTED_ID,
                'RepoDigests':[probe.SELECTED_IMAGE], 'Os':'linux','Architecture':'amd64', **overrides}}

    def test_wrong_image_platform_or_digest_prevents_process(self):
        for change in ({'Id':'sha256:other'}, {'RepoDigests':[]}, {'RepoDigests':probe.SELECTED_IMAGE},
                       {'Os':'windows'}, {'Architecture':'arm64'}):
            with tempfile.TemporaryDirectory() as folder, self.subTest(change=change):
                with (patch('pg_host_probe.platform.system',return_value='Linux'),
                      patch('pg_host_probe.shutil.which', return_value=sys.executable),
                      patch('pg_host_probe.subprocess.run') as launch):
                    result=probe.collect(Path(folder),lambda *a,**kw:self.metadata(**change))
                self.assertEqual('UNAVAILABLE',result['status'])
                launch.assert_not_called()

    def test_complete_partial_and_error_evidence(self):
        with tempfile.TemporaryDirectory() as folder:
            for index, (rc, raw, expected) in enumerate([(0,MATCHING,'OBSERVED_CONTROLS_MATCH'),
                    (0,b'uid=1102\n','CONTROLS_UNSATISFIED'), (1,MATCHING,'UNAVAILABLE'),
                    (0,MATCHING+b'uid=1102\n','UNAVAILABLE')]):
                out=Path(folder)/str(index)
                out.mkdir()
                reply=subprocess.CompletedProcess([],rc,raw,b'warning')
                with (patch('pg_host_probe.platform.system',return_value='Linux'),
                      patch('pg_host_probe.shutil.which',return_value=sys.executable),
                      patch('pg_host_probe.subprocess.run',side_effect=[reply,subprocess.CompletedProcess([],0,b'',b'')]) as launch):
                    result=probe.collect(out, lambda *a,**kw:self.metadata())
                self.assertEqual(expected,result['status'])
                self.assertEqual('NOT_VERIFIED',result['host_attestation'])
                record=result['probe_command']
                self.assertEqual(rc,record['exit_code'])
                self.assertEqual(hashlib.sha256(raw).hexdigest(),record['stdout']['sha256'])
                self.assertEqual(b'warning',(out/record['stderr']['file']).read_bytes())
                self.assertEqual({'HOME','PATH','LANG'},set(launch.call_args.kwargs['env']))
                argv=record['argv']
                for arg in ('--host=unix:///var/run/docker.sock','--entrypoint=/usr/bin/timeout',
                            '--pull=never','--network=none','--read-only','--cap-drop=ALL','--user=1102:1102'):
                    self.assertIn(arg,argv)
                self.assertIn(probe.SELECTED_ID,argv)

    def test_cleanup_failure_never_promotes_matches_or_removes_unknown_resources(self):
        for rc, listing in [(1,b''), (0,b'wrong id or name\n')]:
            with tempfile.TemporaryDirectory() as folder:
                replies = [subprocess.CompletedProcess([],0,MATCHING,b''),
                           subprocess.CompletedProcess([],rc,listing,b'')]
                with (patch('pg_host_probe.platform.system',return_value='Linux'),
                      patch('pg_host_probe.shutil.which',return_value=sys.executable),
                      patch('pg_host_probe.subprocess.run',side_effect=replies) as launch):
                    result=probe.collect(Path(folder),lambda *a,**kw:self.metadata())
                self.assertEqual(2,launch.call_count)
                self.assertEqual('UNKNOWN',result['cleanup']['status'])
                self.assertEqual('UNAVAILABLE',result['status'])

    def test_timeout_only_removes_exact_label_and_name_by_full_id(self):
        token='a'*32
        container_id='b'*64
        name='lalapay-pg-probe-' + token
        listing=(container_id + ' ' + name + ' ' + token + '\n').encode()
        with tempfile.TemporaryDirectory() as folder:
            success=subprocess.CompletedProcess([],0,b'',b'')
            with (patch('pg_host_probe.platform.system',return_value='Linux'),
                  patch('pg_host_probe.shutil.which',return_value=sys.executable),
                  patch('pg_host_probe.uuid.uuid4') as uuid4,
                  patch('pg_host_probe.subprocess.run',side_effect=[subprocess.TimeoutExpired([],90),
                      subprocess.CompletedProcess([],0,listing,b''),success,success]) as launch):
                uuid4.return_value.hex=token
                result=probe.collect(Path(folder),lambda *a,**kw:self.metadata())
            self.assertEqual('TIMEOUT',result['probe_command']['error'])
            self.assertEqual('UNAVAILABLE',result['status'])
            self.assertEqual('ABSENT_AT_CHECK',result['cleanup']['status'])
            self.assertEqual(['container','rm','--force','--volumes',container_id],
                             launch.call_args_list[2].args[0][-5:])

    def test_opt_in_never_promotes_fixture_or_changes_default(self):
        candidate=ROOT/'candidate-documentation-3.0.0-r3'
        with (tempfile.TemporaryDirectory() as folder, patch('precheck.discover',return_value={'observations':[]}),
              patch('pg_host_probe.collect', return_value={'status':'OBSERVED_CONTROLS_MATCH'}) as collect):
            ordinary,_=precheck.precheck(candidate,Path(folder))
            collect.assert_not_called()
            self.assertNotIn('pg17_host_probe',ordinary)
            report,_=precheck.precheck(candidate,Path(folder),probe_host_controls=True)
        self.assertEqual(2,report['exit_code'])
        self.assertTrue(all(v['status']=='NOT_VERIFIED' for v in report['required_controls'].values()))
        self.assertFalse(report['fixture_process_or_service_started'])
        self.assertFalse(report['operational_material_generated'])
        self.assertEqual('OPEN',report['G004_A_B_C'])


if __name__=='__main__':
    unittest.main(verbosity=2)
