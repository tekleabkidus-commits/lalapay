"""Freeze selection and read-only preservation receipt for the narrow REQ032 repair."""
import hashlib, json
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
base = ROOT / 'supervision/requests/S1A/S1A-REQ-031'
digest = lambda data: hashlib.sha256(data).hexdigest()
raw = (base / 'files-manifest.json').read_bytes()
assert digest(raw) == 'e7076a40904c9b945aa9423747256719e518accdf554d39a25616630927859b7'
rows = json.loads(raw)['files']
changed = ['candidate-fixture/composition_owner.py', 'candidate-fixture/test_composition_owner.py', 'candidate-fixture/COMPOSITION-OWNER.md']
unchanged = prefixes = 0
for row in rows:
    name = row['path']; frozen = (base / name).read_bytes()
    assert digest(frozen) == row['sha256'] and len(frozen) == row['bytes'], name
    if name.startswith(('candidate-fixture/', 'candidate-documentation-3.0.0-r3/')) and name not in changed:
        assert (ROOT / name).read_bytes() == frozen, name
        unchanged += 1
    if name.endswith(('EXECUTION.md', 'SESSION-HANDOFF.md', 'CONTINUITY-REGISTER.md')):
        assert (ROOT / name).read_bytes().startswith(frozen), name
        prefixes += 1
assert unchanged == 210 and prefixes == 15
review = 'supervision/reviews/S1B/r31/'
report = review + 'S1B-REV-031.md'; index = 'supervision/reviews/S1B/REVIEW-INDEX-20260909T0610.json'
assert digest((ROOT / report).read_bytes()) == 'c4a98c6d3da1009f0f4a58b57e57d0926c366e7da67fa9aae1339b308c0e9fd8'
assert digest((ROOT / index).read_bytes()) == '35d34035b529ee44e7fb616820529c211a0fd4237b7bb3f4171fef2a101da47d'
review_rows = json.loads((ROOT / review / 'REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in review_rows:
    data = (ROOT / review / row['path']).read_bytes()
    assert digest(data) == row['sha256'] and len(data) == row['bytes'], row['path']
receipt = 'evidence/e0/resumed/owner-construction-repair-preservation.json'
assert not (ROOT / receipt).exists()
(ROOT / receipt).write_text(json.dumps({'at_utc': datetime.now(timezone.utc).isoformat(),
    'req031_frozen_files_verified': len(rows), 'unchanged_prior_code_and_source_files': unchanged,
    'changed_candidate_files': changed, 'pre_A33_live_prefixes_preserved': prefixes,
    'r31_indexed_evidence_verified': len(review_rows), 'original_race_evidence_preserved': True}, indent=2) + '\n', encoding='utf-8')
files = changed + [report, index, review+'REVIEW-EVIDENCE-SHA256.json', review+'construction_race.py',
    review+'construction-race-counterexamples.json', receipt, 'work/prepare_fixture_owner_repair.py']
for stem in ['20260909T060758-fixture-owner-construction-race-before-496973', '20260909T060826-fixture-owner-construction-race-repair-b333be']:
    files.extend('evidence/e0/resumed/commands/' + stem + suffix for suffix in ('.log', '.json'))
out = ROOT / 'work/fixture_owner_repair_selection.json'
assert not out.exists()
out.write_text(json.dumps({'base_request':'S1A-REQ-031','files':files}, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'req031_verified':len(rows),'unchanged_code_and_source':unchanged,'r31_evidence':len(review_rows),'prefixes':prefixes}))
