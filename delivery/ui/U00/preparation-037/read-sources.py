from pathlib import Path
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,d):(OUT/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (OUT/'SOURCE-READS.json').exists()
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
ids=[r['unit_id'] for r in units.values() if r['doc_id']=='domains/30']+['SRC072-U0052','SRC072-U0053','SRC072-U0054','SRC072-U0059','SRC125-U0041']+[f'SRC125-U{i:04}' for i in range(59,64)]+['SRC011-U0031','SRC011-U0035','SRC011-U0043']+[f'SRC011-U{i:04}' for i in range(46,57)]+[f'SRC011-U{i:04}' for i in range(61,65)]+['SRC044-U0011']
assert len(ids)==len(set(ids));reads=[]
def exact(uid):
 u=units[uid];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];txt='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert sha(p)==d['sha256'] and txt==u['text'] and hashlib.sha256(txt.encode()).hexdigest()==u['text_sha256']
 return {'unitId':uid,'docId':u['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(u['start_line']),'endLine':int(u['end_line']),'text':txt,'textSha256':u['text_sha256']}
for uid in ids:reads.append(exact(uid))
prior=OUT.parent/'preparation-033/SOURCE-READS.json';pd=json.loads(prior.read_text(encoding='utf-8'));priorRows=pd['contexts']
authority=[r for r in priorRows if r['unitId'].startswith('SRC135-')];assert len(authority)==131
for r in authority:
 e=exact(r['unitId']);assert r['text']==e['text'] and r['textSha256']==e['textSha256']
save('SOURCE-READS.json',{'records':reads,'scope':'Full domains30 plus selected exact frontend/API/security/obligation owner contexts; source-only journey supplement'})
save('INHERITED-AUTHORITY.json',{'sourcePath':prior.relative_to(ROOT).as_posix(),'sourceSha256':sha(prior),'security13Units':131,'records':authority,'meaning':'Full security13 authority text inherited from033 read/verified source work; all131 current file/register texts rejoined exactly. Not a fresh role-grant decision or whole-unit acceptance.'})
files={PB/'registers/SOURCE-UNITS.csv',PB/'registers/SOURCE-DOCUMENTS.csv',prior};files.update(ROOT/r['path'] for r in reads);files.update(ROOT/exact(r['unitId'])['path'] for r in authority)
save('SOURCE-INPUTS.json',{'files':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in sorted(files)],'newExactContexts':len(reads),'inheritedAuthorityContexts':131,'sourceVersion':'2.1.0','planning':'adopted1.0.1','semanticFactsAdded':0,'wholeUnitsAccepted':0})
print(json.dumps({'newExactContexts':len(reads),'inheritedSecurity13':131,'fullDomains30':62,'status':'PASS_EXACT_TEXT_AND_HASHES_ONLY'}))
