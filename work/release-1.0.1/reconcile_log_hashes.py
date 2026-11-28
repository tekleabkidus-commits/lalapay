"""Add raw-byte identities without changing historical records or logs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

ROOT=Path(__file__).resolve().parents[2]
sha=lambda data: hashlib.sha256(data).hexdigest()
rows=[]
for relative,key in [('evidence/documentation-1.0.1/commands','output_sha256'),('evidence/e0/resumed/commands','log_sha256')]:
    for record_path in sorted((ROOT/relative).glob('*.json')):
        record=json.loads(record_path.read_text(encoding='utf-8'))
        log=record_path.with_suffix('.log')
        if key not in record or not log.is_file(): continue
        raw=log.read_bytes()
        # Python's original text-mode read/write contract used universal newlines.
        normalized=raw.decode('utf-8').replace('\r\n','\n').replace('\r','\n').encode('utf-8')
        declared=record[key]
        result='RAW_MATCH' if declared==sha(raw) else 'LEGACY_NORMALIZED_MATCH' if declared==sha(normalized) else 'UNEXPLAINED_MISMATCH'
        rows.append({'record':record_path.relative_to(ROOT).as_posix(),'record_raw_sha256':sha(record_path.read_bytes()),
                     'log':log.relative_to(ROOT).as_posix(),'log_bytes':len(raw),'log_raw_sha256':sha(raw),
                     'legacy_normalized_utf8_sha256':sha(normalized),'original_field':key,'original_declared_sha256':declared,'disposition':result})
result={'finding':'S1B-PKG-001-F01','recorded_at_utc':datetime.now(timezone.utc).isoformat(),
        'result':'FAIL' if any(r['disposition']=='UNEXPLAINED_MISMATCH' for r in rows) else 'PASS',
        'rule':'Historical output_sha256/log_sha256 may bind subprocess text normalized to LF, while write_text saved CRLF on Windows. Raw hashes below bind actual preserved files. Original records/logs and held ZIPs are unchanged.',
        'records':rows,'legacy_affected':sum(r['disposition']=='LEGACY_NORMALIZED_MATCH' for r in rows),
        'raw_matches':sum(r['disposition']=='RAW_MATCH' for r in rows)}
target=ROOT/'evidence/documentation-1.0.1/log-hash-reconciliation.json'
if target.exists(): raise SystemExit('Refuse to replace prior reconciliation; create a new revision instead.')
target.write_bytes((json.dumps(result,indent=2)+'\n').encode())
print(json.dumps({key:value for key,value in result.items() if key!='records'},indent=2))
if result['result']!='PASS': raise SystemExit(1)
