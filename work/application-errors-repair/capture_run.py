"""Capture repair inputs and raw command bytes, explicitly including the public example only."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,sys,uuid
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT=Path(__file__).resolve().parents[2]; APP=ROOT/'application'
label=sys.argv[1]; command=sys.argv[2:]; command=command[1:] if command[0]=='--' else command
excluded={'vendor','node_modules','storage','cache','.phpunit.cache','.phpstan-cache','.git','__pycache__'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def files():return [p for p in APP.rglob('*') if p.is_file() and not excluded.intersection(p.relative_to(APP).parts)
    and (not p.name.startswith('.env') or p.relative_to(APP).as_posix()=='.env.example') and p.suffix not in {'.pyc','.log'}]
assert sha(APP/'.env.example')=='464604db82e6fb659097ace370e64441101db982e30ed824e3771f8ed3faa433'
now=datetime.now(timezone.utc); out=Path(__file__).resolve().parent/'runs'/(now.strftime('%Y%m%dT%H%M%S')+'-'+label+'-'+uuid.uuid4().hex[:6])
out.mkdir(parents=True); before=[]
(out/'capture_run.py').write_bytes(Path(__file__).read_bytes())
extra=[]
for argument in command:
    candidate=(APP/argument).resolve()
    if candidate.is_file() and candidate.suffix=='.php' and candidate.is_relative_to(ROOT/'work/application-errors-repair'):
        target=out/'extra-inputs'/candidate.relative_to(ROOT)
        target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(candidate.read_bytes())
        extra.append({'path':candidate.relative_to(ROOT).as_posix(),'bytes':candidate.stat().st_size,'sha256':sha(candidate)})
for path in sorted(files()):
    name=path.relative_to(APP).as_posix(); data=path.read_bytes(); target=out/'inputs/application'/name
    target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    before.append({'path':'application/'+name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
process=subprocess.run(command,cwd=APP,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
(out/'command.log').write_bytes(process.stdout)
changed=[item['path'] for item in before if not (ROOT/item['path']).is_file() or sha(ROOT/item['path'])!=item['sha256']]
result={'started_at_utc':now.isoformat(),'finished_at_utc':datetime.now(timezone.utc).isoformat(),
 'argv':command,'cwd':str(APP),'exit_code':process.returncode,'files':before,'input_changes':changed,
 'log_sha256':sha(out/'command.log'),'log_hash_basis':'raw subprocess bytes saved without newline normalization',
 'public_example_explicitly_admitted':True,'other_env_files_excluded':True,'helper_sha256':sha(Path(__file__))}
result['extra_inputs']=extra
(out/'command.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(process.stdout.decode('utf-8',errors='replace')[-5000:])
print(json.dumps({'evidence':out.relative_to(ROOT).as_posix(),'exit_code':process.returncode,'input_changes':changed}))
sys.exit(process.returncode if not changed else 3)
