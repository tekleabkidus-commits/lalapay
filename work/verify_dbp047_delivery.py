"""Post-freeze receipt; never mutates the frozen packet or previous handoffs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,os,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
def read(path): return (Path('\\\\?\\'+str(path.resolve())) if os.name=='nt' else path).read_bytes()
def sha(data): return hashlib.sha256(data).hexdigest()
frozen=ROOT/'supervision/requests/S1A/S1A-REQ-047'
archive=ROOT/'outputs/LalaPay-E0-Tenant-Context-Database-Proof-Checkpoint-047.zip'
command=[sys.executable,'-B',str(frozen/'work/dbp/verify_package.py'),str(frozen),str(archive)]
run=subprocess.run(command,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
assert run.returncode==0,run.stdout.decode(errors='replace')
receipt=json.loads(run.stdout)
manifest=json.loads(read(frozen/'files-manifest.json'))
for row in manifest['files']:
    content=read(ROOT/row['path']); assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
receipt.update({'at_utc':datetime.now(timezone.utc).isoformat(),'current_members_verified':len(manifest['files']),
    'scope':'Author delivery integrity and all15 preservation; new047 independent review pending, actual DB NOT_RUN',
    'verification_argv':command,'raw_verifier_stdout_sha256':sha(run.stdout),
    'postfreeze_verifier_sha256':sha(read(Path(__file__)))})
out=ROOT/'evidence/e0/resumed/context-db-proof047-freeze-verification.json'
assert not out.exists();out.write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','members':receipt['frozen_members'],'zip_members':receipt['zip_members'],
    'all15':receipt['live_prefixes'],'receipt':out.relative_to(ROOT).as_posix(),'receipt_sha256':sha(read(out))}))
