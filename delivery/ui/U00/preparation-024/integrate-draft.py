from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';PROTOTYPE=OUT/'prototype-20260909T080535Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-023';inputs=json.loads((base/'snapshot/delivery/ui/U00/preparation-023/20260909T071821Z/INPUT-MANIFEST.json').read_text());assert len(inputs)==113 and all(sha(FRONT/p)==h for p,h in inputs.items())
r=json.loads((PROTOTYPE/'RESULTS.json').read_text());assert r['status']=='PROTOTYPE_PASS_ONLY' and not r['changedInputs'] and '20 passed' in (PROTOTYPE/'07-stdout.log').read_text() and '66 passed' in (PROTOTYPE/'04-stdout.log').read_text()
rows=json.loads((OUT/'DRAFT-IDENTITY.json').read_text())['files'];assert len(rows)==7
for row in rows:
 p=FRONT/row['path'];draft=OUT/'draft'/row['path'];prototype=PROTOTYPE/'inputs/frontend'/row['path'];assert sha(draft)==row['draftSha256'] and (not p.exists() if row['beforeSha256'] is None else sha(p)==row['beforeSha256'])
 if row['path']=='tests/browser/on-behalf-dialogs.spec.ts':assert prototype.read_text(encoding='utf-8').replace('127.0.0.1:4997','127.0.0.1:4320')==draft.read_text(encoding='utf-8')
 else:assert sha(prototype)==sha(draft)
for row in rows:
 p=FRONT/row['path'];p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OUT/'draft'/row['path'],p);assert sha(p)==row['draftSha256']
(OUT/'INTEGRATION.json').write_text(json.dumps({'base':'S2A-REQ-023','prototype':PROTOTYPE.name,'files':rows,'sixInputsByteIdenticalToPrototype':True,'seventhInputDifference':'Browser spec4997-to4320 only; prototype server port and extra config remain outside integration','changesBeyondSevenFiles':[]},indent=2)+'\n',encoding='utf-8')
old=json.loads((OUT/'DRAFT-IDENTITY-BEFORE-REFINEMENT.json').read_text())['files'];(OUT/'REFINEMENT-FINAL.json').write_text(json.dumps({'previousPassingPrototype':'prototype-20260909T080112Z','finalPassingPrototype':PROTOTYPE.name,'files':[{'path':row['path'],'beforeSha256':row['draftSha256'],'finalSha256':sha(OUT/'draft'/row['path'])} for row in old],'qualification':'REFINEMENT.json records the expiry/actor/hint edits before appending the extra cap-blocked rejection test; this record pins the final additional test. All executed inputs are independently archived per run.','browserCounts':'First16pass3selectorfail; second19pass; final20pass with one added rejection distinction case.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':len(rows),'expectedFrontendInputs':118,'expectedBrowserTests':146}))
