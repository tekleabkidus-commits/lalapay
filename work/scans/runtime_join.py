"""Current installed PHP payload identity comparison; no install, rebuild or application test."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[2];base=ROOT/'work/scans'
rows=json.loads((ROOT/'supervision/reviews/S1B/r48/dependency-copy.json').read_bytes())['files']
assert len(rows)==7804
for row in rows:
    data=(ROOT/'application/vendor'/row['path']).read_bytes()
    assert len(data)==row['bytes'] and hashlib.sha256(data).hexdigest()==row['sha256'],row['path']
actual={p.relative_to(ROOT/'application/vendor').as_posix() for p in (ROOT/'application/vendor').rglob('*') if p.is_file()}
assert actual=={r['path'] for r in rows}
out=base/'RUNTIME-DEPENDENCY-JOIN.json';assert not out.exists()
out.write_text(json.dumps({'status':'PASS','files':len(rows),'basis':'Actual application/vendor bytes match sealed accepted048 dependency-copy.json exactly.',
    'limit':'Post-run file identity comparison; not a new install or signed/remote runtime attestation.'},indent=2)+'\n')
print(json.dumps({'status':'PASS','files':len(rows)}))
