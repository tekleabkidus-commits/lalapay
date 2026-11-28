from pathlib import Path
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;PB=ROOT/'implementation-playbook-1.0.1';U0=OUT.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(n,d):(OUT/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (OUT/'SOURCE-READS.json').exists()
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
selection={'domains/18':list(range(1,30)),'frontend/05':[4,7,9,12,18,21,33,35,37],'api/06':[7,9,13,15,19,21,22,23,25,27],'backend/07':[24,52],'api/09':[40]}
ids=[r['unit_id'] for r in units.values() if int(r['unit_id'].split('U')[-1]) in selection.get(r['doc_id'],[])]
rows=[];files={PB/'registers/SOURCE-UNITS.csv',PB/'registers/SOURCE-DOCUMENTS.csv'}
def verify(r):
 u=units[r['unitId']];p=PB/'reference/baseline-2.1.0'/docs[u['doc_id']]['source_path'];txt='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert sha(p)==docs[u['doc_id']]['sha256'] and txt==r['text']==u['text'] and hashlib.sha256(txt.encode()).hexdigest()==r['textSha256'];files.add(p)
for uid in ids:
 u=units[uid];p=PB/'reference/baseline-2.1.0'/docs[u['doc_id']]['source_path'];r={'unitId':uid,'docId':u['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(u['start_line']),'endLine':int(u['end_line']),'text':u['text'],'textSha256':u['text_sha256']};verify(r);rows.append(r)
inherited=[];contexts={r['unitId']:r for r in rows}
for prep,name,count in [('preparation-040','SOURCE-READS.json',52),('preparation-039','SOURCE-READS.json',113),('preparation-038','SOURCE-READS.json',81),('preparation-037','SOURCE-READS.json',91),('preparation-037','INHERITED-AUTHORITY.json',131)]:
 p=U0/prep/name;d=read(p);assert len(d['records'])==count;files.add(p)
 for r in d['records']:verify(r);contexts[r['unitId']]=r
 inherited.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'contexts':count,'meaning':'Previously fully read source contexts; current identities rejoined, not new whole-unit or effective-authority acceptance'})
planning=PB/'ui/U00/U0.01/PROMPT.md';files.add(planning);lines=planning.read_text(encoding='utf-8').splitlines();assert 'policy hashes are never product copy' in lines[64] and 'tokens stay private in api-client DTOs' in lines[66]
save('SOURCE-READS.json',{'records':rows,'inherited':inherited,'planningPrivacyRules':{'path':planning.relative_to(ROOT).as_posix(),'sha256':sha(planning),'lines':[{'line':65,'text':lines[64]},{'line':67,'text':lines[66]}]},'scope':'Full domains18 plus selected checkout frontend05/API06/TenantContext/session-error owner contexts, fully read during041 canonical waits and now exact rejoined. Raw frontend05U33 expired-session wording is retained and qualified by controlling domains18U9. No live session/embedding/support behavior or new source-unit acceptance.'})
save('SOURCE-INPUTS.json',{'files':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in sorted(files)],'capturedContexts':len(rows),'inheritedContexts':468,'uniqueContexts':len(contexts),'wholeUnitsAccepted':0,'semanticFactsAdded':0,'sourceVersion':'2.1.0','planning':'adopted1.0.1'})
print(json.dumps({'capturedContexts':len(rows),'inheritedContexts':468,'uniqueContexts':len(contexts),'status':'PASS_EXACT_SOURCE_IDENTITIES_ONLY'}))
