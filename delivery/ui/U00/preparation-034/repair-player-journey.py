"""Correct only the submitted-versus-expiry source journey; preserve033 immutable originals."""
from pathlib import Path
import copy,hashlib,json,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;REPAIR=OUT/'role-repair'
BASE=ROOT/'supervision/requests/S2A/S2A-REQ-033';PREFIX='delivery/ui/U00/preparation-033/'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='d30ce5ad973a3ad4327f7c7361ce4a8e674dc26433f5563a626b5abed1bb6ba9';assert not REPAIR.exists()
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']};REPAIR.mkdir();(REPAIR/'baseline').mkdir();inputs=[]
for name in ['author-journeys.py','AUTHORED-JOURNEYS.json','JOURNEYS.json','SOURCE-READS.json']:
 p=BASE/'snapshot'/PREFIX/name;assert sha(p)==base[PREFIX+name];shutil.copyfile(p,REPAIR/'baseline'/name);inputs.append({'sourcePath':PREFIX+name,'archivePath':'baseline/'+name,'sha256':sha(p)})
old='Render Payment Submitted without the old expiry countdown, then authoritative exact/customized confirmation, PNF, expiry or safe error. Support remains reachable with the public reference.'
new='After accepted submission, render Payment Submitted without the old expiry countdown, then authoritative exact/customized confirmation, PNF or safe processing error; accepted submission stops payment-window expiry. Before accepted submission, an expired window uses the separate expiry and late-paid support path. If submission loses the expiry race, render the fresh authoritative expired state without first asserting Payment Submitted. Support remains reachable with the public reference; session end-of-life is a separate authority condition.'
author=(REPAIR/'baseline/author-journeys.py').read_text(encoding='utf-8');assert author.count(old)==1;author=author.replace(old,new);(REPAIR/'author-journeys.py').write_text(author,encoding='utf-8')
command=[sys.executable,'-X','utf8',str(REPAIR/'author-journeys.py')];run=subprocess.run(command,cwd=ROOT,capture_output=True);(REPAIR/'author.stdout.log').write_bytes(run.stdout);(REPAIR/'author.stderr.log').write_bytes(run.stderr);assert run.returncode==0
expected=json.loads((REPAIR/'baseline/AUTHORED-JOURNEYS.json').read_text(encoding='utf-8'));player=next(j for j in expected['records'] if j['actor']=='PLAYER');assert player['steps'][3]==old;player['steps'][3]=new
actual=json.loads((REPAIR/'AUTHORED-JOURNEYS.json').read_text(encoding='utf-8'));assert actual==expected and len(actual['records'])==12
journeys=json.loads((REPAIR/'baseline/JOURNEYS.json').read_text(encoding='utf-8'));before=copy.deepcopy(journeys);player=next(j for j in journeys['records'] if j['actor']=='PLAYER');assert player['steps'][3]==old;player['steps'][3]=new;save(REPAIR/'JOURNEYS.json',journeys)
for a,b in zip(before['records'],journeys['records']):
 if a['actor']!='PLAYER':assert a==b
 else:
  a['steps'][3]=new;assert a==b
contexts=json.loads((REPAIR/'baseline/SOURCE-READS.json').read_text(encoding='utf-8'))['contexts'];reads=[next(r for r in contexts if r['unitId']==uid) for uid in ['SRC074-U0018','SRC074-U0021','SRC056-U0009']]
for r in reads:
 p=ROOT/r['path'];text='\n'.join(p.read_text(encoding='utf-8').splitlines()[r['startLine']-1:r['endLine']]);assert sha(p)==r['sourceSha256'] and text==r['text'] and hashlib.sha256(text.encode()).hexdigest()==r['textSha256']
assert 'submission stops expiry' in reads[0]['text'];assert 'fresh session' in reads[2]['text']
save(REPAIR/'SOURCE-READS.json',{'contexts':reads,'meaning':'Three exact033 owner contexts; no new semantic ledger fact or runtime test.'})
save(REPAIR/'REPAIR-RESULT.json',{'status':'PASS_NARROW_SOURCE_REPAIR','review':'B033 provisional P2 player submitted/expiry finding, sealed report awaited separately','baseRequest':'S2A-REQ-033','baseManifestSha256':sha(BASE/'SNAPSHOT-MANIFEST.json'),'inputs':inputs,'command':command,'exitCode':run.returncode,'authorStdoutSha256':sha(REPAIR/'author.stdout.log'),'authorStderrSha256':sha(REPAIR/'author.stderr.log'),'changes':[{'artifact':n,'actor':'PLAYER','field':'steps[3]','before':old,'after':new} for n in ['author-journeys.py','AUTHORED-JOURNEYS.json','JOURNEYS.json']],'outputs':[{'path':n,'sha256':sha(REPAIR/n)} for n in ['author-journeys.py','AUTHORED-JOURNEYS.json','JOURNEYS.json','SOURCE-READS.json']],'unaffectedJourneys':11,'allOtherPlayerFieldsUnchanged':True,'sourceCases':['Pre-submission expired window: expiry/late-paid support','Accepted submission: waiting without expiry countdown; authoritative confirmation/PNF/error','Submit loses expiry race: fresh expired state without first claiming submitted','Session end-of-life: fresh session or tenant UI; reference never authenticates'],'qualification':'Source-only authored/generated repair. Original033 file and intermediate validation outputs remain frozen. No new software test, backend policy, endpoint or U0 acceptance. Existing representative-only coverage and all remaining row/branch/contract gaps are unchanged.'})
print(json.dumps({'status':'PASS_NARROW_SOURCE_REPAIR','correctedJourney':'UIJ-033-PLAYER-01','unchangedJourneys':11,'sourceContexts':3,'softwareTests':0}))
