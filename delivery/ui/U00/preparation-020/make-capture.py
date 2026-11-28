from pathlib import Path
OUT=Path(__file__).resolve().parent
body=(OUT.parent/'preparation-017/capture-checkpoint.py').read_text()
body=body.replace('S2A-REQ-017','S2A-REQ-NEXT').replace('S2A-REQ-016','S2A-REQ-019').replace('S2A-REQ-NEXT','S2A-REQ-020')
body=body.replace('preparation-017','preparation-020').replace('20260909T055549Z','20260909T063544Z').replace('c90f1f02c60a9970e750b0f73a886a4f3c29651840cbb3e21584a4992bd27b13','352dace066488b2bcefbeb3a7d044d7e2d759c8ee33156c444b9e8e45bad5aad').replace('Immutable017','Immutable020').replace("'107 passed'","'122 passed'")
body=body.replace("['B015-DISPOSITION.json','B016-DISPOSITION.json']","['B018-DISPOSITION.json']")
body=body.replace('## REQ017 — supplied withdrawal dialogs','## REQ020 — staff frozen-review examples')
a=body.index('details={');b=body.index('records=[]; prefixes={}',a)
body=body[:a]+"details={'':'Parent: staff frozen-review local examples, B018 closures and honest copy-fallback test correction; no U0 acceptance.','U0.01':'Twelve bounded aspects/76exact source-context units;019150fact review pending and original measures preserved.','U0.02':'Three financial review kinds, pending/checker cards, evidence and current-copy gates; on-behalf/checkout and more source work remain.','U0.03':'Four builds/artifacts/boundaries pass;110inputs/8deltas; no dependency/rootCI change.','U0.04':'Local authority/subject/payload consistency examples only; generated map/real approval/MFA/Files/intent remain open.'}\n"+body[b:]
body=body.replace('# Supplied withdrawal-dialog execution','# Staff frozen-review execution')
a=body.index("write(OUT/'NEXT-ACTION.md'");b=body.index('\ngit=subprocess.run',a)
body=body[:a]+"write(OUT/'NEXT-ACTION.md','# Next action\\n\\nB reviews immutable020 staff frozen-review examples after its source019 review. A continues on-behalf/checkout and remaining exact source reconciliation/static metadata. Preserve local-only gates and all prior histories. No new interpretation, authenticated integration or U0 acceptance is inferred.\\n')\n"+body[b:]
body=body.replace('len(delta)==7 and len(inputs)==105','len(delta)==8 and len(inputs)==110')
body=body.replace("'B017Review':'PENDING'","'B017Review':'F01_F02_CLOSED_BY_B018','B018Retest':'PASS_SCOPED_F01_F02_CLOSED','B019Review':'PENDING','B020Review':'PENDING'")
body=body.replace("selected.update(FRONT/p for p in inputs)","selected.update([ROOT/'supervision/reviews/S2B/retest-018/S2B-UI-018.md',ROOT/'supervision/reviews/S2B/retest-018/REPORT-MANIFEST.json'])\nselected.update(FRONT/p for p in inputs)")
body=body.replace('Supplied withdrawal reviews, reason outcomes, private versions, four-state map, twelve exact source aspects, ten browser cases, B015/B016 dispositions and ten paired appends','Staff frozen-review trio, supplied pending/checker gates, twelve source aspects, thirteen new browser cases, B018 closures and two corrected fallback assertions')
a=body.index("write(REQ.parent/'S2A-REQ-020.md'");b=body.index('\nassert all(sha(REQ',a)
body=body[:a]+'''write(REQ.parent/'S2A-REQ-020.md',f"""# S2A-REQ-020 — staff frozen-review examples

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,110frontend inputs,eight deltas and{len(built)} artifacts. Review three financial proposal kinds with required evidence/notes/reason, PAID reference/duplicate guard, supplied pending/checker exact payload display, private current/MFA/permission/self/hash/closed guards, copy/draft consent invalidation and scope privacy. FIELD-CONTRACT keeps real approval/evidence/Files/authority and revoked-hold/full-cause paths open. All results remain local notices, with no optimistic approval/withdrawal/money changes.

Prototype063258Zall seven commandsPASS,16browser =13newfrozen+2corrected actual-empty-pack withdrawal cases+1unchanged claimed/frozen case selected bygrep. Generator initially expected15; actualextra explicitly preserved. Six integrated inputs byte-equal prototype; two browser files differ only4991to4320. Final063544Z122browser/30units/all six canonical checksPASS, changedInputs[]. B018 report56516bd35506fcdd750fbb5f8ffdba422287a86dd5afe2e02a0daee8186b4236 and manifest1193344bd56b89639bcee8f6a878d615ee258d6e5221ee4e42fd293d15d2ac98 verified791files: B017F01/F02CLOSED. Submitted018undefined-copy no-op and B's original2expectation failures/corrected2fallbackpasses remain qualified;020uses actualempty-pack events. Twelve bounded aspects/76exact source units, histories/screens and all ten normal appends captured. B019150fact reviewpending; no whole-unit/newaudit/actualAT/device/authenticated/stage qualification. U0NOT_GRANTED; A continues independent preparation.
""")
'''+body[b:]
(OUT/'capture-checkpoint.py').write_text(body,encoding='utf-8')
print('020 capturer prepared; requires exact passing final inputs and narrative')
