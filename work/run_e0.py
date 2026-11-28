"""Capture exact local E0 commands without collecting environment secrets."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, platform, subprocess, sys, uuid

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT=Path(__file__).resolve().parents[1]
label,cwd=sys.argv[1:3]
argv=sys.argv[3:]
if argv[0]=='--': argv=argv[1:]
out=ROOT/'evidence/e0/resumed/commands'
out.mkdir(parents=True,exist_ok=True)
now=datetime.now(timezone.utc)
base=out/(now.strftime('%Y%m%dT%H%M%S')+'-'+label+'-'+uuid.uuid4().hex[:6])
app=ROOT/'application'
ignored={'vendor','node_modules','.git','storage','cache','__pycache__'}
snapshot={p.relative_to(app).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
          for p in app.rglob('*') if p.is_file() and not ignored.intersection(p.relative_to(app).parts)
          and not p.name.startswith('.env') and p.suffix not in {'.pyc','.log'}}
result=subprocess.run(argv,cwd=ROOT/cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf-8',errors='replace')
base.with_suffix('.log').write_bytes(result.stdout.encode('utf-8'))
record={'started_at_utc':now.isoformat(),'finished_at_utc':datetime.now(timezone.utc).isoformat(),
        'argv':argv,'cwd':str(ROOT/cwd),'exit_code':result.returncode,'platform':platform.platform(),
        'repository':'main; unborn HEAD; uncommitted files identified by snapshot',
        'application_sha256':snapshot,'log_sha256':hashlib.sha256(base.with_suffix('.log').read_bytes()).hexdigest(),
        'log_hash_basis':'raw bytes of the saved UTF-8 log',
        'evidence_class':'Local command execution; test output determines narrower scope; no deployment inferred'}
base.with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(result.stdout[-6000:])
print('Evidence:',base.relative_to(ROOT),'exit:',result.returncode)
sys.exit(result.returncode)
