"""Demonstrate missing public fixture fails, then recover from the exact historical supplement."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(__file__).resolve().parent/'public-example-control'
PHP='C:/Users/Kidus/AppData/Local/Microsoft/WinGet/Packages/PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe/php.EXE'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not OUT.exists(); (OUT/'application/tests/Architecture').mkdir(parents=True)
inputs=[ROOT/'application/tests/Architecture/EnvironmentInventoryTest.php',
 ROOT/'application/docs/governance/environment-variables.json',*(ROOT/'application/config').rglob('*.php')]
rows=[]
for source in inputs:
    target=OUT/source.relative_to(ROOT);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(source.read_bytes())
    rows.append({'path':source.relative_to(ROOT).as_posix(),'sha256':sha(source),'bytes':source.stat().st_size})
commands=[]
for present in (False,True):
    label='present' if present else 'missing'
    if present:
        source=ROOT/'work/application-errors-repair/public-example/application/.env.example'
        assert sha(source)=='464604db82e6fb659097ace370e64441101db982e30ed824e3771f8ed3faa433'
        (OUT/'application/.env.example').write_bytes(source.read_bytes())
    xml=OUT/(label+'.xml')
    argv=[PHP,str(ROOT/'application/vendor/phpunit/phpunit/phpunit'),'--no-configuration','--bootstrap',
      str(ROOT/'application/vendor/autoload.php'),str(OUT/'application/tests/Architecture/EnvironmentInventoryTest.php'),
      '--display-warnings','--fail-on-warning','--do-not-cache-result','--log-junit',str(xml)]
    started=datetime.now(timezone.utc).isoformat()
    result=subprocess.run(argv,cwd=OUT/'application',stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log=OUT/(label+'.log');log.write_bytes(result.stdout)
    suite=ET.parse(xml).getroot().find('testsuite');assert suite is not None
    assert int(suite.attrib['tests'])==1 and int(suite.attrib['errors'])==0
    if present:
        assert result.returncode==0 and int(suite.attrib['failures'])==0
    else:
        assert result.returncode==1 and int(suite.attrib['failures'])==1
        assert b'The public example is a required test/package input.' in result.stdout
    assert b'PHP Warning' not in result.stdout and b'WARNINGS!' not in result.stdout
    commands.append({'label':label,'started_at_utc':started,'argv':argv,'exit_code':result.returncode,
      'expected_exit_code':0 if present else 1,'junit':suite.attrib,'log_sha256':sha(log),
      'scope':'Expected missing-input failure' if not present else 'Restored historically identified public fixture passes'})
(OUT/'RESULT.json').write_text(json.dumps({'status':'PASS_EXPECTED_NEGATIVE_AND_RESTORED_POSITIVE',
 'inputs':rows,'commands':commands,'source_test_modified_for_controls':False,
 'original_application_example_unchanged':sha(ROOT/'application/.env.example'),'helper_sha256':sha(Path(__file__))},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','commands':[{k:c[k] for k in ('label','exit_code','expected_exit_code','junit')} for c in commands]}))
