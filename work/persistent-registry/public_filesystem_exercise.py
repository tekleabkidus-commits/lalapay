"""Retained synthetic public files only. No runtime storage adapter or fixture fallback."""
from pathlib import Path
from datetime import datetime, timezone
from dataclasses import asdict, replace
import hashlib
import json
import platform
import sys
import threading

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'candidate-fixture'))
from test_resource_registry import MemoryStorage, REGISTRY, run, intent, observation
from resource_registry import RegistrationWriter
from registry_records import RegistryFailure, _encode_record, replay_records
from registry_filesystem import LinuxRegistryStorage

stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')
base=(ROOT/'evidence/registry-fs-tests').resolve()
assert base.is_relative_to(ROOT.resolve())
base.mkdir(exist_ok=True)
target=base/stamp
target.mkdir(exist_ok=False)
store=MemoryStorage(); writer=RegistrationWriter(REGISTRY,storage=store)
writer.register_run(run()); writer.acquisition_intent(intent()); writer.observe_identity(observation()); writer.close()
complete=store.files[REGISTRY]; lines=complete.splitlines(keepends=True)
last=replay_records(complete,REGISTRY).safe_records[-1]
conflict=_encode_record(REGISTRY,5,last.public_record_sha256,'identity.observation',asdict(replace(observation(),inode=21)))
samples={'complete':complete,'partial-tail':complete+conflict[:len(conflict)//2],
    'identity-conflict':complete+conflict,'unknown-tail':complete+b'{"synthetic_public_fault":true}\n',
    'whole-record-suffix-loss':b''.join(lines[:-1]),'empty-create-failure':b''}
results=[]
for label,raw in samples.items():
    path=target/(label+'.jsonl')
    with path.open('xb') as stream:stream.write(raw)
    before=path.read_bytes(); replay=replay_records(before,REGISTRY)
    assert replay.pending_ownership and replay.effect_authority=='NONE'
    assert replay.recovery_authority=='NONE_READ_ONLY_PENDING'
    assert path.read_bytes()==before
    try:
        with path.open('xb'):pass
    except FileExistsError:pass
    else:raise AssertionError('Exclusive synthetic create overwrote an existing file')
    assert path.read_bytes()==before
    results.append({'path':path.relative_to(ROOT).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),
        'disposition':replay.disposition,'safe_records':len(replay.safe_records),
        'pending_ownership':replay.pending_ownership,'identity_conflicts':list(replay.supplied_identity_conflicts),
        'tail_completeness':replay.tail_completeness,'unchanged_after_replay_and_denied_recreate':True})
assert results[1]['disposition']=='DAMAGED_OR_UNCERTAIN_PENDING'
assert results[2]['identity_conflicts']==['5'*32]
assert results[3]['disposition']=='DAMAGED_OR_UNCERTAIN_PENDING'
assert results[4]['safe_records']==3
barrier=threading.Barrier(2); outcomes=[]; failures=[]; shared=target/'exclusive-public-contender.txt'
def contender():
    try:
        barrier.wait(timeout=2)
        try:
            with shared.open('xb') as stream:stream.write(b'SYNTHETIC PUBLIC TEST ONLY\n')
            outcomes.append('CREATED')
        except FileExistsError:outcomes.append('EXISTING_DENIED')
    except Exception as error:failures.append(type(error).__name__)
threads=[threading.Thread(target=contender) for _ in range(2)]
for thread in threads:thread.start()
for thread in threads:thread.join(timeout=4)
assert not failures and not any(t.is_alive() for t in threads)
assert sorted(outcomes)==['CREATED','EXISTING_DENIED']
assert shared.read_bytes()==b'SYNTHETIC PUBLIC TEST ONLY\n'
# This exercise deliberately does not activate the Linux adapter on a supported host.
if sys.platform!='linux':
    try:LinuxRegistryStorage(target.as_posix(),owner_uid=1100).open_new('9'*32)
    except RegistryFailure as error:unsupported=str(error)
    else:raise AssertionError('Unsupported adapter did not deny')
    assert unsupported=='REGISTRY_LINUX_ADAPTER_UNAVAILABLE'
else:unsupported='NOT_RUN_EXPLICIT_TARGET_QUALIFICATION_REQUIRED'
assert not (target/('registry-'+'9'*32+'.jsonl')).exists()
report={'at_utc':datetime.now(timezone.utc).isoformat(),'platform':platform.platform(),'python':sys.version,
    'scope':'ACTUAL_HOST_PUBLIC_SCRATCH_READ_WRITE_ONLY_NO_LINUX_QUALIFICATION','directory':target.relative_to(ROOT).as_posix(),
    'files':results,'exclusive_create_outcomes':sorted(outcomes),'adapter_disposition':unsupported,
    'cleanup':'ALL_PUBLIC_TEST_FILES_RETAINED_NO_DELETE','linux_nofollow_permissions_fsync_flock_crash_qualification':'NOT_RUN',
    'operational_resources_or_material':'NONE','effect_authority':'NONE'}
out=target/'RESULTS.json'
out.write_bytes((json.dumps(report,indent=2)+'\n').encode())
print(json.dumps({'result':out.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),
    'synthetic_replay_cases':len(results),'exclusive_create':sorted(outcomes),'adapter':unsupported,'status':'PASS'}))
