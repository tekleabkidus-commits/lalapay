"""Record verified checkpoint identities and bounded review dispositions; no task outputs changed."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
control_path = root / 'supervision/CONTROL.json'
original = control_path.read_bytes()
control = json.loads(original)
now = datetime.now(timezone.utc).isoformat()
eng, ui = control['pairs'][:2]
identity_names = ['S1B-REV-019', 'S2B-UI-008', 'S1A-REQ-020', 'S1A-REQ-021', 'S2A-REQ-009']
identities = {}
for name in identity_names:
    path = root / f'supervision/monitoring/{name}-identity.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    assert data['identity_result'] == 'PASS' and not data['errors']
    identities[name] = {'path': path.relative_to(root).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'entries': data['verified_entries']}

def request(pair, name):
    return next(row for row in pair['review_queue'] if row['request'] == name)

for finding_id, severity, summary in [
    ('S1B-FXP-019-F01', 'P2', 'The inert audit event asserted completion before four later rejection paths; use accurate pending-attempt metadata.'),
    ('S1B-FXP-019-F02', 'P3', 'A nonrepresentable integer clock escapes as OverflowError without terminal channel closure or failure callback.'),
]:
    assert not any(row['id'] == finding_id for row in eng['open_findings'] + eng['closed_findings'])
    eng['open_findings'].append({'id': finding_id, 'severity': severity, 'status': 'OPEN_REPAIR_SUBMITTED_INDEPENDENT_RETEST_PENDING', 'owner': 'S1A', 'reviewer': 'S1B', 'summary': summary, 'evidence': 'supervision/reviews/S1B/r19/S1B-REV-019.md', 'repair_request': 'S1A-REQ-020', 'scope': 'Disabled inert protocol only; no actual kernel, durable journal, material or database execution.'})
request(eng, 'S1A-REQ-019').update(status='REVIEWED_WITH_TWO_FINDINGS_REPAIR_REQ020_PENDING', independent_review='supervision/reviews/S1B/r19/S1B-REV-019.md', review_identity_evidence=identities['S1B-REV-019']['path'], independent_evidence='19 original methods, 64 parser negatives and 616 authorization cases pass. Four contradictory audit outcomes and two nonclosing clock paths reproduced. All 212 inputs and 15 record prefixes retained.')
for name, count, digest, scope, evidence, limits in [
    ('S1A-REQ-020', 23, '15dbd7ce6b2ade5f4e7cfabd572f190dda899770acd07975e4077f0a899d9e07', 'Three-file protocol overlay on REQ019 repairs pending audit wording and finite-clock failure closure.', 'A records 21 inert protocol test methods passing; original failures preserved.', 'Independent original-reproduction retest pending. No new runtime or source authority.'),
    ('S1A-REQ-021', 213, 'b26232ea3f3d4f3d352599c843556c1b46d0c683ca31f7aa83583e4a12c45b9e', 'Three new object framing, expected-binding/AAD and locked nonce reservation files.', 'A records 14 inert tests, including eight-thread allocation uniqueness. Initial 13-method evidence retained.', 'No authenticated ciphertext, root association, sealed registry, store, cryptographic adapter, native process or database. Protocol repair remains a separate review.'),
]:
    assert not any(row['request'] == name for row in eng['review_queue'])
    eng['review_queue'].append({'request': name, 'scope': scope, 'snapshot_members': count, 'snapshot_manifest': digest, 'status': 'IDENTITY_VERIFIED_INDEPENDENT_REVIEW_PENDING', 'identity_evidence': identities[name]['path'], 'author_evidence': evidence, 'limits': limits})
eng.update(last_checkpoint_id='S1A-REQ-021', last_review_id='S1B-REV-019', last_action='Verified protocol findings, narrow repair and separate object-format checkpoint. Two findings remain open pending independent REQ020 retest; REQ021 review is separate. A continues disabled lifecycle/audit interfaces.', last_action_at_utc=now)
eng['last_progress_fingerprint'] += '|B:REV019-two-findings|REQ020:15dbd7ce|REQ021:b26232ea'
eng['review'].update(last_cursor='976a209d-23b1-4cf6-9792-c06eec22c3cd:10', waiting_status='PROTOCOL020_RETEST_AND_OBJECT021_REVIEW_ACTIVE')

closing = {'S2B-UI-007-F01', 'S2B-UI-007-F02'}
assert closing == {row['id'] for row in ui['open_findings'] if row['id'] in closing}
for row in ui['open_findings']:
    if row['id'] in closing:
        closed = dict(row)
        closed.update(status='CLOSED_SCOPED_INDEPENDENT_RETEST', original_evidence=row['evidence'], evidence='supervision/reviews/S2B/retest-008/S2B-UI-008.md', closed_at_utc=now, scope='Submitted collection focus/navigation and controlled layout cases only; no full U0, backend or manual AT/device qualification.')
        ui['closed_findings'].append(closed)
ui['open_findings'] = [row for row in ui['open_findings'] if row['id'] not in closing]
request(ui, 'S2A-REQ-007')['status'] = 'TWO_FINDINGS_CLOSED_BY_REQ008_SCOPED_COMPONENT_ACCEPTANCE'
request(ui, 'S2A-REQ-008').update(status='TWO_REPAIRS_ACCEPTED_SCOPED_INDEPENDENT_RETEST', independent_review='supervision/reviews/S2B/retest-008/S2B-UI-008.md', review_identity_evidence=identities['S2B-UI-008']['path'], independent_evidence='26 unit tests, 53 submitted browser cases, build checks, seven unchanged original B regressions and nine supplemental cases pass across preserved runs. All 88 source/artifact identities and 10 record prefixes match; all 910 review-evidence entries verified by lead.', limits='Scoped focus/navigation closure only. Reviewer setup and wrapper failures are preserved; no new dependency audit or actual AT/device/backend qualification.')
assert not any(row['request'] == 'S2A-REQ-009' for row in ui['review_queue'])
ui['review_queue'].append({'request': 'S2A-REQ-009', 'scope': 'Typed confirmation and 17 shared copy keys; 396 files, 78 frontend inputs, 10 deltas and 16 artifacts.', 'status': 'IDENTITY_VERIFIED_INDEPENDENT_REVIEW_PENDING', 'snapshot_manifest': '2c20872775981c2cf60a978b504735da1c3e7bdfe4af3564401c47e49541770d', 'identity_evidence': identities['S2A-REQ-009']['path'], 'author_evidence': 'A records 60 browser cases, 26 unit tests and six commands passing. Failed CRLF byte guard and exact reconciliation retained. Six source aspects and 10 paired records included.', 'limits': 'Local component examples do not implement authenticated severe actions. No dependency, backend, collection or source change; all 192 fact gaps remain open.'})
ui.update(last_checkpoint_id='S2A-REQ-009', last_review_id='S2B-UI-008', last_action='Verified all 910 review-evidence files and accepted both collection repairs at their stated scope. Verified all 396 typed-confirmation/copy checkpoint files; separate independent review continues.', last_action_at_utc=now)
ui['last_progress_fingerprint'] += '|B:UI008-two-closures|REQ009:2c208727'
ui['review']['waiting_status'] = 'TYPED_CONFIRMATION009_INDEPENDENT_REVIEW_ACTIVE'
control['qualified_review_preparation'].update(status='PROTOCOL_REPAIR_AND_OBJECT_FORMAT_REVIEW_PENDING_LIFECYCLE_PREPARATION_ACTIVE', protocol_repair_request='S1A-REQ-020', object_format_request='S1A-REQ-021', remaining='Actual kernel/transport adapters, durable audit, sealed run/object registry, one-root/AEAD store, native leases/profiles/harnesses and watchdog cleanup remain missing. Object-format and nonce primitives are submitted but unreviewed; source/qualified/runtime authority remains open.')

assert not control['completed_stages']
assert control_path.read_bytes() == original, 'Concurrent lead update; retry against the current control.'
control_path.write_text(json.dumps(control, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
event = {'at_utc': now, 'type': 'REVIEW_AND_CHECKPOINT_INTAKE', 'identities': identities, 'open_engineering_findings': [row['id'] for row in eng['open_findings']], 'closed_ui_findings': sorted(closing), 'stage_acceptance': 'NOT_GRANTED', 'source_release': control['source_release'], 'source_candidate_adopted': False, 'control_before_sha256': hashlib.sha256(original).hexdigest(), 'control_after_sha256': hashlib.sha256(control_path.read_bytes()).hexdigest(), 'scope': 'Report and immutable-file identity verification, bounded review disposition and documentation update; no operational execution.'}
event_path = root / 'supervision/monitoring/20260909-review-intake-019-021-ui008-009.json'
with event_path.open('x', encoding='utf-8') as destination:
    json.dump(event, destination, indent=2)
    destination.write('\n')
print(json.dumps({'updated': str(control_path), 'event': str(event_path), 'open_engineering': 2, 'open_ui': len(ui['open_findings'])}))
