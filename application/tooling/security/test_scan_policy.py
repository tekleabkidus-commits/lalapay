"""Deterministic result-policy/infrastructure controls; never represented as current advisory data."""
import copy,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from scan_policy import InvalidReport,composer_result,npm_result,gitleaks_result,aggregate
from install_gitleaks import scanner_profile
from scan_gates import PIN, secret_scan, source_partitions,files_in,run_command,scan_target,scan_git_scopes,expected_secret_detection

def npm_clean():
    return {'auditReportVersion':2,'vulnerabilities':{},'metadata':{'dependencies':{'total':2},
        'vulnerabilities':{'info':0,'low':0,'moderate':0,'high':0,'critical':0,'total':0}}}
def npm_finding(severity='high'):
    result=npm_clean();result['vulnerabilities']['synthetic-control']={'severity':severity,'via':['synthetic-advisory'],'nodes':['node_modules/synthetic-control']}
    result['metadata']['vulnerabilities'][severity]=1;result['metadata']['vulnerabilities']['total']=1
    return result
def secret_finding():
    return {'RuleID':'synthetic-rule','File':'synthetic.txt','StartLine':2,
        'Secret':'never-issued-sensitive-value','Match':'never-issued-sensitive-value','CommitMessage':'raw-context'}

class ScanPolicyTests(unittest.TestCase):
    def test_scanner_profile_preserves_windows_and_pins_linux_x64(self):
        for system, name in [('Windows','windows_x64.zip'), ('Linux','linux_x64.tar.gz')]:
            with self.subTest(system=system), patch('platform.system',return_value=system), patch('platform.machine',return_value='AMD64'):
                suffix,path,archive,executable=scanner_profile(PIN['gitleaks'])
                self.assertEqual(suffix,name)
                self.assertTrue(path.startswith('work/scans/tools/'))
                self.assertRegex(archive,r'^[a-f0-9]{64}$')
                self.assertRegex(executable,r'^[a-f0-9]{64}$')
        with patch('platform.machine',return_value='aarch64'), self.assertRaises(ValueError):
            scanner_profile(PIN['gitleaks'])

    def test_missing_frozen_reference_fails_and_retains_other_scopes(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            app=root/'application'
            app.mkdir()
            (app/'example.txt').write_text('public fixture')
            out=root/'evidence'
            out.mkdir()
            with (patch('scan_gates.gitleaks_tool',return_value=root/'unused'),
                  patch('scan_gates.scan_target',return_value={'name':'source-0','status':'COMMAND_PASSED'}) as target,
                  patch('scan_gates.scan_git_scopes',return_value=[]),
                  patch('scan_gates.secret_negative_control',return_value={'name':'seeded-secret-enforcement','status':'COMMAND_PASSED'})):
                rows=secret_scan(root,out)
            target.assert_called_once()
            status={row['name']:row['status'] for row in rows}
            self.assertEqual(status['frozen-frontend-reference'],'FAIL')
            for index in range(4):
                self.assertEqual(status[f'artifact-{index}'],'BLOCKED')
            self.assertEqual(aggregate(rows),'FAIL')

    def test_rejected_history_keeps_independently_scoped_diff(self):
        base='a'*40
        head='b'*40
        for name, expected in [('application/README.md','COMMAND_PASSED'), ('interactive-demo/README.md','BLOCKED')]:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                root=Path(directory);out=root/'out';out.mkdir()
                replies=[(0,head.encode(),{}),(0,b'interactive-demo/README.md\0',{}),
                         (0,base.encode(),{}),(0,name.encode()+b'\0',{}),(0,b'sample diff',{})]
                with (patch('scan_gates.shutil.which',return_value='git'),
                      patch('scan_gates.run_command',side_effect=replies) as invoke,
                      patch('scan_gates.guarded_secret_command',return_value={'status':'COMMAND_PASSED'}) as scan):
                    rows=scan_git_scopes(root,out,root/'unused',base)
                self.assertEqual([(r['name'],r['status']) for r in rows],
                                 [('repository-history','BLOCKED'),('diff',expected)])
                self.assertIn('--no-renames',invoke.call_args_list[3].args[0])
                if expected=='BLOCKED':
                    scan.assert_not_called()
                    self.assertEqual(invoke.call_count,4)
                else:
                    scan.assert_called_once()
                    self.assertEqual(scan.call_args.args[1],['stdin'])
                    self.assertEqual(scan.call_args.kwargs['input_bytes'],b'sample diff')

    def test_valid_actual_schemas_can_pass(self):
        self.assertEqual('COMMAND_PASSED',composer_result({'advisories':[],'abandoned':[]},0)['status'])
        self.assertEqual('COMMAND_PASSED',npm_result(npm_clean(),0)['status'])
        self.assertEqual('COMMAND_PASSED',gitleaks_result([],0)['status'])

    def test_explicit_fetch_error_or_absent_location_cannot_pass(self):
        fixture=npm_clean();fixture['error']={'code':'SYNTHETIC_FETCH_FAILURE'}
        with self.assertRaises(InvalidReport):npm_result(fixture,0)
        fixture=secret_finding();fixture['File']=''
        with self.assertRaises(InvalidReport):gitleaks_result([fixture],20)

    def test_valid_empty_stdin_filename_requires_explicit_hashed_stream_context(self):
        fixture=secret_finding();fixture['File']='';digest='a'*64
        result=gitleaks_result([fixture],20,stdin_sha256=digest)
        self.assertEqual(1,result['finding_count']);finding=result['findings'][0]
        self.assertEqual(('<stdin>','STDIN_STREAM_LINE',digest), (finding['file'],finding['location_kind'],finding['stream_sha256']))
        with self.assertRaises(InvalidReport):gitleaks_result([fixture],20)
        for invalid in ('',True,'x'*64,42):
            with self.assertRaises(InvalidReport):gitleaks_result([fixture],20,stdin_sha256=invalid)
        self.assertNotEqual(finding['location_fingerprint'],gitleaks_result([fixture],20,stdin_sha256='b'*64)['findings'][0]['location_fingerprint'])

    def test_seeded_enforcement_requires_actual_expected_finding_and_native_exit(self):
        positive={'status':'FAIL','scanner_started':True,'scanner_exit_code':20,'finding_count':1,'findings':[{'rule_id':'github-pat'}]}
        self.assertTrue(expected_secret_detection(positive))
        for override in ({'reason':'Malformed result','findings':[],'finding_count':0},{'scanner_exit_code':1},
                         {'scanner_exit_code':None},{'scanner_started':False},{'ignore_policy_failed':True},
                         {'finding_count':2},{'findings':[{'rule_id':'unexpected-rule'}]},{'status':'COMMAND_PASSED'}):
            self.assertFalse(expected_secret_detection({**positive,**override}))

    def test_every_reported_severity_blocks_without_an_exception(self):
        for severity in ('info','low','moderate','high','critical'):
            with self.subTest(severity=severity):self.assertEqual('FAIL',npm_result(npm_finding(severity),1)['status'])
        for severity in ('low','medium','moderate','high','critical',None):
            fixture={'advisories':{'synthetic/package':[{'advisoryId':'SYNTHETIC-ONLY','severity':severity}]},'abandoned':[]}
            self.assertEqual('FAIL',composer_result(fixture,1)['status'])

    def test_ignored_abandoned_and_unreachable_composer_data_cannot_be_clean(self):
        for key in ('advisories','ignored-advisories','abandoned'):
            fixture={'advisories':[],'abandoned':[],key:{'synthetic/package':[]}}
            with self.assertRaises(InvalidReport):composer_result(fixture,0)
        with self.assertRaises(InvalidReport):composer_result({'advisories':[],'abandoned':[],'unreachable-repositories':['synthetic']},0)

    def test_missing_malformed_or_inconsistent_results_fail_closed(self):
        for fixture in (None,[],{}, {'advisories':[]}):
            with self.assertRaises(InvalidReport):composer_result(fixture,0)
        for fixture in (None,[],{}, {'auditReportVersion':2}):
            with self.assertRaises(InvalidReport):npm_result(fixture,0)
        variants=[]
        for key in ('info','low','moderate','high','critical','total'):
            fixture=npm_clean();del fixture['metadata']['vulnerabilities'][key];variants.append(fixture)
        fixture=npm_clean();fixture['metadata']['dependencies']['total']=0;variants.append(fixture)
        fixture=npm_finding();fixture['vulnerabilities']['synthetic-control']['via']=[];variants.append(fixture)
        fixture=npm_clean();fixture['metadata']['vulnerabilities']['high']=1;variants.append(fixture)
        for fixture in variants:
            with self.assertRaises(InvalidReport):npm_result(fixture,0)
        for code in (1,2,20,124,None):
            with self.assertRaises(InvalidReport):npm_result(npm_clean(),code)

    def test_secret_projection_drops_matched_values_and_arbitrary_context(self):
        fixture=secret_finding();result=gitleaks_result([fixture],20);serialized=json.dumps(result)
        self.assertEqual('FAIL',result['status']);self.assertEqual(1,result['finding_count'])
        self.assertNotIn(fixture['Secret'],serialized);self.assertNotIn(fixture['CommitMessage'],serialized)
        self.assertEqual({'rule_id','file','line','location_fingerprint'},set(result['findings'][0]))

    def test_secret_exit_and_required_location_integrity(self):
        for fixture,code in [(None,0),({},0),([],20),([secret_finding()],0),([],1),([],124)]:
            with self.assertRaises(InvalidReport):gitleaks_result(fixture,code)
        for key in ('RuleID','File','StartLine'):
            fixture=secret_finding();del fixture[key]
            with self.assertRaises(InvalidReport):gitleaks_result([fixture],20)

    def test_failure_and_missing_scope_block_the_aggregate(self):
        self.assertEqual('FAIL',aggregate([]))
        for status in ('BLOCKED','NOT_RUN','SKIPPED','unknown'):
            self.assertEqual('BLOCKED',aggregate([{'status':'COMMAND_PASSED'},{'status':status}]))
        self.assertEqual('FAIL',aggregate([{'status':'BLOCKED'},npm_result(npm_finding(),1)]))
        self.assertEqual('FAIL',aggregate([{'status':'COMMAND_PASSED'},gitleaks_result([secret_finding()],20)]))

    def test_missing_scanner_is_a_failure_with_no_fake_findings(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);source=root/'synthetic.txt';source.write_text('no material')
            result=scan_target(root/'does-not-exist.exe',source,root,'missing-tool')
            self.assertEqual('FAIL',result['status'])
            record=json.loads((root/'missing-tool.command.json').read_text())
            self.assertEqual('FileNotFoundError',record['failure_type']);self.assertFalse(record['raw_output_retained'])

    def test_native_ignore_entries_fail_before_directory_file_or_git_commands(self):
        for directory_entry in (False,True):
            with tempfile.TemporaryDirectory() as directory:
                root=Path(directory);source=root/'source';source.mkdir();out=root/'out';out.mkdir()
                file=source/'synthetic.txt';file.write_text('public control')
                ignore=source/'.gitleaksignore'
                if directory_entry:ignore.mkdir()
                else:ignore.write_text('synthetic unauthorized fingerprint')
                with patch('scan_gates.run_command') as command:
                    for target in (source,file):
                        result=scan_target(root/'unused.exe',target,out,'native-'+target.name)
                        self.assertEqual('FAIL',result['status']);self.assertTrue(result['ignore_policy_failed'])
                        self.assertFalse(result['scanner_started'])
                    self.assertTrue(all(r['status']=='FAIL' for r in scan_git_scopes(source,out,root/'unused.exe',None)))
                command.assert_not_called();self.assertTrue(ignore.exists())

    def test_nonempty_controlled_ignore_and_ignore_created_during_scan_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);source=root/'source';source.mkdir();out=root/'out';out.mkdir()
            (source/'synthetic.txt').write_text('public control')
            def create_native(*args,**kwargs):
                (source/'.gitleaksignore').write_bytes(b'')
                return 0,b'[]',{}
            with patch('scan_gates.run_command',side_effect=create_native):
                result=scan_target(root/'unused.exe',source,out,'postcheck')
                self.assertEqual('FAIL',result['status']);self.assertTrue(result['scanner_started'])
                self.assertTrue(result['ignore_policy_failed'])
            other=root/'other';other.mkdir();(out/'empty.gitleaksignore').write_text('unauthorized control')
            with patch('scan_gates.run_command') as command:
                result=scan_target(root/'unused.exe',other,out,'controlled-ignore')
                self.assertEqual('FAIL',result['status']);self.assertFalse(result['scanner_started'])
                command.assert_not_called()

    def test_source_partitions_include_environment_files_and_only_exclude_generated_roots(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            for name in ('app','vendor','storage','bootstrap','app/.phpstan-cache'):(root/name).mkdir(parents=True,exist_ok=True)
            (root/'bootstrap/cache').mkdir();(root/'bootstrap/app.php').write_text('synthetic')
            (root/'.env').write_text('SYNTHETIC_ONLY=none');(root/'app/.phpstan-cache/source.py').write_text('source')
            parts=source_partitions(root)
            self.assertIn(root/'.env',parts);self.assertNotIn(root/'vendor',parts)
            self.assertNotIn(root/'bootstrap/cache',parts)
            self.assertIn(root/'app/.phpstan-cache/source.py',files_in(root/'app'))

if __name__=='__main__':unittest.main(verbosity=2)
