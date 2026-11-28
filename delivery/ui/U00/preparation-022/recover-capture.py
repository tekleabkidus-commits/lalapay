"""Preserve failed022 capture, flatten exact input copies for Windows transport, resume once."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
req=ROOT/'supervision/requests/S2A/S2A-REQ-022';partial=req.parent/'partial-022';owner=req.parent.resolve()
assert req.resolve().is_relative_to(owner) and partial.resolve().is_relative_to(owner) and req.exists() and not partial.exists() and not (req/'SNAPSHOT-MANIFEST.json').exists()
original=OUT/'capture-checkpoint.py';copy=OUT/'capture-first-attempt.py';assert not copy.exists();shutil.copyfile(original,copy)
partialFiles=[{'path':p.relative_to(req).as_posix(),'sha256':sha(p)} for p in req.rglob('*') if p.is_file()]
shutil.move(str(req),str(partial));assert all(sha(partial/r['path'])==r['sha256'] for r in partialFiles)
maps=[]
for run in sorted(OUT.glob('validation-*')):
 entries=json.loads((run/'INPUT-MANIFEST.json').read_text());mapping=[]
 for i,row in enumerate(entries):
  source=run/'inputs'/row['path'];assert sha(source)==row['sha256']
  target=run/'input-bytes'/f'{i:03d}.bin';target.parent.mkdir(exist_ok=True);shutil.copyfile(source,target)
  mapping.append({**row,'archivePath':target.relative_to(run).as_posix(),'originalArchivePath':source.relative_to(run).as_posix()})
 (run/'INPUT-ARCHIVE-MAP.json').write_text(json.dumps(mapping,indent=2)+'\n',encoding='utf-8');maps.append({'run':run.name,'mapSha256':sha(run/'INPUT-ARCHIVE-MAP.json')})
feedback=ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md';assert feedback.exists()
note='''

REQ022 capture recovery qualification: the first capturer appended all ten records and copied part of the snapshot, then Python copyfile failed with FileNotFoundError at a deeply nested archived domains24 path exceeding ordinary Windows path handling. No manifest or review request was published. The incomplete request directory is preserved as supervision/requests/S2A/partial-022, with its exact entries in CAPTURE-RECOVERY.json. The original capturer remains capture-first-attempt.py. Original validation input/output/result files stay unchanged; short input-bytes copies plus INPUT-ARCHIVE-MAP preserve each exact input in the final transport packet. The path failure is a producer packaging failure, not a source or software test failure. The tool reported traceback is recorded as a qualified excerpt; no independent full raw command stream was captured for that first invocation. Resume reuses the existing append blocks and adds this qualification, without repeating them.

User feedback scope: after opening the lead's stable REQ020 sample viewer at http://127.0.0.1:4870/, the user said exactly “all good”, recorded in supervision/previews/ui-review-020/USER-FEEDBACK.md. Continue the current visual direction; no visual change was requested. No particular inspected screen/viewport, requirement closure, accessibility/integration qualification, B021 closure or U0 acceptance is inferred. The lead-owned port4870 viewer remains untouched.
'''
records=json.loads((OUT/'RECORD-PREFIXES.json').read_text());recordAfter={}
for rel,row in records.items():
 p=ROOT/rel;data=p.read_bytes();assert hashlib.sha256(data[:row['beforeBytes']]).hexdigest()==row['beforeSha256'] and data.count(b'## REQ022 ')==1
 with p.open('a',encoding='utf-8') as f:f.write(note)
 recordAfter[rel]={'bytes':p.stat().st_size,'sha256':sha(p)}
with (OUT/'EXECUTION.md').open('a',encoding='utf-8') as f:f.write(note)
(OUT/'CAPTURE-RECOVERY.json').write_text(json.dumps({'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'partialDirectory':partial.relative_to(ROOT).as_posix(),'partialFiles':partialFiles,'originalCapturerSha256':sha(copy),'validationArchiveMaps':maps,'recordsAfterRecoveryAppend':recordAfter,'userFeedbackPath':feedback.relative_to(ROOT).as_posix(),'userFeedbackSha256':sha(feedback),'failureToolExcerpt':'FileNotFoundError [Errno2] opening snapshot/delivery/ui/U00/preparation-022/validation-20260909T070908Z/inputs/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md during shutil.copyfile; no separately captured full raw stream.'},indent=2)+'\n',encoding='utf-8')
# Adapt the unfrozen capturer to reuse already-appended records and shortened transport copies.
s=original.read_text(encoding='utf-8').replace("assert all(sha(run/'inputs'/i['path'])==i['sha256'] for i in json.loads((run/'INPUT-MANIFEST.json').read_text()))","assert all(sha(run/i['archivePath'])==i['sha256'] for i in json.loads((run/'INPUT-ARCHIVE-MAP.json').read_text()))")
start=s.index("now=datetime.datetime.now(datetime.timezone.utc).isoformat()")
s=s[:start]+s[start:].replace("now=datetime.datetime.now(datetime.timezone.utc).isoformat()","now=json.loads((OUT/'CHECKPOINT-IDENTITY.json').read_text())['createdAt']",1)
start=s.index("records=[];prefixes={}");end=s.index("git=subprocess.run",start)
s=s[:start]+"recovery=json.loads((OUT/'CAPTURE-RECOVERY.json').read_text());records=[ROOT/p for p in recovery['recordsAfterRecoveryAppend']]\nassert all(sha(ROOT/p)==r['sha256'] for p,r in recovery['recordsAfterRecoveryAppend'].items())\n"+s[end:]
s=s.replace("p.is_file() and '__pycache__' not in p.parts)","p.is_file() and '__pycache__' not in p.parts and not any(parent.name.startswith('validation-') and 'inputs' in p.relative_to(parent).parts for parent in p.parents if parent!=OUT and parent.is_relative_to(OUT)))")
s=s.replace("REQ.mkdir(parents=True,exist_ok=False);entries=[]","selected.add(ROOT/recovery['userFeedbackPath'])\nREQ.mkdir(parents=True,exist_ok=False);entries=[]")
s=s.replace("All10records append facts/failures/gaps.","All10records append facts/failures/gaps plus first-capture Windows path-failure recovery and exact scoped user feedback all good. Exact per-validation input bytes use short archive maps; original manifests/results are unchanged.")
original.write_text(s,encoding='utf-8')
print(json.dumps({'preservedPartialFiles':len(partialFiles),'validationMaps':len(maps),'records':len(records),'resumableCapturer':str(original)}))
