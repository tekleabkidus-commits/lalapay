from pathlib import Path
import json
OUT=Path(__file__).resolve().parent
contract=json.loads((OUT/'SOURCE-CONTRACT.json').read_text())
descriptions={
'SRC071-U0042':'Safe supplied reference/decimal/method/masked context and private versions; actual current-assignee reveal, timeline and handover details remain missing.',
'SRC071-U0044':'Two AGENT_ASSIGNED local entries; start changes a local notice only.',
'SRC071-U0045':'Two PROCESSING entries; issue includes already-paid warning, unpaid affirmation and payout-reference path.',
'SRC071-U0046':'Declared claimed/frozen cards are read-only and generic, without destination or staff investigation controls.',
'SRC071-U0047':'Nonblank real payout reference, supplied method hint, hard duplicate error/support and conditional missing-proof block; no Files integration.',
'SRC071-U0048':'Grouped native reason radios with configured outcomes, excluded non-agent/protected-invalid rows and renewed consent after supplied changes.',
'SRC070-U0014':'Exact supplied decimal display and consequence text; no financial arithmetic, routing, release or finality authority.',
'SRC070-U0015':'Private supplied versions invalidate review; mutation version payload and 409 auto-refetch remain unbound.',
'SRC070-U0020':'New copy catalog and semantic current result rendering; approved packs/delivery remain open.',
'SRC079-U0013':'Associated fields/hints/errors, linked whitespace-error summary and dialog/confirm consequence descriptions.',
'SRC079-U0019':'Declared issue/claim examples at390/800/1280 with native keyboard/action viewport checks; no actual device qualification.',
'SRC079-U0021':'Caller expansion with existing logical layout and unchanged exact-decimal formatting.'}
for row in contract['unitAspects']:row['boundedPreparationAspect']=descriptions[row['unitId']]
(OUT/'SOURCE-CONTRACT.json').write_text(json.dumps(contract,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
body=(OUT.parent/'preparation-015/capture-checkpoint.py').read_text()
body=body.replace('S2A-REQ-015','S2A-REQ-NEXT').replace('S2A-REQ-014','S2A-REQ-016').replace('S2A-REQ-NEXT','S2A-REQ-017')
body=body.replace('preparation-015','preparation-017').replace('20260909T052150Z','20260909T055549Z').replace('2ac88a106e5bf2bce6e26742d41d5c3a9d98dd2769662866471b8a148e5a1ab5','c90f1f02c60a9970e750b0f73a886a4f3c29651840cbb3e21584a4992bd27b13').replace('Immutable015','Immutable017').replace("'97 passed'","'107 passed'")
body=body.replace("['B013-DISPOSITION.json','B014-DISPOSITION.json']","['B015-DISPOSITION.json','B016-DISPOSITION.json']")
body=body.replace('## REQ015 — supplied deposit dialogs','## REQ017 — supplied withdrawal dialogs')
a=body.index('details={');b=body.index('records=[]; prefixes={}',a)
body=body[:a]+"details={'':'Parent: source-defined withdrawal fixture reviews and verified B015/B016 dispositions; no U0 acceptance.','U0.01':'Twelve bounded aspects/80 exact source units; B01697 interpretations scoped-pass;289 facts/57 units/151 unnamed units; implementation gaps OPEN.','U0.02':'Withdrawal reasons, unpaid/claim dialogs, keyed copy and private versions; more financial dialogs remain.','U0.03':'Four builds/artifacts/boundaries pass; dependencies/root CI unchanged.','U0.04':'Four-state local action map, stale/scope/reason invalidation; generated map/auth/intent/transport remain open.'}\n"+body[b:]
body=body.replace('# Supplied deposit-dialog execution','# Supplied withdrawal-dialog execution')
a=body.index("write(OUT/'NEXT-ACTION.md'");b=body.index('\ngit=subprocess.run',a)
body=body[:a]+"write(OUT/'NEXT-ACTION.md','# Next action\\n\\nB independently reviews immutable017 source/code/tests, private versions, reason outcome/consent, missing-proof and scope states. A continues independent exact backoffice source reconciliation, then remaining frozen/on-behalf/checkout dialogs, static metadata and other U0 gaps. Preserve owner gates and never infer stage acceptance.\\n')\n"+body[b:]
body=body.replace('len(delta)==9 and len(inputs)==100','len(delta)==7 and len(inputs)==105')
body=body.replace("'B015Review':'PENDING'","'B015Review':'PASS_SCOPED_NO_FINDINGS','B016Review':'PASS_SCOPED_NAMED_INTERPRETATIONS_ONLY','B017Review':'PENDING'")
body=body.replace("selected.update(FRONT/p for p in inputs)","selected.update([ROOT/'supervision/reviews/S2B/review-015/S2B-UI-015.md',ROOT/'supervision/reviews/S2B/review-015/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-016/S2B-SEM-016.md',ROOT/'supervision/reviews/S2B/review-016/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-016/FACT-REVIEW.csv'])\nselected.update(FRONT/p for p in inputs)")
body=body.replace('Supplied deposit reviews, editable consent, four-state map, twelve exact source aspects, nine browser cases, B013/B014 dispositions and ten paired appends','Supplied withdrawal reviews, reason outcomes, private versions, four-state map, twelve exact source aspects, ten browser cases, B015/B016 dispositions and ten paired appends')
a=body.index("write(REQ.parent/'S2A-REQ-017.md'");b=body.index('\nassert all(sha(REQ',a)
body=body[:a]+'''write(REQ.parent/'S2A-REQ-017.md',f"""# S2A-REQ-017 — supplied withdrawal dialogs

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,105 frontend inputs,seven deltas and{len(built)} artifacts. Review grouped reason/outcome examples, assigned/processing action map, unpaid confirmation/payout-reference path, hard duplicate/missing-proof gates, private version/material-copy consent invalidation, editor focus and removed-scope/claimed/frozen privacy. FIELD-CONTRACT maps source facts and remaining owner joins. No transport, real reveal/Files policy, routing calculation or financial transition is invented.

Prototype054507Z passed ten new browser cases,30units,clean install and checks. Two explicit post-prototype copy strings changed: redirect exhaustion/no replacement leads to cancellation; required proof has no accepted attachment. INTEGRATION.json pins all seven deltas and those exact strings; canonical browser port only differs. Final055549Z passes107browser/30units/all six commands with unchanged inputs. Prototype/final exact inputs, raw histories and screenshots preserved. Twelve bounded aspects/80 exact context/source units and all ten normal record appends captured. B015/B016 scoped passes verified across1003/174 files; B016 all97 implementation statuses remain OPEN,289 facts across57/208 units and151 without named facts. Original192/37/171 records,967 queue and195 discrepancy remain unchanged; SEM004 stays paired with its agent-review attribution erratum. No whole-unit/stage/newaudit/independence/actual AT/device/IME/authenticated qualification. U0 NOT_GRANTED. A continues independent source preparation while B reviews this immutable packet.
""")
'''+body[b:]
(OUT/'capture-checkpoint.py').write_text(body,encoding='utf-8')
print(json.dumps({'sourceAspects':len(descriptions),'capturer':'prepared; final checks required'}))
