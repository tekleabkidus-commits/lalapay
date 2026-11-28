from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil,sys,uuid
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'application/tooling/ci'))
import run_foundation as f
out=ROOT/'evidence/e0/E0.06'/('cache-repair-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:6])
app=out/'fixture/application';app.mkdir(parents=True,exist_ok=False)
(app/'app').mkdir();(app/'app/Harmless.php').write_bytes(b'<?php\nfinal class Harmless { public function answer(): int { return 1; } }\n')
shutil.copyfile(ROOT/'application/phpstan.neon',app/'phpstan.neon');(app/'composer.lock').write_bytes(b'{}\n')
php=shutil.which('php');assert php
stan=ROOT/'application/vendor/phpstan/phpstan/phpstan';phar=stan.with_suffix('.phar')
def hash_file(p):return hashlib.sha256(p.read_bytes()).hexdigest()
results=[]
for case in ['cold','warm','genuine_config_mutation']:
 lanes=[f.Lane(n,(sys.executable,'-c','pass'),app,'Synthetic runner control; no real '+n+' verification.') for n in f.REQUIRED]
 lanes[3]=f.Lane('static_analysis',(php,str(stan),'analyse','--configuration',str(app/'phpstan.neon'),'--no-progress','--memory-limit=1G'),app,'Actual installed PHPStan against one harmless class and unchanged configured cache path.')
 if case=='genuine_config_mutation':
  lanes[0]=f.Lane('documentation',(sys.executable,'-c','from pathlib import Path;p=Path("phpstan.neon");p.write_bytes(p.read_bytes()+b"# actual config mutation\\n")'),app,'Synthetic deliberate config mutation; no documentation validation.')
 with patch.object(f,'plan',return_value=lanes):code,run=f.run(app.parent,out/'runs')
 report=json.loads((run/'run.json').read_bytes());results.append({'case':case,'exit_code':code,'status':report['status'],'changes':report['changed_application_inputs'],'static_exit':report['results'][3]['exit_code'],'report':run.relative_to(ROOT).as_posix()+'/run.json'})
 assert report['results'][3]['exit_code']==0
 assert (code,report['changed_application_inputs'])==((1,['phpstan.neon']) if case=='genuine_config_mutation' else (0,[]))
 assert (app/'.phpstan-cache/resultCache.php').is_file()
record={'scope':'Actual PHPStan cold/warm generated cache plus genuine-config-mutation control; other nine lanes synthetic, no full-app/DB/security/hosted evidence.','results':results,'identities':{'runner':hash_file(ROOT/'application/tooling/ci/run_foundation.py'),'php':hash_file(Path(php)),'phpstan_launcher':hash_file(stan),'phpstan_phar':hash_file(phar),'source_config':hash_file(ROOT/'application/phpstan.neon')}}
(out/'results.json').write_bytes((json.dumps(record,indent=2)+'\n').encode());print(json.dumps(record,indent=2))
