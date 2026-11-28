from pathlib import Path
import json,zipfile,hashlib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-014'
rows=json.loads((R/'continuity-audit.json').read_text());zpath=P/'outputs/LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip'
results=[]
with zipfile.ZipFile(zpath) as z:
 for row in rows:
  if row['most_recent_prior_immutable_path'] is not None:continue
  rel=row['path'].removeprefix('claude-codex-stage-kit-1.0.1/')
  names=[n for n in z.namelist() if n==rel or n.endswith('/'+rel)];assert len(names)==1,names
  original=z.read(names[0]);current=(S/row['path']).read_bytes();assert current.startswith(original),row['path']
  results.append({'path':row['path'],'held_archive_member':names[0],'archive_prefix_sha256':hashlib.sha256(original).hexdigest(),'prefix_preserved':True})
(R/'archive-continuity-audit.json').write_text(json.dumps({'additional_prefixes':results,'scope':'Five current handoffs preserve adopted Kit1.0.1 archive prefixes; intervening append checkpoints not available in earlier S1A snapshots are not individually reconstructed'},indent=2)+'\n',encoding='utf-8')
print(len(results),'additional archive prefixes verified')
