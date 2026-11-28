"""Append bounded adopted-reference status, preserving all prior bytes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc).isoformat()
entry=f'''\n\n## EXEC-20260909-A05 — SUP-007 adoption and resumed handoff

Recorded {now}. SUP-007 adopts implementation-playbook-1.0.1/ and claude-codex-stage-kit-1.0.1/ as current planning/continuity references. Original source2.1.0 and historical1.0.0 roots/archives remain unchanged. S1B-REV-001/002, S1B-F01-RETEST-002 and S1B-DOC-005 support the bounded correction/evidence/documentation acceptance. S1B-PKG-001-F01, S1B-DOC-002-F01/F02 and SUP-R001 are CLOSED_SCOPED_INDEPENDENT_RETEST. Earlier pending-adoption/fix labels are retained history and superseded by this entry. No application, E0, UI, hosting or project acceptance was granted.

Current engineering execution is in delivery/engineering/E00/EXECUTION.md plus all six child records. E0.01 wrapper findings S1B-E001-003-F01/F02 remain under repair/retest: optional probes must not replace the mandatory suite, and unavailable Git must preserve structured evidence. The isolated proposal's initial positive tests failed on long Windows evidence paths; root retained those logs and integrated short case paths for the bounded orchestration retest. No claim of successful repair is made until the recorded suite completes and B verifies its new snapshot.

E0.02 immutable REQ-003 has172tests/2269assertions with candid missing auth/DB/integration boundaries. E0.03 partial REQ-006 has217tests/2498assertions including actual synthetic-sentinel configuration caching and44secret-contract cases; store/encrypter/DB/audit bindings, actual services and readiness are incomplete. Original failed runs are retained. E0.04 linter remains isolated proposal-only; E0.05 limited correlation scaffold and E0.06 local docs/static artifacts remain partial. All twelve UI handoff obligations remain at their explicit current dispositions in each child; no contract publication or UI behavior is inferred from reference adoption.

S1A owns application/engineering/shared CI and shared continuity-register appends. S2A owns frontend and its U0 handoffs; B owns review outputs. Resume current code/evidence from REQ-003/005/006 and latest live records, never extract archived templates over them. SUP-G001 queue/pool activation, SUP-G002 reversal atomic integration, SUP-G003 Support Lookup placement, fallback source-unit review, actual hosting/provider/runtime and UI integration gates remain open. Next: finish E0.01 bounded fix and submit independent retest, then continue E0.03 variable inventory/use-time bindings/safe readiness/isolated service work. No production/provider/financial operation is enabled.
'''
paths=list((ROOT/'delivery/engineering/E00').rglob('EXECUTION.md'))
kit=ROOT/'claude-codex-stage-kit-1.0.1'
paths += [kit/'CONTINUITY-REGISTER.md',kit/'engineering/E00/SESSION-HANDOFF.md']
paths += [kit/'engineering/E00'/f'E0.{n:02d}'/'SESSION-HANDOFF.md' for n in range(1,7)]
rows=[]
for path in paths:
    before=path.read_bytes();assert b'## EXEC-20260909-A05' not in before
    with path.open('ab') as f:f.write(entry.encode('utf-8'))
    after=path.read_bytes();assert after.startswith(before)
    rows.append({'path':path.relative_to(ROOT).as_posix(),'before_sha256':hashlib.sha256(before).hexdigest(),
        'after_sha256':hashlib.sha256(after).hexdigest(),'original_byte_prefix_preserved':True})
report=ROOT/'evidence/e0/resumed/reference-adoption-handoff.json'
assert not report.exists();report.write_bytes((json.dumps({'at_utc':now,'result':'PASS','records':rows},indent=2)+'\n').encode())
print(len(rows),'records appended; all original byte prefixes preserved.')
