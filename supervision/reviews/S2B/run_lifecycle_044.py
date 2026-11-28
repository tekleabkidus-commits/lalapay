from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json, shutil, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parents[3]
out=root/'supervision/reviews/S2B/review-044'
work=out/'frontend'; logs=out/'independent-commands'
assert not logs.exists(), 'One-time independent run already exists'
logs.mkdir()
(logs/'RUNNER.py').write_bytes(Path(__file__).read_bytes())
mapping=json.loads((out/'PATH-MAP.json').read_text(encoding='utf-8'))
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'
target=out/catalog; target.parent.mkdir(parents=True,exist_ok=True)
target.write_bytes((out/'snapshot'/mapping[catalog]).read_bytes())
assert sha256(target.read_bytes()).hexdigest()=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
(out/'delivery/ui/U00').mkdir(parents=True,exist_ok=True)
cache=out/'npm-cache'
shutil.copytree(root/'supervision/reviews/S2B/review-041/npm-cache',cache)
baseline=json.loads((out/'FRONTEND-BASELINE.json').read_text(encoding='utf-8'))
def identities():
    return [{'path':e['path'],'actual':sha256((out/e['path']).read_bytes()).hexdigest(),'expected':e['sha256']} for e in baseline]
before=identities();assert all(e['actual']==e['expected'] for e in before)
(logs/'PRE-RUN.json').write_text(json.dumps(before,indent=2)+'\n',encoding='utf-8')
node=shutil.which('node');npm=shutil.which('npm');npx=shutil.which('npx')
commands=[
    [npm,'ci','--cache',str(cache),'--prefer-offline','--no-audit','--no-fund'],
    [node,'--input-type=module','-e',"for(const n of ['design-system','api-client','realtime-client','shared-utils']) console.log(import.meta.resolve('@lalapay/'+n));"],
    [npm,'run','typecheck'],[npm,'run','check:boundaries'],[npm,'test'],[npm,'run','build'],[npm,'run','check:artifacts'],
    [npx,'playwright','test','lifecycle-gallery.spec.ts','foundations.spec.ts','--grep','lifecycle|agent-portal|tabs keyboard|U0.04 visible']
]
results=[]
for i,command in enumerate(commands,1):
    start=datetime.now(timezone.utc).isoformat()
    proc=subprocess.run(command,cwd=work,capture_output=True)
    for suffix,data in [('stdout',proc.stdout),('stderr',proc.stderr)]: (logs/f'{i:02d}-{suffix}.log').write_bytes(data)
    row={'command':command,'cwd':str(work),'startedAt':start,'completedAt':datetime.now(timezone.utc).isoformat(),'exitCode':proc.returncode,'stdoutSha256':sha256(proc.stdout).hexdigest(),'stderrSha256':sha256(proc.stderr).hexdigest()}
    results.append(row);(logs/'COMMANDS.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8');print(json.dumps(row),flush=True)
    if proc.returncode:break
    if i==2:
        resolved=proc.stdout.decode('utf-8')
        assert all(work.as_posix()+'/packages/'+n+'/src/index.ts' in resolved for n in ['design-system','api-client','realtime-client','shared-utils']),resolved
after=identities();(logs/'POST-RUN.json').write_text(json.dumps(after,indent=2)+'\n',encoding='utf-8')
changed=[e for e in after if e['actual']!=e['expected']]
result={'status':'PASS_SCOPED' if len(results)==len(commands) and not any(e['exitCode'] for e in results) and not changed else 'INCOMPLETE_OR_FAILED','commandsCompleted':len(results),'sourceAndArtifactIdentities':164,'changed':changed,'scope':'Fresh reviewer npm install using copied download cache; local package resolution; types/boundaries/units/build/artifacts and only 17 affected browser cases.'}
(logs/'RESULT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result),flush=True)
sys.exit(0 if result['status']=='PASS_SCOPED' else 1)
