from pathlib import Path
import hashlib,json,shutil,subprocess,sys
R=Path(__file__).resolve().parent;A=R/'application';C=R/'public-example-control';assert not C.exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
names=['tests/Architecture/EnvironmentInventoryTest.php','docs/governance/environment-variables.json']+[p.relative_to(A).as_posix() for p in (A/'config').rglob('*.php')]
for n in names:
 target=C/'application'/n;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(A/n,target)
rows=[];original=sha(A/'.env.example');assert original=='464604db82e6fb659097ace370e64441101db982e30ed824e3771f8ed3faa433'
for present in (False,True):
 if present:shutil.copy2(A/'.env.example',C/'application/.env.example')
 label='present' if present else 'missing';argv=[sys.argv[1],str(A/'vendor/phpunit/phpunit/phpunit'),'--no-configuration','--bootstrap',str(A/'vendor/autoload.php'),'--fail-on-warning','--display-warnings','--do-not-cache-result',str(C/'application/tests/Architecture/EnvironmentInventoryTest.php')]
 p=subprocess.run(argv,cwd=C/'application',stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=C/(label+'.log');log.write_bytes(p.stdout)
 rows.append({'label':label,'argv':argv,'exit_code':p.returncode,'log_sha256':sha(log)})
 (C/'commands.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
 assert p.returncode==(0 if present else 1)
 assert (b'OK (1 test, 72 assertions)' if present else b'The public example is a required test/package input.') in p.stdout
 assert b'PHP Warning' not in p.stdout and b'WARNINGS!' not in p.stdout
assert sha(A/'.env.example')==original and all(sha(A/n)==sha(C/'application'/n) for n in names)
(C/'RESULT.json').write_text(json.dumps({'status':'PASS_EXPECTED_MISSING_FAILURE_AND_RESTORED_POSITIVE','commands':rows,'copied_inputs':[{'path':n,'sha256':sha(A/n)} for n in names],'public_example_sha256':original,'test_unchanged':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','commands':rows}))
