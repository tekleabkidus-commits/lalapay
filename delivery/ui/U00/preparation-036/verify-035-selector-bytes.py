from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;P=OUT.parent/'preparation-035'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
a=P/'prototype-20260909T193039Z/inputs/frontend/tests/browser/funding-proof.spec.ts';b=P/'prototype-20260909T193217Z/inputs/frontend/tests/browser/funding-proof.spec.ts'
assert sha(a)=='4a1750c5e967b135e6d0a58fcfd93b9650394cf7b57d988bad268d2e2e1a5c32' and sha(b)=='c81f44881d52b7d7b368ee574da076c5d56f2f465ac5440396481cd0a473f61e'
before=a.read_bytes();after=b.read_bytes();assert before.count(b'\n')==47 and before.count(b'\r\n')==0 and after.count(b'\r\n')==after.count(b'\n')==47
pattern=rb's\.getByText\(proofCopy\.([A-Za-z]+Body)';replacement=rb"s.locator(':scope > div > .notice').getByText(proofCopy.\1"
changed,count=re.subn(pattern,replacement,before);assert count==11 and changed.replace(b'\n',b'\r\n')==after
d={'status':'PASS_EXACT_RECONSTRUCTION','inputs':[{'sourcePath':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in [a,b]],'selectorChanges':11,'LFtoCRLF':47,'otherByteChanges':0,'qualification':'Own first execution verifies B035 provisional byte finding. Frozen035 selector-only phrasing described semantic selection scope; exact delta additionally serializes all47line endings. No product file changed between these two035 prototypes.'}
(OUT/'035-SELECTOR-BYTE-QUALIFICATION.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8');print(json.dumps(d))
