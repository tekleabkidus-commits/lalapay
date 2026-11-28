"""Local command evidence with short content-addressed input paths; no database access."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, subprocess, sys, uuid
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / 'application'
BASE = Path(__file__).resolve().parent
EXCLUDED = {'vendor','node_modules','storage','cache','.phpunit.cache','.phpstan-cache','.git','__pycache__'}
def sha(data): return hashlib.sha256(data).hexdigest()
def publish_blob(data):
    digest=sha(data);directory=BASE/'blobs';directory.mkdir(parents=True,exist_ok=True)
    blob=directory/digest
    if blob.exists():
        assert blob.read_bytes()==data
        return digest
    temporary=directory/('.'+digest+'.'+uuid.uuid4().hex+'.tmp')
    temporary.write_bytes(data)
    try:
        # Same-volume hard-link creation publishes complete bytes atomically and
        # cannot replace an existing differing evidence object.
        try:os.link(temporary,blob)
        except FileExistsError:assert blob.read_bytes()==data
    finally:
        assert temporary.resolve().parent==directory.resolve()
        temporary.unlink()
    return digest
def snapshot():
    result = []
    for path in sorted(APP.rglob('*')):
        if not path.is_file(): continue
        rel = path.relative_to(APP)
        if EXCLUDED.intersection(rel.parts) or path.suffix in {'.pyc','.log'}: continue
        if path.name.startswith('.env') and rel.as_posix() != '.env.example': continue
        data = path.read_bytes(); digest = publish_blob(data)
        result.append({'path':'application/'+rel.as_posix(),'bytes':len(data),'sha256':digest})
    return result
if __name__ == '__main__':
    label, *command = sys.argv[1:]
    if command[0] == '--': command = command[1:]
    now = datetime.now(timezone.utc)
    out = BASE/'runs'/(now.strftime('%Y%m%dT%H%M%S')+'-'+label+'-'+uuid.uuid4().hex[:6])
    out.mkdir(parents=True)
    (out/'capture.py').write_bytes(Path(__file__).read_bytes())
    before = snapshot()
    (out/'inputs.json').write_text(json.dumps(before,indent=2)+'\n',encoding='utf-8')
    extra = []
    for argument in command:
        candidate = (APP/argument).resolve()
        if candidate.is_file() and candidate.is_relative_to(ROOT) and not candidate.is_relative_to(APP):
            data = candidate.read_bytes(); digest = publish_blob(data)
            extra.append({'path':candidate.relative_to(ROOT).as_posix(),'bytes':len(data),'sha256':digest})
    child = subprocess.run(command,cwd=APP,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (out/'command.log').write_bytes(child.stdout)
    after = snapshot()
    result = {'argv':command,'cwd':str(APP),'started_at_utc':now.isoformat(),
        'finished_at_utc':datetime.now(timezone.utc).isoformat(),'exit_code':child.returncode,
        'inputs_sha256':sha((out/'inputs.json').read_bytes()),'input_count':len(before),
        'inputs_unchanged':before==after,'after':after if before!=after else None,
        'log_sha256':sha(child.stdout),'hash_basis':'raw subprocess bytes',
        'public_example_admitted':True,'other_env_files_excluded':True,'extra_inputs':extra}
    (out/'command.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(child.stdout.decode('utf-8',errors='replace')[-3500:])
    print(json.dumps({'evidence':out.relative_to(ROOT).as_posix(),'exit_code':child.returncode,'inputs_unchanged':before==after}))
    sys.exit(child.returncode if before==after else 3)
