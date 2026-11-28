"""Run an explicit check with immutable numbered output and exact command evidence."""
from pathlib import Path
import sys
import subprocess
import hashlib
import json
from datetime import datetime,timezone

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT=Path(__file__).resolve().parents[2]
label,cwd=sys.argv[1:3]
args=sys.argv[3:]
if args[0]=='--': args=args[1:]
out=ROOT/'evidence/documentation-1.0.1/commands'
out.mkdir(parents=True,exist_ok=True)
index=len(list(out.glob('*.json')))+1
base=out/f'{index:03d}-{label}'
start=datetime.now(timezone.utc).isoformat()
directory=(ROOT/cwd).resolve()
identity={p.relative_to(directory).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
          for p in (directory/'authoring').glob('*') if p.is_file()} if (directory/'authoring').exists() else {}
result=subprocess.run(args,cwd=directory,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf-8',errors='replace')
base.with_suffix('.log').write_bytes(result.stdout.encode('utf-8'))
record={'started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'cwd':str(directory),
        'argv':args,'exit_code':result.returncode,'output':base.with_suffix('.log').relative_to(ROOT).as_posix(),
        'output_sha256':hashlib.sha256(base.with_suffix('.log').read_bytes()).hexdigest(),
        'output_hash_basis':'raw bytes of the saved UTF-8 log','authoring_snapshot':identity,
        'repository':'main; unborn HEAD; uncommitted files identified by hashes','evidence_class':'documentation tooling'}
base.with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(result.stdout[-7000:])
print('Evidence:',base.relative_to(ROOT),'exit:',result.returncode)
sys.exit(result.returncode)
