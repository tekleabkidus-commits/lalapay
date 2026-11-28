"""Read-only source/link verification plus an immutable as-prepared worksheet copy."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(__file__).resolve().parent
document=ROOT/'work/FOUNDATION-DB-PROOF-WORKSHEET.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
links=re.findall(r'\]\(([^)]+)\)',document.read_text(encoding='utf-8'))
for link in links: assert (document.parent/link.split('#')[0]).resolve().is_file(),link
baseline=ROOT/'implementation-playbook-1.0.1'
catalog={r['path']:r for r in csv.DictReader((baseline/'PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
paths={(document.parent/link.split('#')[0]).resolve() for link in links}
paths.add(baseline/'reference/baseline-2.1.0/docs-engineering/infrastructure/08-OBSERVABILITY.md')
paths.add(baseline/'reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md')
paths.add(baseline/'reference/baseline-2.1.0/docs-engineering/infrastructure/03-NETWORK-AND-EDGE.md')
paths.add(baseline/'engineering/E01/E1.01/README.md')
paths.add(ROOT/'supervision/SUP-008-DB-FIXTURE-SECRET-SCOPE.md')
paths.add(ROOT/'supervision/SUP-009-FIXTURE-TLS-PROPOSAL-SCOPE.md')
paths.add(ROOT/'supervision/SUP-010-FIXTURE-STORE-ENCRYPTION-PROPOSAL.md')
rows=[]
for path in sorted(paths):
    item={'path':path.relative_to(ROOT).as_posix(),'bytes':path.stat().st_size,'sha256':sha(path)}
    if path.is_relative_to(baseline):
        relative=path.relative_to(baseline).as_posix()
        assert item['sha256']==catalog[relative]['sha256'],relative
        item['matches_approved_playbook_inventory']=True
    rows.append(item)
manifest=ROOT/'supervision/requests/S1A/S1A-REQ-045/files-manifest.json'
assert sha(manifest)=='61846f42b9b4bc55dd112e41edd3dffc6db35f780829c6f7ddc583283330b278'
app=[r for r in json.loads(manifest.read_bytes())['files'] if r['path'].startswith('application/')]
for r in app:assert sha(ROOT/r['path'])==r['sha256'],r['path']
assert len(app)==773
assert [p.name for p in (ROOT/'application/database/migrations').iterdir()]==['.gitkeep']
for item in json.loads((ROOT/'evidence/e0/resumed/application-errors045-freeze-verification.json').read_bytes())['live']:
    assert sha(ROOT/item['path'])==item['after_sha256'],item['path']
copy=OUT/'AS-PREPARED.md';assert not copy.exists();copy.write_bytes(document.read_bytes())
receipt=OUT/'SOURCE-IDENTITIES.json';assert not receipt.exists()
receipt.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'worksheet_sha256':sha(document),
 'selected_inputs':rows,'local_links_verified':len(links),'application045_current_files_unchanged':773,
 'all15_A57_records_unchanged':True,'migrations':['.gitkeep'],
 'scope':'Worksheet source/code inspection and hash/link verification only; no application test, SQL, database, credential or runtime action',
 'disposition':'PROPOSED_NOT_ADOPTED; DBP-01 through DBP-05 and FEX D1/D2/D3 remain open',
 'helper_sha256':sha(Path(__file__))},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'worksheet_sha256':sha(document),'receipt_sha256':sha(receipt),'inputs':len(rows),'links':len(links),'application_unchanged':773}))
