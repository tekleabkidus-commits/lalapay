"""Read-only source representation audit; structural classifications remain proposed."""
from pathlib import Path
import collections,csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
folders=['semantic-004','preparation-016','preparation-019','preparation-022','preparation-025','preparation-027'];facts=[];inputs=[]
for folder in folders:
 p=U0/folder/'FACT-LEDGER.json';facts+=json.loads(p.read_text())['facts'];inputs.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)})
assert len(facts)==689;named={f['source']['unitId'] for f in facts};assert len(named)==128
up=PB/'registers/SOURCE-UNITS.csv';dp=PB/'registers/SOURCE-DOCUMENTS.csv';rp=U0/'preparation-027/CURRENT-REPRESENTATION.json'
units={r['unit_id']:r for r in csv.DictReader(up.open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader(dp.open(encoding='utf-8-sig'))};rep=json.loads(rp.read_text())['units'];assert len(rep)==208
inputs += [{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in [up,dp,rp,Path(__file__).resolve()]];records=[];counts=collections.Counter()
for r in rep:
 uid=r['unitId']
 if uid in named:continue
 row=units[uid];d=docs[row['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];assert sha(p)==d['sha256'];text='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])]);assert text==row['text'] and hashlib.sha256(text.encode()).hexdigest()==row['text_sha256'];t=text.strip();kind='SUBSTANTIVE_PENDING'
 if t.startswith('---\ndoc_id:'):kind='SOURCE_METADATA'
 elif t.startswith('#'):kind='HEADING'
 elif t=='---':kind='SEPARATOR'
 elif uid in ['SRC071-U0012','SRC071-U0013','SRC073-U0030','SRC073-U0031']:kind='TABLE_HEADER_OR_SEPARATOR'
 elif t in ['**Actions by status:**','Format: page — data/filters — actions (permission) — notes.']:kind='STRUCTURAL_LABEL'
 counts[kind]+=1;records.append({'unitId':uid,'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':text,'textSha256':row['text_sha256'],'proposedClassification':kind,'classificationReview':'PENDING_B','wholeUnitAcceptance':'NOT_CLAIMED','implementationStatus':'OPEN','originalRepresentation':r['currentRepresentation']})
assert len(records)==80 and dict(counts)=={'SOURCE_METADATA':4,'HEADING':47,'SUBSTANTIVE_PENDING':19,'SEPARATOR':4,'TABLE_HEADER_OR_SEPARATOR':4,'STRUCTURAL_LABEL':2}
result={'base':'S2A-REQ-027','facts':689,'namedUnits':128,'totalSurfaceUnits':208,'unitsWithoutNamedFacts':80,'proposedCounts':dict(counts),'records':records,'inputs':inputs,'mutation':'NONE_TO_PRIOR_LEDGER_SOURCE_OR_QUEUE','qualification':'Explicit preliminary inventory classification only; no removal of source obligations, semantic/implementation acceptance or closed stage. Structural text retains source/navigation identity.19substantiveunits still require authored fact reconciliation.'}
(OUT/'REMAINDER-AUDIT.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({'unnamed':80,'proposedCounts':dict(counts),'status':'EXACT_SOURCE_IDENTITY_PROPOSED_CLASSIFICATION_ONLY'}))
