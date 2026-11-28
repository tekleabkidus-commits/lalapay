"""Post-freeze integrity receipt; no repair acceptance or database qualification."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
def read(p):return (Path('\\\\?\\'+str(p.resolve())) if os.name=='nt' else p).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
frozen=ROOT/'supervision/requests/S1A/S1A-REQ-048';archive=ROOT/'outputs/LalaPay-E0-Tenant-Mutation-Repair-Checkpoint-048.zip'
argv=[sys.executable,'-B',str(frozen/'work/tenant-write-repair/verify_package.py'),str(frozen),str(archive)]
child=subprocess.run(argv,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);assert child.returncode==0,child.stdout.decode(errors='replace')
receipt=json.loads(child.stdout);manifest=json.loads(read(frozen/'files-manifest.json'))
for row in manifest['files']:
    content=read(ROOT/row['path']);assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
receipt.update({'at_utc':datetime.now(timezone.utc).isoformat(),'current_members_verified':len(manifest['files']),
 'scope':'Author package integrity/all15 prefix preservation; DBP047-F01 independent retest pending; no database execution',
 'argv':argv,'raw_verifier_stdout_sha256':sha(child.stdout),'postfreeze_helper_sha256':sha(read(Path(__file__)))})
out=ROOT/'evidence/e0/resumed/tenant-mutation-repair048-freeze-verification.json';assert not out.exists()
out.write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','members':receipt['members'],'zip_members':receipt['zip_members'],'live':receipt['live_prefixes'],
 'receipt':out.relative_to(ROOT).as_posix(),'receipt_sha256':sha(read(out))}))
