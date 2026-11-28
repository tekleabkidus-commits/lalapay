"""Preserve exact owned application inputs before each materially different test run."""
from pathlib import Path
import hashlib, json, sys
root = Path(__file__).resolve().parents[2]
destination = root / 'work/application-errors' / sys.argv[1]
if destination.exists(): raise RuntimeError('Snapshot already exists')
paths = []
for directory in ('app', 'bootstrap', 'config', 'routes', 'tests', 'tools'):
    for path in (root / 'application' / directory).rglob('*'):
        if path.is_file() and 'cache' not in path.parts and path.suffix in ('.php', '.json'):
            paths.append(path)
paths += [root / 'application' / name for name in ('composer.json', 'composer.lock', 'phpunit.xml', 'phpstan.neon')]
rows = []
for path in sorted(paths):
    name = path.relative_to(root).as_posix()
    data = path.read_bytes()
    target = destination / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    rows.append({'path': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
(destination / 'MANIFEST.json').write_text(json.dumps(rows, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'snapshot': str(destination), 'files': len(rows)}))
