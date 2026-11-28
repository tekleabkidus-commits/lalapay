"""Rebuild static outputs and prove every existing live record remains byte-identical."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    live = list(ROOT.glob('engineering/**/SESSION-HANDOFF.md')) + list(ROOT.glob('ui/**/SESSION-HANDOFF.md'))
    live += [ROOT / n for n in ['CONTINUITY-REGISTER.md', 'FINDINGS-REGISTER.md', 'SUGGESTIONS-AND-DECISIONS.md']]
    before = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in live}
    extra = [ROOT/'SESSION-CONTRACT.md', ROOT/'REVIEW-AND-FIX-WORKFLOW.md']
    extra += [p for name in ['execution-evidence','reviews'] for p in (ROOT/name).rglob('*') if p.is_file()]
    extra_before = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in extra}
    subprocess.run([sys.executable, str(ROOT / 'authoring/build_kit.py')], check=True)
    changed = [name for name, digest in before.items() if not (ROOT / name).is_file() or hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest]
    changed += [name for name,digest in extra_before.items() if not (ROOT/name).is_file() or hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest]
    report = {'result': 'FAIL' if changed else 'PASS', 'checked_at_utc': datetime.now(timezone.utc).isoformat(),
              'existing_live_files': len(before), 'changed_live_files': changed,
              'protected_additional_files': len(extra_before), 'live_sha256': before, 'additional_sha256': extra_before,
              'builder_sha256': hashlib.sha256((ROOT/'authoring/build_kit.py').read_bytes()).hexdigest(),
              'method': 'SHA-256 snapshot of every existing live handoff and register before and after a full static rebuild.',
              'limitation': 'Proves preservation for the checked rebuild; does not validate the truth of any progress entry.'}
    (ROOT / 'LIVE-RECORDS-PRESERVATION.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))
    if changed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
