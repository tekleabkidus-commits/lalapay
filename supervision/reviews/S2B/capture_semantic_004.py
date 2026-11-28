from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-004';src=root/'supervision/requests/S2A/S2A-REQ-004'
sha=lambda b:hashlib.sha256(b).hexdigest()
manifest_bytes=(src/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(manifest_bytes)=='53b4da0bd37bb0dd90aa2e8bf335c76b096e5d59b466ceeb312295ef052d700d'
assert not out.exists();out.mkdir();manifest=json.loads(manifest_bytes);rows=[]
for r in manifest['files']:
 rel=Path(r['path']);assert not rel.is_absolute() and '..' not in rel.parts
 b=(src/'snapshot'/rel).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes'],rel
 dest=out/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b);assert sha(dest.read_bytes())==r['sha256']
 prior=own/'retest-003/snapshot'/rel
 if not prior.exists():prior=own/'review-001/snapshot'/rel
 old=prior.read_bytes() if prior.exists() else None
 rows.append({'path':rel.as_posix(),'sha256':sha(b),'state':'UNCHANGED' if old==b else 'APPENDED' if old is not None and b.startswith(old) else 'CHANGED' if old is not None else 'ADDED'})
 if rel.parts[0]=='frontend':assert old==b,rel
 for child in ['', 'U0.01','U0.02','U0.03','U0.04']:
  if rel in [Path('delivery/ui/U00')/child/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/child/'SESSION-HANDOFF.md']:assert old is not None and b.startswith(old),rel
(out/'SNAPSHOT-MANIFEST.json').write_bytes(manifest_bytes)
(out/'S2A-REQ-004.md').write_bytes((src.parent/'S2A-REQ-004.md').read_bytes())
record={'captured_at_utc':datetime.now(timezone.utc).isoformat(),'manifest_sha256':sha(manifest_bytes),'verified_files':len(rows),'files':rows}
(out/'CAPTURE-RESULT.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
