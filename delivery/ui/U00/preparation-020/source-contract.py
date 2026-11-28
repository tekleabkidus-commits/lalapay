from pathlib import Path
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;B=ROOT/'supervision/reviews/S2B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=B/'retest-018/S2B-UI-018.md';manifest=B/'retest-018/REPORT-MANIFEST.json'
assert sha(report)=='56516bd35506fcdd750fbb5f8ffdba422287a86dd5afe2e02a0daee8186b4236'
assert sha(manifest)=='1193344bd56b89639bcee8f6a878d615ee258d6e5221ee4e42fd293d15d2ac98'
files=json.loads(manifest.read_text())['files'];assert len(files)==791 and all(sha(B/r['path'])==r['sha256'] for r in files)
(OUT/'B018-DISPOSITION.json').write_text(json.dumps({'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'verifiedFiles':791,'disposition':'PASS_SCOPED_F01_P2_F02_P3_CLOSED','confidence':'high','evidence':'508request/121source-artifact identities;109submittedbrowser/30units/allchecks and8unchanged B017 probes passed. Actual CUA method change/empty-pack reversion reset consent, retained drafts and focusedCancel; new affirmation completedlocal. F02 exact3codes and source/prose/code identities verified. All10record prefixes and prior report identities reverified.','qualification':'Submitted018 copy:undefined event is no-op. B added2fallbackcases: original0pass2reviewer-expectation failures (empty string is blank via nullish fallback); corrected2pass cover12materialresets/6equalpreservations. Original traces preserved, no application repair. Historical pending field in erratum qualified. No whole-unit/stage/actualAT/device/authenticated acceptance.'},indent=2)+'\n',encoding='utf-8')
PB=ROOT/'implementation-playbook-1.0.1';reg=PB/'registers';units=list(csv.DictReader((reg/'SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline='')));docs={r['doc_id']:r for r in csv.DictReader((reg/'SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig',newline=''))}
descriptions={
'SRC072-U0035':'Supplied case header, evidence/notes/reason and local pending/checker display with private current/hash/authority flags; no real approval service.',
'SRC072-U0036':'Paid local review requires a real reference, hard duplicate block and provider-finality/obligation consequence.',
'SRC072-U0037':'Unpaid redirection names all-prior exclusion and routing-exhaustion cancellation; no routing calculation.',
'SRC072-U0038':'Unpaid cancellation names proven provider release; only three financial exits, while evidence and approval review remain separate.',
'SRC072-U0042':'Existing dangerous modal, keyed audit qualification and exact-decimal display; no new shared primitive or live staff list.',
'SRC072-U0044':'Thirteen local preparation cases cover declared gates, outcomes and viewport/focus; generated full permission matrix and financial E2E remain open.',
'SRC070-U0014':'Supplied amounts and sealed fields render without money arithmetic or financial authority.',
'SRC070-U0015':'Private supplied subject/approval versions and exact field consistency invalidate local review; live CAS/refetch/intent remain open.',
'SRC070-U0020':'New local copy keys/current semantic result; approved tenant packs and delivery remain open.',
'SRC079-U0013':'Associated required fields/hints/errors and linked summaries; financial consequence in modal/confirm description.',
'SRC079-U0019':'Three expanded viewports exercise proposal modal targets/overflow/Cancel geometry; actual devices and all checker viewports remain open.',
'SRC079-U0021':'Expanded caller text uses existing logical layout and exact-decimal formatting.'}
selected=[]
for r in units:
 line=int(r['start_line']);doc=r['doc_id']
 if r['unit_id'] in descriptions or (doc=='domains/10' and 175<=line<=218) or (doc=='api/05' and (line==34 or 48<=line<=58)) or (doc=='security/03' and 64<=line<=83) or (doc=='operations/09' and line>=13):selected.append(r)
records=[]
for r in selected:
 d=docs[r['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];assert sha(p)==d['sha256'];exact='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(r['start_line'])-1:int(r['end_line'])]);assert exact==r['text'] and hashlib.sha256(exact.encode()).hexdigest()==r['text_sha256']
 records.append({'unitId':r['unit_id'],'docId':r['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(r['start_line']),'endLine':int(r['end_line']),'text':exact,'textSha256':r['text_sha256']})
qualifications=['Local supplied example; no authenticated staff/MFA/permission, real approval/evidence/File or command binding.','Three financial exit kinds do not prohibit evidence/read or the shared pending approval approve/reject review controls.','Case facts represent an intact-hold example; revoked-hold operational guidance/full cause map is not implemented.','payloadMatches is a supplied fixture flag; exact string/version consistency checks never calculate or authenticate a payload hash.','Only complete supplied checker payloads are demonstrated; rejection eligibility for incomplete/inaccessible evidence remains an owner join.','All results are semantic local notices; no optimistic approval/funding/withdrawal/ledger state changes.']
(OUT/'SOURCE-READS.json').write_text(json.dumps({'sourceRelease':'2.1.0','planningRelease':'1.0.1','records':records,'qualifications':qualifications,'status':'EXACT_PREPARATION_SOURCES_ONLY'},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(OUT/'SOURCE-CONTRACT.json').write_text(json.dumps({'sourceRelease':'2.1.0','planningRelease':'1.0.1','registerInputs':[{'path':(reg/n).relative_to(ROOT).as_posix(),'sha256':sha(reg/n)} for n in ['SOURCE-UNITS.csv','SOURCE-DOCUMENTS.csv']],'unitAspects':[{**r,'boundedPreparationAspect':descriptions[r['unitId']],'remainingOwnedGap':'See FIELD-CONTRACT.md; no generated full state/permission map, authenticated approval, Files/MFA/transport or whole-unit qualification.','wholeUnitAcceptance':'NOT_CLAIMED','semanticQueueMutation':'NONE'} for r in records if r['unitId'] in descriptions],'qualifications':qualifications,'status':'TWELVE_BOUNDED_PREPARATION_ASPECTS_ONLY'},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'sourceRecords':len(records),'boundedAspects':len(descriptions),'B018VerifiedFiles':791}))
