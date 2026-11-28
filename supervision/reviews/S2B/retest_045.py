from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json, shutil, subprocess, sys

sys.stdout.reconfigure(encoding='utf-8')
root = Path(__file__).resolve().parents[3]
base = root / 'supervision/reviews/S2B/review-045'
manifest = json.loads((base / 'REQUEST-MANIFEST.json').read_text(encoding='utf-8'))
run = base / 'independent-retest-02'
assert not run.exists(), 'One-time retest already exists'
frontend = run / 'frontend'
frontend.mkdir(parents=True)
(run / 'delivery/ui/U00').mkdir(parents=True)

input_prefix = 'delivery/ui/U00/consolidation-p2/independence-live-20260911T214155Z/inputs/frontend/'
inputs = [e for e in manifest['files'] if e['path'].startswith(input_prefix)]
assert len(inputs) == 148
expected = {}
for entry in inputs:
    rel = entry['path'][len(input_prefix):]
    source = base / 'snapshot' / entry['archivePath']
    data = source.read_bytes()
    assert len(data) == entry['bytes'] and sha256(data).hexdigest() == entry['sha256'], entry['path']
    target = frontend / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    expected[rel] = {'bytes': entry['bytes'], 'sha256': entry['sha256']}

# The captured 044 reviewer cache is read-only input to this isolated retest.
cache = base.parent / 'review-044/npm-cache'
assert cache.is_dir()
node = shutil.which('node'); npm = shutil.which('npm')
commands = [[npm, 'ci', '--cache', str(cache), '--prefer-offline', '--no-audit', '--no-fund']]
results = []
for i, command in enumerate(commands, 1):
    start = datetime.now(timezone.utc).isoformat()
    proc = subprocess.run(command, cwd=frontend, capture_output=True)
    (run / f'{i:02d}-stdout.log').write_bytes(proc.stdout)
    (run / f'{i:02d}-stderr.log').write_bytes(proc.stderr)
    results.append({'command': command, 'cwd': str(frontend), 'start': start, 'end': datetime.now(timezone.utc).isoformat(), 'exitCode': proc.returncode, 'stdoutSha256': sha256(proc.stdout).hexdigest(), 'stderrSha256': sha256(proc.stderr).hexdigest()})
    if proc.returncode:
        raise SystemExit(proc.returncode)

# Run only the repaired local probe. It creates its own disposable inner copy.
command = [node, 'tools/verify-independence.mjs']
start = datetime.now(timezone.utc).isoformat()
proc = subprocess.run(command, cwd=frontend, capture_output=True)
(run / '02-stdout.log').write_bytes(proc.stdout)
(run / '02-stderr.log').write_bytes(proc.stderr)
results.append({'command': command, 'cwd': str(frontend), 'start': start, 'end': datetime.now(timezone.utc).isoformat(), 'exitCode': proc.returncode, 'stdoutSha256': sha256(proc.stdout).hexdigest(), 'stderrSha256': sha256(proc.stderr).hexdigest()})
assert proc.returncode == 0

outer = []
for rel, info in expected.items():
    data = (frontend / rel).read_bytes()
    outer.append({'path': rel, 'bytes': len(data), 'expectedBytes': info['bytes'], 'sha256': sha256(data).hexdigest(), 'expectedSha256': info['sha256']})
changed = [row for row in outer if row['bytes'] != row['expectedBytes'] or row['sha256'] != row['expectedSha256']]
report_path = run / 'delivery/ui/U00/independence-results.json'
assert report_path.is_file()
inner = json.loads(report_path.read_text(encoding='utf-8'))
assert inner['result'] == 'PASS'
assert len(inner['builds']) == 5 and all(build['status'] == 0 for build in inner['builds'])
assert len(inner['mutations']) == 2
assert inner['backofficeChanged'] and inner['checkoutUnchangedOnBackofficeChange'] and inner['checkoutChanged'] and inner['oldVersionAssetsRetained']
assert len(inner['packageResolutions']) == 4
(run / 'inner-independence-results.json').write_text(json.dumps(inner, indent=2) + '\n', encoding='utf-8')
(run / 'OUTER-POST-IDENTITIES.json').write_text(json.dumps({'checked': len(outer), 'changed': changed, 'status': 'PASS_SCOPED' if not changed else 'FAILED'}, indent=2) + '\n', encoding='utf-8')
(run / 'COMMANDS.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
result = {'status': 'PASS_SCOPED' if not changed else 'FAILED', 'completedAt': datetime.now(timezone.utc).isoformat(), 'inputFiles': len(inputs), 'outerPostIdentities': len(outer), 'changedOuterInputs': changed, 'probeBuilds': len(inner['builds']), 'probeMutations': len(inner['mutations']), 'scope': 'Independent reconstruction from captured REQ045 inputs, fresh dependency install from copied cache, repaired verifier only; no browser/server/full suite or real session/deployment claim.'}
(run / 'RESULT.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))
