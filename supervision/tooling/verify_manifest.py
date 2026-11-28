"""Verify a frozen review manifest with an explicit entry base; never execute inputs."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', required=True, type=Path)
    parser.add_argument('--entry-base', required=True, type=Path)
    parser.add_argument('--entry-path-key', choices=('path', 'archivePath'), default='path')
    parser.add_argument('--expected-sha256', required=True)
    parser.add_argument('--expected-count', type=int)
    parser.add_argument('--report', type=Path)
    parser.add_argument('--expected-report-sha256')
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    workspace = Path(__file__).resolve().parents[2]
    monitoring = (workspace / 'supervision/monitoring').resolve()
    output = args.output.resolve()
    if not output.is_relative_to(monitoring) or output == monitoring or output.exists():
        parser.error('Use a new output file under supervision/monitoring; existing evidence is never replaced.')
    if not re.fullmatch(r'[0-9a-f]{64}', args.expected_sha256):
        parser.error('Expected manifest SHA256 must be 64 lowercase hexadecimal characters.')
    if bool(args.report) != bool(args.expected_report_sha256):
        parser.error('Supply both --report and --expected-report-sha256, or neither.')
    manifest = args.manifest.resolve()
    base = args.entry_base.resolve()
    result = {
        'checked_at_utc': datetime.now(timezone.utc).isoformat(),
        'manifest': str(manifest), 'entry_base': str(base),
        'entry_path_key': args.entry_path_key,
        'expected_manifest_sha256': args.expected_sha256,
        'expected_count': args.expected_count, 'entries': 0,
        'verified_entries': 0, 'errors': [],
        'scope': 'Lead identity verification only. No code, commands, tests or qualification are executed or accepted.',
        'verifier_sha256': digest(Path(__file__).read_bytes()),
    }
    errors = result['errors']
    try:
        raw = manifest.read_bytes()
        result['manifest_sha256'] = digest(raw)
        if result['manifest_sha256'] != args.expected_sha256:
            raise ValueError('Manifest identity differs from the supplied expected hash.')
        rows = json.loads(raw.decode('utf-8-sig'))['files']
        if not isinstance(rows, list):
            raise ValueError('Manifest files must be an array.')
        result['entries'] = len(rows)
        if args.expected_count is not None and len(rows) != args.expected_count:
            errors.append({'error': 'Entry count differs from expected count.'})
        seen = set()
        seen_logical = set()
        for row in rows:
            label = row.get('path') if isinstance(row, dict) else None
            try:
                if not isinstance(label, str) or not label or Path(label).is_absolute():
                    raise ValueError('Expected a nonempty relative entry path.')
                logical = (base / label).resolve()
                logical_identity = os.path.normcase(str(logical))
                if not logical.is_relative_to(base) or logical_identity in seen_logical:
                    raise ValueError('Logical entry escapes its base or duplicates an earlier path.')
                seen_logical.add(logical_identity)
                physical = row.get(args.entry_path_key)
                if not isinstance(physical, str) or not physical or Path(physical).is_absolute():
                    raise ValueError('Expected a nonempty relative physical entry path.')
                target = (base / physical).resolve()
                identity = os.path.normcase(str(target))
                if not target.is_relative_to(base) or identity in seen:
                    raise ValueError('Entry escapes its explicit base or duplicates an earlier target.')
                seen.add(identity)
                if type(row['bytes']) is not int or row['bytes'] < 0:
                    raise ValueError('Expected a nonnegative integer byte count.')
                if not isinstance(row['sha256'], str) or not re.fullmatch(r'[0-9a-f]{64}', row['sha256']):
                    raise ValueError('Invalid expected entry SHA256.')
                data = target.read_bytes()
                if len(data) != row['bytes'] or digest(data) != row['sha256']:
                    raise ValueError('Entry bytes or hash differ from the manifest.')
                result['verified_entries'] += 1
            except (OSError, ValueError, KeyError, TypeError) as error:
                errors.append({'path': label, 'error': str(error), 'error_type': type(error).__name__})
        if manifest.read_bytes() != raw:
            errors.append({'error': 'Manifest changed during verification.'})
        if args.report:
            result['report'] = str(args.report.resolve())
            result['report_sha256'] = digest(args.report.read_bytes())
            if result['report_sha256'] != args.expected_report_sha256:
                errors.append({'error': 'Report hash differs from the supplied expected identity.'})
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append({'error': str(error), 'error_type': type(error).__name__})
    result['identity_result'] = 'FAIL' if errors else 'PASS'
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('x', encoding='utf-8') as destination:
        json.dump(result, destination, indent=2, ensure_ascii=False)
        destination.write('\n')
    print(json.dumps({
        'identity_result': result['identity_result'], 'entries': result['entries'],
        'verified_entries': result['verified_entries'], 'error_count': len(errors),
        'output': str(output),
    }, ensure_ascii=True))
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
