"""Post-freeze repair integrity receipt; no independent acceptance claim."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
def read(p):return (Path('\\\\?\\'+str(p.resolve())) if os.name=='nt' else p).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
frozen=ROOT/'supervision/requests/S1A/S1A-REQ-050';archive=ROOT/'outputs/LalaPay-E0-Secret-Scan-Repair-Checkpoint-050.zip'
argv=[sys.executable,'-B',str(frozen/'work/scan-ignore-repair/verify_package.py'),str(frozen),str(archive)]
child=subprocess.run(argv,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);assert child.returncode==0,child.stdout.decode(errors='replace')
receipt=json.loads(child.stdout);manifest=json.loads(read(frozen/'files-manifest.json'))
for row in manifest['files']:
    content=read(ROOT/row['path']);assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
archives=[]
for name,expected in [('LalaPay-Implementation-Playbook-1.0.1.zip','add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b'),
                      ('LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip','b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d')]:
    path=ROOT/'outputs'/name;assert sha(read(path))==expected;archives.append({'path':path.relative_to(ROOT).as_posix(),'sha256':expected})
receipt.update({'at_utc':datetime.now(timezone.utc).isoformat(),'current_members_verified':len(manifest['files']),
 'scope':'Author package integrity/all15 prefix preservation; SCN049-F01/F02 OPEN pending independent retest and lead verification.',
 'argv':argv,'raw_verifier_stdout_sha256':sha(child.stdout),'postfreeze_helper_sha256':sha(read(Path(__file__))),
 'corrected_101_archives_unchanged':archives})
out=ROOT/'evidence/e0/resumed/secret-scan-repair050-freeze-verification.json';assert not out.exists()
out.write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','members':receipt['members'],'zip_members':receipt['zip_members'],'live':receipt['live_prefixes'],
 'receipt':out.relative_to(ROOT).as_posix(),'receipt_sha256':sha(read(out))}))
