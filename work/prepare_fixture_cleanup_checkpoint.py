"""Prepare a new immutable selection after read-only base/overlay/source-content checks."""
from datetime import datetime, timezone
import hashlib, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def sha(data): return hashlib.sha256(data).hexdigest()
def check(path, expected):
    data = (ROOT / path).read_bytes()
    assert sha(data) == expected, path
    return data

base = 'supervision/requests/S1A/S1A-REQ-031'
overlay = 'supervision/requests/S1A/S1A-REQ-032'
base_rows = json.loads(check(base+'/files-manifest.json', 'e7076a40904c9b945aa9423747256719e518accdf554d39a25616630927859b7'))['files']
overlay_rows = json.loads(check(overlay+'/files-manifest.json', 'e7455d7786127f7bc19f75d419985eaaa6d4a8c5e0989bbc0379493383c6d31d'))['files']
effective = {}
for root, rows in ((base, base_rows), (overlay, overlay_rows)):
    for row in rows:
        data = check(root+'/'+row['path'], row['sha256'])
        assert len(data) == row['bytes']
        effective[row['path']] = (root, row)
code = source = prefixes = 0
for name, (root, row) in effective.items():
    if name.startswith(('candidate-fixture/', 'candidate-documentation-3.0.0-r3/')):
        check(name, row['sha256'])
        code += name.startswith('candidate-fixture/'); source += name.startswith('candidate-documentation-3.0.0-r3/')
    if name.endswith(('EXECUTION.md', 'SESSION-HANDOFF.md', 'CONTINUITY-REGISTER.md')):
        assert (ROOT/name).read_bytes().startswith((ROOT/root/name).read_bytes())
        prefixes += 1
assert (code, source, prefixes) == (31,182,15)
owner_path = 'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
owner = check(owner_path, 'f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e').decode('utf-8')
headings = list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)[.]? (.+)$', owner, re.M))
expected_titles = {'7':'Bounded local/CI PostgreSQL fixture contract (CHG-0009)', '8':'Exact inventory-to-consumer bindings',
    '9':'Store, transport, audit and private lease custody', '9.1':'Encrypted fixture objects and authenticated binding',
    '9.2':'Root bootstrap, audit and plaintext lifetime', '9.3':'Repeat resolution and distinct consumer launch profiles',
    '10':'Bootstrap, TLS and role separation', '11':'Expiry, interruption and cleanup', '12':'Qualification phases and required evidence'}
content_map = []
for i, match in enumerate(headings):
    section, title = match.group(1), match.group(2).strip()
    if section in expected_titles:
        assert title == expected_titles[section], (section, title)
        body = owner[match.end():headings[i+1].start() if i+1<len(headings) else len(owner)].encode('utf-8')
        content_map.append({'section':section,'actual_heading':title,'body_bytes':len(body),'body_sha256':sha(body)})
assert len(content_map) == 9
review = 'supervision/reviews/S1B/r32/'
report = review+'S1B-REV-032.md'; index = 'supervision/reviews/S1B/REVIEW-INDEX-20260909T0622.json'
check(report, '27076de0c4db63bd4aa6eb9641ffed6c17e3fa5100fe67642b49590f6aa3c027')
index_hash = sha((ROOT/index).read_bytes())
review_rows = json.loads((ROOT/review/'REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in review_rows:
    assert len(check(review+row['path'], row['sha256'])) == row['bytes']
receipt = 'evidence/e0/resumed/cleanup-contract-preservation.json'
assert not (ROOT/receipt).exists()
result = {'at_utc':datetime.now(timezone.utc).isoformat(),'base_members_verified':len(base_rows),'overlay_members_verified':len(overlay_rows),
    'prior_code_unchanged':code,'source_members_unchanged':source,'pre_A34_prefixes_preserved':prefixes,
    'r32_report_sha256':sha((ROOT/report).read_bytes()),'r32_index_sha256':index_hash,'r32_evidence_entries_verified':len(review_rows),
    'owner_content_map':content_map,'scope':'Read-only byte/headings identity checks plus separately documented direct author inspection; no runtime qualification.'}
(ROOT/receipt).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
files = []
for root in ('candidate-fixture','candidate-documentation-3.0.0-r3'):
    files.extend(p.relative_to(ROOT).as_posix() for p in (ROOT/root).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc')
files += [receipt, 'work/prepare_fixture_cleanup_checkpoint.py', report, index, review+'REVIEW-EVIDENCE-SHA256.json']
files += ['evidence/e0/resumed/commands/20260909T062213-fixture-cleanup-contract-tests-aa8b8d'+suffix for suffix in ('.json','.log')]
selection = ROOT/'work/fixture_cleanup_contract_selection.json'
assert not selection.exists()
selection.write_text(json.dumps({'base_request':'S1A-REQ-031+S1A-REQ-032','files':sorted(files)},indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
