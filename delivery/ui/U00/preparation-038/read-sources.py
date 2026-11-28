from pathlib import Path
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;PB=ROOT/'implementation-playbook-1.0.1';U0=OUT.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(n,d):(OUT/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (OUT/'SOURCE-READS.json').exists()
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
ids=[r['unit_id'] for r in units.values() if r['doc_id'] in ['frontend/08','frontend/09']]+[f'SRC015-U{i:04}' for i in list(range(1,13))+[17,20,28,32,38,39,48]]
rows=[];files={PB/'registers/SOURCE-UNITS.csv',PB/'registers/SOURCE-DOCUMENTS.csv'}
for uid in ids:
 u=units[uid];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];txt='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert sha(p)==d['sha256'] and txt==u['text'] and hashlib.sha256(txt.encode()).hexdigest()==u['text_sha256'];files.add(p)
 rows.append({'unitId':uid,'docId':u['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(u['start_line']),'endLine':int(u['end_line']),'text':txt,'textSha256':u['text_sha256']})
inherited=[]
for name,key,count in [('SOURCE-READS.json','records',91),('INHERITED-AUTHORITY.json','records',131)]:
 p=U0/'preparation-037'/name;d=read(p);assert len(d[key])==count;files.add(p)
 for r in d[key]:
  u=units[r['unitId']];sp=PB/'reference/baseline-2.1.0'/docs[u['doc_id']]['source_path'];assert sha(sp)==docs[u['doc_id']]['sha256'] and r['text']==u['text'] and r['textSha256']==u['text_sha256'];files.add(sp)
 inherited.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'contexts':count,'meaning':'Previously fully read owner contexts, now exact source/register identity rejoined; no new semantic fact or whole-unit acceptance'})
planning=PB/'ui/U00/U0.01/PROMPT.md';files.add(planning);lines=planning.read_text(encoding='utf-8').splitlines();assert 'policy hashes are never product copy' in lines[64] and 'tokens stay private in api-client DTOs' in lines[66]
save('SOURCE-READS.json',{'records':rows,'inherited':inherited,'planningPrivacyRules':{'path':planning.relative_to(ROOT).as_posix(),'sha256':sha(planning),'lines':[{'line':65,'text':lines[64]},{'line':67,'text':lines[66]}]},'scope':'State/error/privacy constraints for the six source-only debt concepts; full frontend08/09 provide context, not new integration approval'})
save('SOURCE-INPUTS.json',{'files':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in sorted(files)],'newExactContexts':len(rows),'inheritedDebtContexts':91,'inheritedAuthorityContexts':131,'wholeUnitsAccepted':0,'semanticFactsAdded':0,'sourceVersion':'2.1.0','planning':'adopted1.0.1'})
print(json.dumps({'newExactContexts':len(rows),'inheritedDebt':91,'inheritedAuthority':131,'status':'PASS_EXACT_SOURCE_IDENTITIES_ONLY'}))
