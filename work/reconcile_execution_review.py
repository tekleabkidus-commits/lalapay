"""Append exact UI-handoff dispositions and qualify partial evidence, then freeze."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1]
catalog=json.loads((ROOT/'implementation-playbook-1.0.1/registers/CATALOG.json').read_text(encoding='utf-8'))
e0=next(s for s in catalog['stages'] if s['id']=='E0')
now=datetime.now(timezone.utc).isoformat()
dispositions={
'E0.01':[
('REFERENCE_ONLY; source links and evidence vocabulary exist in baseline/records; consumer adoption unverified','S1A E0.01 → S2A U0.01/U0.04','Close with UI brief source pins and explicit documentary/static/model/runtime labels independently reviewed in both streams.'),
('REFERENCE_ONLY; frozen frontend authority supplied; no screens implemented by E0.01','S2A U0.01 and later owning U substages; S1A source baseline','Close with screen inventory traced to authoritative frontend source sections and actual UI review; no demo-derived definitions.')],
'E0.02':[
('NOT_PUBLISHED; module/surface inventory exists, API generation location/owned export contract not established','S1A E0.02/API owner → S2A U0.03/U0.04','Publish reviewed contract-generation path, inputs/output identities and module-to-surface ownership; consumer generation/typecheck must pass. Do not infer contract publication from reserved routes.'),
('REFERENCE_ONLY / BACKEND_RESERVED; four UI applications belong to S2A and have no accepted backend integration here','S2A U0.03; S1A E0.02','Close with independently reviewed four-app package boundaries plus verified endpoint/auth contracts at integration; payment screens remain later-scope incomplete.')],
'E0.03':[
('NOT_PUBLISHED; labels/baseURL contract not implemented at this checkpoint','S1A E0.03 infrastructure → S2A U0.03/U0.04','Publish per-build environment labels/public baseURLs and test wrong-plane isolation; S2A verifies generated assets contain no secret values.'),
('REFERENCE_ONLY / INCOMPLETE; required sandbox UI indicators known, actual consumer behavior unverified','S2A U0.03/U0.04 and administrative/checkout owners; S1A E0.03','Test SANDBOX/PRODUCTION provider-mode metadata separately from local/ci/staging/production planes and verify explicit indicators with no browser credentials.')],
'E0.04':[
('REFERENCE_ONLY / INCOMPLETE; mixed-version requirement known, typed consumer policy/example not published','S1A E0.04/API owners → S2A U0.04 and later stateful screens','Publish reviewed unknown-state display/no-mutation contract; old-reader and unknown-state UI tests must pass against EXPAND/TOLERATE examples.'),
('OUT_OF_SCOPE_BY_CATALOG; no end-user database administration screen required','S1A E0.04 and S2A U0.01 inventory','Retain explicit no-screen disposition; technical migration/admin work remains E0.04 and must not be presented as a product screen.')],
'E0.05':[
('NOT_PUBLISHED; api/09/backend/10 are reference authority only; typed runtime export/examples unimplemented','S1A E0.05/API owner → S2A U0.04','Publish source-matched typed success/error/field-validation contract and actual mapper responses; client contract tests and safe validation rendering must pass.'),
('PARTIAL_INTERNAL_SCAFFOLD / NOT_PUBLISHED; correlation middleware exists, response/error/log/audit and UI semantics incomplete','S1A E0.05 → S2A U0.04 and mutation-screen owners','Verify same ID across actual response/log/audit; publish safe display and retry-versus-refetch rules, with stale409 and retryable failure UI tests. No support ID display contract is invented here.')],
'E0.06':[
('INCOMPLETE / NOT_PUBLISHED; local internal health route denies access; UI tooling contract provisional only','S1A E0.06 → S2A U0.03/U0.04','Publish reviewed health/readiness schema, availability behavior and immutable frontend build command contract; test integration lane. S2A explicitly requested waiting for its fixed snapshot before CI edits.'),
('INCOMPLETE / NO_PAYMENT_WORKFLOW; stable accepted backend target not yet available','S1A E0.06 infrastructure → S2A U0.03/U0.04 and later U owners','Close with actual safe target/configuration identity, readiness and consumer integration evidence. Deployment requires its existing external prerequisites; local scaffold is insufficient.')]
}
qualify={
'E0.01':'No blanket state correction needed for implemented local tooling; actual previous-release comparison and hosted CI remain NOT_RUN.',
'E0.02':'A02 is current for implementation/tests: 172 tests/2269 assertions and both scans/PHPStan pass. STEP04 executable standards/conventions implemented; actual DB repository/injection checks remain later work. Complete surface auth/tenant stacks remain incomplete.',
'E0.03':'At this frozen documentation checkpoint, only source/configuration research exists. All runtime ACs remain NOT_RUN. E0.03 implementation may proceed after this snapshot without retroactively changing its state.',
'E0.04':'DEL02/DEL03 and STEP03/STEP04/STEP05: PROPOSAL_ONLY / NOT_INTEGRATED, superseding blanket NOT_IMPLEMENTED for those tooling/convention portions. Isolated linter proposal at C:/Users/Kidus/AppData/Local/Temp/lalapay-e004-lint-7afcd156b9414ff6930452a96c504bbf contains migration_lint.py, phase/metadata/SQL/PHP fixture conventions and22 inherited tests PASS plus CLI/php syntax checks (VALIDATION-EVIDENCE.json, ARTIFACT-HASHES.json). Initial CRLF fixture-hash failure is retained there. These are inherited isolated parser/proposal checks, not root integration or PostgreSQL evidence. AC03 PROPOSAL_TESTED / APPLICATION_ACCEPTANCE_NOT_RUN; every E0.04 runtime AC and actual role/migration/recovery behavior remains NOT_RUN. DEL01, actual DEL04 rehearsal and STEP01/02/06 remain unimplemented; no DB role is inferred from a metadata template.',
'E0.05':'DEL02 and STEP02: PARTIAL_IMPLEMENTATION, superseding blanket NOT_IMPLEMENTED. Existing application/app/Kernel/Correlation/CorrelationMiddleware.php validates16–64 safe inbound characters or generates UUID, sets a request attribute and normal-response header. It is included in REQ-003; dedicated full error/log/audit propagation acceptance is NOT_RUN. Error responses, DTO/log/event propagation, safe structured redaction and audit/outbox atomicity remain incomplete. AC03 remains NOT_RUN. AC05 has inherited E0.02 syntax-level transaction-purity negative fixtures PASS, but E0.05 runtime transaction fixture and its acceptance remain NOT_RUN; do not conflate them.',
'E0.06':'DEL01 PARTIAL_CONFIGURATION: documentation workflow exists, other hosted lanes are not composed/executed. DEL02 PARTIAL_ARTIFACTS: locked dependency install audit, strict Composer validation and PHPStan logs exist; dedicated secret/SAST/dependency-blocking lanes remain incomplete. DEL03 PARTIAL_INTERNAL_SCAFFOLD: denying local health route exists; readiness/metrics/deployment incomplete. DEL04/STEP03/STEP06 PARTIAL_EXECUTION_RECORDS: machine-readable logs/hashes/JUnit and seven records distinguish actual evidence; complete stage/revision/deployment record and full gate reconciliation remain pending. STEP02 PARTIAL_LOCAL_CHECKS, remote required-check enforcement and seed rejection probes NOT_RUN. All five E0.06 acceptance checks remain NOT_RUN; AC05 awaits independently accepted completion record, not merely record existence. UI tooling message is provisional, not an approved integration contract.'
}
common=f'''\n\n## EXEC-20260909-A03 — independent execution-record repair\n\nRecorded {now}; append-only correction prompted by S1B-DOC-002-F01 (P2, omitted catalog UI handoffs) and S1B-DOC-002-F02 (P3, blanket labels obscured partial evidence), review supervision/reviews/S1B/retest-002/execution-docs/S1B-DOC-002.md. Original A01/A02 history retained. This addendum supersedes only the identified current-state conclusions. No implementation, source requirement or old test result is rewritten. S1B-PKG-001-F01's raw-log repair has independently passed per B's retest message; formal reviewer record remains B-owned. Application REQ-003 review is separate and pending.\n\nSnapshot for this repair: supervision/requests/S1A/S1A-REQ-004/files-manifest.json; B retest of these documentation repairs pending. E0 remains partial, not accepted, not deployed. SUP-G001/G002/G003 and all other hosting/provider/runtime gates remain open.\n'''
for sub in e0['substages']:
    scope=sub['id']; text=common+'\n### Current partial-evidence qualifications\n\n'+qualify[scope]+'\n\n### Exact catalog UI handoffs and integration ownership\n\n'
    text+='| Catalog field | Exact obligation | Current disposition | Owner / affected stage | Required closure evidence |\n| --- | --- | --- | --- | --- |\n'
    for i,(obligation,row) in enumerate(zip(sub['ui_handoff'],dispositions[scope],strict=True)):
        text+='| '+f'{scope}.ui_handoff[{i}]'+' | '+obligation+' | '+' | '.join(row)+' |\n'
    text+='\nCross-stream evidence is required before changing these dispositions to accepted. S1A owns the producer contracts; S2A/S2B own UI implementation/review. These records schedule handoff/retest obligations without claiming unpublished contracts exist. Next: B retests this addendum; S1A continues dependency-ready work and sends concrete contracts directly to S2A before integration. Read this latest addendum alongside the preserved A01/A02 records and fixed review snapshots.\n'
    path=ROOT/'delivery/engineering/E00'/scope/'EXECUTION.md'
    with path.open('a',encoding='utf-8') as f:f.write(text)
stage=common+'\nThe six child addenda each disposition every original catalog ui_handoff field with exact text, accountable producer/consumer, affected U0 substages and concrete closure evidence. All12 obligations are retained. E0.04 isolated linter evidence is PROPOSAL_ONLY/NOT_INTEGRATED; E0.05 correlation is partial; E0.06 local docs/static/report artifacts are partial. Prior blanket labels are superseded at item level in the children without promoting unrun ACs. E0.01 documentary verification remains distinct from E0.02 application/static evidence. UI screen/state/role coverage remains the owning UI stream obligation, with producer handoffs now explicitly tracked.\n\n'
stage+='| Producer | UI consumer and handoff | Current state |\n| --- | --- | --- |\n'
for scope,rows in dispositions.items():
    stage+=f'| [{scope}]({scope}/EXECUTION.md) | '+ '; '.join(r[1] for r in rows)+' | '+ '; '.join(r[0] for r in rows)+' |\n'
stage+='\nNext: independent documentation retest REQ-004, application review REQ-003, then actual E0.03 preparation/implementation. No original live handoff, review or evidence is replaced; candidate planning adoption remains supervisor-owned.\n'
with (ROOT/'delivery/engineering/E00/EXECUTION.md').open('a',encoding='utf-8') as f:f.write(stage)
target=ROOT/'supervision/requests/S1A/S1A-REQ-004';target.mkdir(exist_ok=False)
paths=list((ROOT/'delivery/engineering/E00').rglob('EXECUTION.md'))+[ROOT/'delivery/engineering/E00/source-identity.json',ROOT/'implementation-playbook-1.0.1/registers/CATALOG.json']
rows=[]
for path in paths:
    rel=path.relative_to(ROOT).as_posix();dst=target/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dst)
    rows.append({'path':rel,'bytes':dst.stat().st_size,'sha256':hashlib.sha256(dst.read_bytes()).hexdigest()})
manifest={'request':'S1A-REQ-004','at_utc':now,'scope':'Append-only execution documentation; no application changes','files':rows}
(target/'files-manifest.json').write_bytes((json.dumps(manifest,indent=2)+'\n').encode())
print(len(rows),hashlib.sha256((target/'files-manifest.json').read_bytes()).hexdigest())
