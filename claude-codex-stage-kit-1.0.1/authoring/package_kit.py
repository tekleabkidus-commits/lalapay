"""Package this kit after validation and verify every archived byte."""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def files():
    return sorted((p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'), key=lambda p: p.relative_to(ROOT).as_posix())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir', type=Path, default=ROOT.parent / 'outputs')
    args = parser.parse_args()
    if args.output_dir.resolve().is_relative_to(ROOT.resolve()):
        raise SystemExit('Output directory must be outside the packaged kit')
    subprocess.run([sys.executable, str(ROOT / 'authoring/validate_kit.py')], check=True)
    verification = json.loads((ROOT / 'VALIDATION-RESULTS.json').read_text(encoding='utf-8'))
    if verification['result'] != 'PASS':
        raise SystemExit('Validation must pass before packaging')
    manifest = ROOT / 'PACKAGE-CONTENTS-SHA256.csv'
    with manifest.open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['path', 'bytes', 'sha256'])
        for p in files():
            if p == manifest:
                continue
            data = p.read_bytes()
            writer.writerow([p.relative_to(ROOT).as_posix(), len(data), sha(data)])
    out = args.output_dir.resolve()
    if out.is_relative_to(ROOT.resolve()):
        raise SystemExit('Output directory must be outside the packaged kit')
    out.mkdir(parents=True, exist_ok=True)
    archive = out / 'LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip'
    prefix = 'LalaPay-Claude-Codex-Stage-Kit-1.0.1/'
    included = files()
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in included:
            z.write(p, prefix + p.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None or len(z.infolist()) != len(included):
            raise RuntimeError('ZIP integrity failure')
        for p in included:
            if z.read(prefix + p.relative_to(ROOT).as_posix()) != p.read_bytes():
                raise RuntimeError('ZIP byte mismatch: ' + str(p))
    checksum = sha(archive.read_bytes())
    archive.with_suffix('.zip.sha256').write_text(checksum + '  ' + archive.name + '\n', encoding='ascii')
    report = {'artifact': archive.name, 'sha256': checksum, 'bytes': archive.stat().st_size, 'files': len(included),
              'archive_byte_verification': 'PASS', 'documentation_validation': verification['result'],
              'counts': verification['counts'], 'limitations': verification['limitations']}
    (out / 'LalaPay-Claude-Codex-Stage-Kit-1.0.1-Verification.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
