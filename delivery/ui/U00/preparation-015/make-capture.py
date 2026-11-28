from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
reads=json.loads((OUT/'SOURCE-READS.json').read_text());records={r['unitId']:r for r in reads['records']}
aspects=[]
descriptions={
 'SRC071-U0034':'An explicit frozen action map covers the four declared local fixture states; full generated map/server CAS remain open.',
 'SRC071-U0035':'Submitted fixtures expose exact, customized and PNF local review entries only.',
 'SRC071-U0036':'The three other declared fixture states expose no financial review entry; no full-state-map acceptance.',
 'SRC071-U0037':'Exact local review restates requested amount/player/method and requires explicit verification.',
 'SRC071-U0038':'Supplied custom consequence strings, editable decimal draft, inline float/cap guidance and no financial derivation.',
 'SRC071-U0039':'PNF warning/optional note/local review; late manual entry remains a separately gated missing implementation.',
 'SRC071-U0040':'Stale/fresh supplied replacement and legal terminal invalidation; expiry applies only to awaiting detail, not submitted.',
 'SRC070-U0014':'No client financial arithmetic or authority; supplied type/delta/available/limits remain provisional data.',
 'SRC070-U0020':'New gallery copy is keyed with caller/default selection; approved language and delivery remain open.',
 'SRC079-U0013':'Visible labels, associated hints/errors, linked invalid-field summary and confirm consequence description.',
 'SRC079-U0019':'Declared local dialog cases exercised at390/800/1280; no actual device/orientation or full surface qualification.',
 'SRC079-U0021':'Expanded caller copy, logical existing layout and unchanged decimal/time display helpers.'}
for uid,description in descriptions.items():
 r=records[uid];aspects.append({**{k:v for k,v in r.items() if k!='acceptance'},'boundedPreparationAspect':description,'remainingOwnedGap':'FIELD-CONTRACT.md details missing generated state/projection/command/authority, late manual and production qualification joins.','wholeUnitAcceptance':'NOT_CLAIMED','semanticQueueMutation':'NONE'})
reg=ROOT/'implementation-playbook-1.0.1/registers'
(OUT/'SOURCE-CONTRACT.json').write_text(json.dumps({'sourceRelease':'2.1.0','planningRelease':'1.0.1','registerInputs':[{'path':(reg/n).relative_to(ROOT).as_posix(),'sha256':sha(reg/n)} for n in ['SOURCE-UNITS.csv','SOURCE-DOCUMENTS.csv']],'unitAspects':aspects,'qualifications':reads['qualifications'],'status':'TWELVE_BOUNDED_PREPARATION_ASPECTS_ONLY'},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
body=(OUT.parent/'preparation-014/capture-checkpoint.py').read_text()
body=body.replace('S2A-REQ-014','S2A-REQ-NEXT').replace('S2A-REQ-013','S2A-REQ-014').replace('S2A-REQ-NEXT','S2A-REQ-015')
body=body.replace('preparation-014','preparation-015').replace('20260909T045804Z','20260909T052150Z').replace('5a2beced0c8661c900bf801401a8d367346c774322c4c0852e2f32c21dbf3c0a','2ac88a106e5bf2bce6e26742d41d5c3a9d98dd2769662866471b8a148e5a1ab5').replace('Immutable014','Immutable015').replace("'88 passed'","'97 passed'")
a=body.index("work=FRONT/'.verification/");b=body.index('backup=',a)
body=body[:a]+'''for evidence in sorted(p for p in OUT.glob('20*') if p.is_dir()):
 work=FRONT/'.verification'/f'preparation-015-{evidence.name}'/'frontend'
 for rel,h in json.loads((evidence/'INPUT-MANIFEST.json').read_text()).items():
  assert sha(work/rel)==h
  p=evidence/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());aspects=source['unitAspects']
for r in source['registerInputs']:assert sha(ROOT/r['path'])==r['sha256']
for r in json.loads((OUT/'SOURCE-READS.json').read_text())['records']:assert sha(ROOT/r['path'])==r['fileSha256']
for name in ['B013-DISPOSITION.json','B014-DISPOSITION.json']:
 disposition=json.loads((OUT/name).read_text());report=ROOT/disposition['reportPath'];manifest=ROOT/disposition['manifestPath']
 assert sha(report)==disposition['reportSha256'] and sha(manifest)==disposition['manifestSha256']
 report_files=json.loads(manifest.read_text())['files'];assert len(report_files)==disposition['verifiedFiles']
 assert all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in report_files)
'''+body[b:]
body=body.replace('## REQ014 — existing child copy','## REQ015 — supplied deposit dialogs')
a=body.index('details={');b=body.index('records=[]; prefixes={}',a)
body=body[:a]+'''details={'':'Parent: source-defined deposit fixture reviews and B013/B014 dispositions; no U0 acceptance.','U0.01':'Twelve bounded aspects and30 exact context/source units; original queues/facts unchanged.','U0.02':'Editable consent, exact/custom/PNF reviews and supplied error/terminal states; more financial dialogs remain.','U0.03':'Four builds/artifacts/boundaries pass; dependencies/root CI unchanged.','U0.04':'Four-state local constants map and draft invalidation; full generated map/auth/intent/transport integration remains open.'}
'''+body[b:]
body=body.replace("'# Child-copy execution","'# Supplied deposit-dialog execution")
a=body.index("write(OUT/'NEXT-ACTION.md'");b=body.index('\ngit=subprocess.run',a)
body=body[:a]+"write(OUT/'NEXT-ACTION.md','# Next action\\n\\nB independently reviews immutable015, including unchanged earlier tests and new editable-context cases, source-supplied money semantics and state qualifications. A continues016 agent inventory reconciliation and remaining withdrawal/frozen/on-behalf/checkout dialogs, static metadata and other U0 gaps. Preserve all evidence/owner gates and never infer stage acceptance.\\n')"+body[b:]
body=body.replace('len(delta)==8 and len(inputs)==95','len(delta)==9 and len(inputs)==100')
body=body.replace("'B013Review':'PENDING','B014Review':'PENDING'","'B013Review':'PASS_SCOPED_NO_FINDINGS','B014Review':'PASS_SCOPED_NO_FINDINGS','B015Review':'PENDING'")
body=body.replace('selected.update(FRONT/p for p in inputs)',"selected.update([ROOT/'supervision/reviews/S2B/review-013/S2B-UI-013.md',ROOT/'supervision/reviews/S2B/review-013/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-014/S2B-UI-014.md',ROOT/'supervision/reviews/S2B/review-014/REPORT-MANIFEST.json'])\nselected.update(ROOT/r['path'] for r in json.loads((OUT/'SOURCE-READS.json').read_text())['records'])\nselected.update(FRONT/p for p in inputs)")
body=body.replace('Existing child copy, four exact source aspects, eight browser cases, B012 closure and ten paired appends','Supplied deposit reviews, editable consent, four-state map, twelve exact source aspects, nine browser cases, B013/B014 dispositions and ten paired appends')
a=body.index("write(REQ.parent/'S2A-REQ-015.md'");b=body.index('\nassert all(sha(REQ',a)
body=body[:a]+'''write(REQ.parent/'S2A-REQ-015.md',f"""# S2A-REQ-015 — supplied deposit dialogs

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,100 frontend inputs,nine deltas and{len(built)} artifacts. Review exact/custom/PNF local examples, supplied decimal consequences, edited draft/consent invalidation without native focus loss, stale/fresh/terminal handling and explicit four-state action map. Full state map/authority/intent/transport/late manual entry remain open. FIELD-CONTRACT maps fields and API owner joins; no route/preview DTO, policy or client financial arithmetic is invented. Submitted never auto-expires; awaiting detail alone may expire.

Prototype051250Z passes eight new cases/30units/clean install/checks. First canonical051543Z passes97browser/30units/all six commands with unchanged inputs, including new exact-review, console/page-error and native action-viewport assertions. Final two-file map delta is preserved in FINAL-ACTION-MAP; final052150Z again passes97browser/30units/all six commands with unchanged inputs. Both full input sets and raw histories are included. Twelve bounded aspects/30 exact source/context units and all ten normal record appends captured. Verified B013/B014 scoped passes appended by reference, including legacy immutability and reviewer-history qualifications. No whole-unit/192-fact/queue/stage acceptance; no new audit/independence/actual AT/device/IME/authenticated qualification. Separate016 reconciliation draft excluded. U0 NOT_GRANTED; A continues preparation.
""")
'''+body[b:]
(OUT/'capture-checkpoint.py').write_text(body,encoding='utf-8')
print(json.dumps({'sourceAspects':len(aspects),'capturer':'prepared; requires exact passing final inputs'}))
