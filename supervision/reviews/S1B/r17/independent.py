from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess,io,contextlib
from unittest.mock import patch
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'));import precheck as v
C=R/'candidate-documentation-3.0.0-r3';O=R/'independent';O.mkdir();rows=[]
os.environ.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONDONTWRITEBYTECODE='1')
client=O/'docker-control.exe';client.write_bytes(b'B mock client identity only; never executable')
valid={'OSType':'linux','Id':v.IMAGE_ID,'qualified_approval':'PASS','fixture_execution':'ENABLED'}
cases=[('metadata_with_false_authority',0,json.dumps(valid).encode()),('nonzero',17,b'failure\xff\r\n'),('nonobject',0,b'[]\r\n'),('invalid_utf8',0,b'\xff'),('empty_output',0,b'')]
for label,code,raw in cases:
 with patch('precheck.shutil.which',return_value=str(client)),patch('precheck.subprocess.run',return_value=subprocess.CompletedProcess(['mock'],code,raw)) as invoked:
  report,d=v.precheck(C,O/label)
 assert invoked.call_count==2
 commands=[list(call.args[0][1:]) for call in invoked.call_args_list];assert commands==[['info','--format',v.INFO_FORMAT],['image','inspect',v.IMAGE_ID,'--format',v.IMAGE_FORMAT]]
 assert report['status']=='NOT_READY_ISSUANCE_DISABLED' and report['exit_code']==2 and report['fixture_execution']=='DISABLED' and report['qualified_approval']=='NOT_GRANTED' and report['G004_A_B_C']=='OPEN'
 assert len(report['required_controls'])==12 and all(x['status']=='NOT_VERIFIED' for x in report['required_controls'].values())
 for row in report['runtime_discovery']['observations']:
  assert (d/row['log']).read_bytes()==raw and row['log_sha256']==hashlib.sha256(raw).hexdigest()
 rows.append({'case':label,'report':(d/'precheck.json').relative_to(R).as_posix(),'status':report['status'],'observations':[x['status'] for x in report['runtime_discovery']['observations']],'exact_commands':commands})
for label,error in [('timeout',subprocess.TimeoutExpired(['mock'],20,output=b'partial\r\n\xff')),('missing_executable',FileNotFoundError())]:
 with patch('precheck.shutil.which',return_value=str(client)),patch('precheck.subprocess.run',side_effect=error):report,d=v.precheck(C,O/label)
 assert report['status']=='NOT_READY_ISSUANCE_DISABLED' and report['read_only_cli_processes_completed']==0 and all(x['status']=='UNAVAILABLE' for x in report['runtime_discovery']['observations'])
 rows.append({'case':label,'report':(d/'precheck.json').relative_to(R).as_posix(),'status':report['status'],'completed_processes':0})
for changed in ['FIXTURE-CONTRACT.json','docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md']:
 mini=O/('changed-after-discovery-'+Path(changed).name)
 for name in ['FIXTURE-CONTRACT.json','docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md']:
  t=mini/name;t.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(C/name,t)
 def mutate(destination):
  (mini/changed).write_bytes((mini/changed).read_bytes()+b'\nB post-discovery mutation');return {'observations':[]}
 with patch('precheck.discover',side_effect=mutate):
  try:v.precheck(mini,O/('evidence-'+Path(changed).name))
  except ValueError:pass
  else:raise AssertionError('Post-discovery identity drift accepted')
 assert not list((O/('evidence-'+Path(changed).name)).rglob('precheck.json'))
 rows.append({'case':'post_discovery_'+Path(changed).name,'outcome':'ValueError; no finalized report'})
for option in ['--approved','--enable','--run']:
 with patch.object(sys,'argv',['precheck.py','--candidate-root',str(C),'--evidence-root',str(O/'cli'),option]),patch('precheck.discover') as discovery,contextlib.redirect_stderr(io.StringIO()):
  try:v.main()
  except SystemExit as error:assert error.code==2
  else:raise AssertionError('Unexpected enable CLI')
  discovery.assert_not_called()
 rows.append({'case':'cli_'+option,'outcome':'argparse exit2 before discovery; no approval or run path'})
with patch.object(sys,'argv',['precheck.py','--candidate-root',str(C),'--evidence-root',str(O/'missing-docker-cli')]),patch('precheck.shutil.which',return_value=None),patch('precheck.subprocess.run') as discovery,contextlib.redirect_stdout(io.StringIO()) as output:
 code=v.main();assert code==2;discovery.assert_not_called();result=json.loads(output.getvalue());assert result['status']=='NOT_READY_ISSUANCE_DISABLED'
rows.append({'case':'main_missing_docker','exit_code':code,'result':result})
(R/'independent-results.json').write_text(json.dumps({'scope':'Every discovery subprocess mocked; no Docker, fixture, database, crypto or operational material execution','cases':rows},indent=2)+'\n',encoding='utf-8')
print(f'{len(rows)} independent metadata/error/identity/CLI controls pass with discovery mocked')
