"""Independent immutable documentation checks; writes only beneath this review directory."""
from pathlib import Path
import hashlib, json, re, shutil, subprocess, sys, locale
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
SNAP = ROOT / 'supervision/requests/S1A/S1A-REQ-005'
OLD = ROOT / 'supervision/requests/S1A/S1A-REQ-003'
sha = lambda b: hashlib.sha256(b).hexdigest()
manifest_bytes = (SNAP / 'files-manifest.json').read_bytes()
assert sha(manifest_bytes) == '8adbe0b7a5d26829c410bacd92e1fa0e39f7f6ccda9d07ba88a342243a11867e'
manifest = json.loads(manifest_bytes)
checks = []
for row in manifest['files']:
    raw = (SNAP / row['path']).read_bytes()
    assert sha(raw) == row['sha256'] and len(raw) == row['bytes'], row['path']
    checks.append({'path': row['path'], 'sha256': sha(raw), 'pass': True})
catalog = json.loads((SNAP / 'implementation-playbook-1.0.1/registers/CATALOG.json').read_bytes())
e0 = next(x for x in catalog['stages'] if x['id'] == 'E0')
bad_sequences = [x.encode('utf-8').decode('cp1252') for x in ['—', '§', '–']]
handoffs = []
items = []
records = []
for sub in [None] + e0['substages']:
    relative = 'delivery/engineering/E00/' + (sub['id'] + '/' if sub else '') + 'EXECUTION.md'
    raw = (SNAP / relative).read_bytes()
    text = raw.decode('utf-8', errors='strict')
    assert not any(x in text for x in bad_sequences), relative
    old_raw = (OLD / relative).read_bytes()
    old_text = old_raw.decode('utf-8')
    fixed_history = old_text
    if sub is None or sub['id'] == 'E0.02':
        for bad, good in zip(bad_sequences, ['—', '§', '–']):
            fixed_history = fixed_history.replace(bad, good)
    assert text.startswith(fixed_history), relative
    assert 'EXEC-20260909-A03' in text and 'EXEC-20260909-A04' in text
    assert 'Current combined repair snapshot is S1A-REQ-005' in text
    records.append({'path': relative, 'sha256': sha(raw), 'utf8': True, 'prior_history_preserved_except_exact_encoding_repairs': True, 'old_sha256': sha(old_raw)})
    if not sub:
        continue
    lines = text.splitlines()
    for index, obligation in enumerate(sub['ui_handoff']):
        key = f"{sub['id']}.ui_handoff[{index}]"
        rows = [(n+1, x) for n, x in enumerate(lines) if x.startswith('| ' + key + ' |')]
        assert len(rows) == 1, key
        line, row = rows[0]
        cells = [x.strip() for x in row.split('|')[1:-1]]
        assert len(cells) == 5 and cells[1] == obligation and all(cells), key
        handoffs.append({'id': key, 'path': relative, 'line': line, 'obligation': cells[1], 'disposition': cells[2], 'owner': cells[3], 'closure': cells[4]})
    for field, label in [('deliverables', 'DEL'), ('steps', 'STEP'), ('tests', 'AC')]:
        for index, expected in enumerate(sub[field]):
            key = f"{sub['id']}-{label}{index+1:02}"
            rows = [x for x in lines if x.startswith('| ' + key + ' |')]
            assert len(rows) == 1 and rows[0].split('|')[2].strip() == expected, key
            items.append(key)

source_script = (SNAP / 'work/snapshot_e002.py').read_bytes()
source_entry = (SNAP / 'work/e002_checkpoint.md').read_bytes()
assert '§§3–4,7' in source_entry.decode('utf-8')
writer_runs = []
for variant in ['fixed', 'negative-control-default-read']:
    fixture = OUT / 'writer-regression' / variant
    fixture.mkdir(parents=True, exist_ok=False)
    (fixture / 'work').mkdir()
    script_bytes = source_script
    if variant != 'fixed':
        needle = b"(ROOT/'work/e002_checkpoint.md').read_text(encoding='utf-8')"
        assert script_bytes.count(needle) == 1
        script_bytes = script_bytes.replace(needle, b"(ROOT/'work/e002_checkpoint.md').read_text()")
    (fixture / 'work/snapshot_e002.py').write_bytes(script_bytes)
    (fixture / 'work/e002_checkpoint.md').write_bytes(source_entry)
    (fixture / 'supervision/requests/S1A').mkdir(parents=True)
    doc_paths = ['delivery/engineering/E00/EXECUTION.md', 'delivery/engineering/E00/E0.02/EXECUTION.md']
    for rel in doc_paths:
        p = fixture / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b'Immutable synthetic writer test history.\n')
    # Actual script requires these explicit inputs; they are inert copies, never executed.
    for rel in ['.github/workflows/documentation-baseline.yml', 'work/run_e0.py', 'work/test_evidence_runners.py', 'supervision/SUP-006-E0-SOURCE-DECISIONS.md']:
        dst = fixture / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(OLD / rel, dst)
    argv = [sys.executable, '-B', '-X', 'utf8=0', str(fixture / 'work/snapshot_e002.py')]
    run = subprocess.run(argv, cwd=fixture, capture_output=True)
    (fixture / 'writer.stdout.log').write_bytes(run.stdout)
    (fixture / 'writer.stderr.log').write_bytes(run.stderr)
    assert run.returncode == 0, run.stderr
    decoded = [(fixture / x).read_text(encoding='utf-8') for x in doc_paths]
    entry_text = source_entry.decode('utf-8')
    if variant == 'fixed':
        assert script_bytes == source_script
        assert all(entry_text in x and '§§3–4,7' in x and not any(b in x for b in bad_sequences) for x in decoded)
    else:
        assert all(any(b in x for b in bad_sequences) for x in decoded), 'negative control must reproduce defect'
    for rel in doc_paths:
        assert (fixture / rel).read_bytes() == (fixture / 'supervision/requests/S1A/S1A-REQ-003' / rel).read_bytes()
    writer_runs.append({'variant': variant, 'argv': argv, 'exit_code': run.returncode, 'script_sha256': sha(script_bytes), 'entry_sha256': sha(source_entry), 'stdout_sha256': sha(run.stdout), 'expected_result_observed': True})

assert len(handoffs) == 12 and len(items) == 90 and len(records) == 7
result = {'review_id': 'S1B-DOC-005', 'at_utc': datetime.now(timezone.utc).isoformat(), 'python': sys.version, 'default_encoding': locale.getencoding(), 'manifest_sha256': sha(manifest_bytes), 'input_files_checked': checks, 'records': records, 'catalog_items_preserved': len(items), 'handoffs': handoffs, 'writer_runs': writer_runs, 'pass': True, 'limits': 'Documentation and actual writer in isolated synthetic fixture only; no application tests or live writes.'}
(OUT / 'S1B-DOC-005-CHECK-1.json').write_bytes((json.dumps(result, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))
print(json.dumps({'pass': True, 'input_files': len(checks), 'records': len(records), 'catalog_items': len(items), 'handoffs': len(handoffs), 'writer_runs': len(writer_runs)}))
