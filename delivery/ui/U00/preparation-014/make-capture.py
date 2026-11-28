from pathlib import Path
OUT=Path(__file__).resolve().parent
body=(OUT.parent/'preparation-013/capture-checkpoint.py').read_text()
body=body.replace('S2A-REQ-013','S2A-REQ-NEXT').replace('S2A-REQ-012','S2A-REQ-013').replace('S2A-REQ-NEXT','S2A-REQ-014')
body=body.replace('preparation-013','preparation-014').replace('20260909T044131Z','20260909T045804Z').replace('371c32f59d774fa4b5ba1913c83a96aeea9904d2919b08ff62da0dd64f9736cc','5a2beced0c8661c900bf801401a8d367346c774322c4c0852e2f32c21dbf3c0a').replace('Immutable013','Immutable014').replace("'80 passed'","'88 passed'")
a=body.index('for uid,filename,aspect,gap in [');b=body.index('  row=units[uid]',a)
body=body[:a]+'''for uid,filename,aspect,gap in [
 ('SRC070-U0020','','Existing child catalogs accept caller packs and semantic results use current copy.','Static shell metadata, approved tenant packs and locale delivery remain open.'),
 ('SRC072-U0042','','Existing typed examples bind displayed consequences and reset consent when material copy changes.','No authenticated block/reversal/emergency, policy, audit or whole-unit acceptance.'),
 ('SRC079-U0019','','Expanded visible labels/hints/errors and consequence descriptions preserve semantic field identity.','No actual AT/device, authenticated validation or all-form qualification.'),
 ('SRC079-U0021','','Child expansion exercised at390/800/1280 with stable data and locale-independent decimal strings.','No new approved language, locale/timezone runtime or whole-unit acceptance.')]:
'''+body[b:]
body=body.replace('THREE_BOUNDED_PREPARATION_ASPECTS_ONLY','FOUR_BOUNDED_PREPARATION_ASPECTS_ONLY')
a=body.index("common=f'''");b=body.index('records=[]; prefixes={}',a)
body=body[:a]+'''common=f'\\n\\n## REQ014 — existing child copy, {now}\\n\\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+'\\n'
details={'':'Parent: existing child copy interfaces and named B012 closure only.','U0.01':'Four exact aspects; original facts, gaps and queues unchanged.','U0.02':'Child copy/consent/results verified; source-defined financial dialogs continue.','U0.03':'Four builds/artifacts/boundaries pass; no dependency/root CI change.','U0.04':'Semantic UI state preserved; helpers/authority/transport unchanged.'}
'''+body[b:]
body=body.replace("'# Helper-copy execution", "'# Child-copy execution")
a=body.index("write(OUT/'NEXT-ACTION.md'");b=body.index('\ngit=subprocess.run',a)
body=body[:a]+"write(OUT/'NEXT-ACTION.md','# Next action\\n\\nB reviews immutable014; A proceeds with separately drafted source-defined deposit dialogs/states and other U0 preparation. Include B013 final disposition only after exact verification in a successor. Preserve all source qualifications/gaps and report immutability; no stage acceptance.\\n')"+body[b:]
body=body.replace('len(inputs)==93','len(inputs)==95').replace("'B012Retest':'PENDING','B013Review':'PENDING'","'B012Retest':'PASS_SCOPED_F01_CLOSED','B013Review':'PENDING','B014Review':'PENDING'")
body=body.replace('selected.update(FRONT/p for p in inputs)',"selected.update([ROOT/'supervision/reviews/S2B/retest-012/S2B-UI-012.md',ROOT/'supervision/reviews/S2B/retest-012/REPORT-MANIFEST.json'])\nselected.update(FRONT/p for p in inputs)")
body=body.replace('Helper display adapters, three exact source aspects, four unit/three browser cases and ten paired appends','Existing child copy, four exact source aspects, eight browser cases, B012 closure and ten paired appends')
a=body.index("write(REQ.parent/'S2A-REQ-014.md'");b=body.index('\nassert all(sha(REQ',a)
body=body[:a]+'''write(REQ.parent/'S2A-REQ-014.md',f"""# S2A-REQ-014 — existing child copy

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,95 frontend inputs,eight deltas and{len(built)} artifacts. Review existing foundation/collection/typed child caller packs, semantic result identity, material versus equal/unrelated consent changes, retained state/focus and current partial/default copy. No new keys/dependencies/helpers/shared components/CSS/backend/root CI change. Four bounded source aspects and all ten paired appends captured.

Baseline20260909T045537Z executes one regression over unchanged013 app and reproduces stale collection result; six prerequisites/30units pass. Prototype20260909T045620Z passes clean install/30units/checks/eight new browser cases. Full20260909T045804Z passes88browser/30units/all six commands with unchanged inputs. Seven integrated files match prototype bytes; browser port substitution only. Exact failed/successful inputs and streams remain. B012 verified named F01 closure is appended by reference; B013 final review remains pending at capture. COPY-CONTRACT/CAPTURE-NARRATIVE explicitly qualify013's legacy fixture immutability wording: frozen array/readonly entry types versus individually frozen new projections. No new legacy deep-freeze guarantee. No whole-unit/192-fact/queue/stage acceptance, or new audit/independence/console-clean/AT/device/IME/authenticated qualification. Continue source-ready work; U0 NOT_GRANTED.
""")
'''+body[b:]
(OUT/'capture-checkpoint.py').write_text(body,encoding='utf-8')
print('Generated014 capture; execution still requires terminal passing full results and exact live inputs.')
