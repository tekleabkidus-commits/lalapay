"""Freeze the cohesive packet once; all live writes require exact predecessor prefixes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, re, zipfile
from capture import ROOT, BASE, snapshot
def sha(data): return hashlib.sha256(data).hexdigest()
def safe_path(path): return Path('\\\\?\\'+str(path.resolve())) if os.name=='nt' else path
def data(path): return safe_path(path).read_bytes()
def put(path, content):
    p=safe_path(path); p.parent.mkdir(parents=True,exist_ok=True)
    assert not p.exists(),str(path)
    p.write_bytes(content)
def encoded(value): return (json.dumps(value,indent=2)+'\n').encode()
requests=ROOT/'supervision/requests/S1A'
numbers=[int(p.stem[-3:]) for p in requests.glob('S1A-REQ-*.md')]
number=max(numbers)+1; assert number==47, 'Next request changed; reconcile before reserving'
name=f'S1A-REQ-{number:03d}'; frozen=requests/name
assert not frozen.exists() and not (BASE/'CONTINUITY.json').exists()
assert sha(data(ROOT/'supervision/reviews/S1B/REVIEW-INDEX-20260909T2029.json'))=='a5a8405fc86edce2286d068bde2a693d2ce8e202fcb1ad7e4670ceed3b19571e'
assert (ROOT/'supervision/reviews/S1B/fex03/REVIEW-SHA256.json').is_file()
pre=json.loads(data(ROOT/'evidence/e0/resumed/application-errors046-freeze-verification.json'))
body=data(BASE/'HANDOFF-APPEND.md'); marker=b'## E0-CHG-A59 '
assert body.count(marker)==1
live=[]
for item in pre['live']:
    content=data(ROOT/item['path'])
    assert sha(content)==item['after_sha256'] and len(content)==item['after_bytes'] and marker not in content,item['path']
    live.append({'path':item['path'],'before_bytes':len(content),'before_sha256':sha(content),
        'after_bytes':len(content+body),'after_sha256':sha(content+body)})
    blob=BASE/'blobs'/sha(content)
    if blob.exists(): assert data(blob)==content
    else: put(blob,content)
assert len(live)==15
put(BASE/'FREEZE-PREPARATION.json',encoded({'request':name,'live':live,'append_sha256':sha(body),'state':'PREAPPEND'}))
for item in live:
    path=ROOT/item['path']; assert sha(data(path))==item['before_sha256']
    with safe_path(path).open('ab') as handle: handle.write(body)
    assert sha(data(path))==item['after_sha256']
put(BASE/'CONTINUITY.json',encoded({'request':name,'append_sha256':sha(body),'live':live,'status':'ALL15_PREFIXES_PRESERVED_SINGLE_A59'}))

app=snapshot(); members={row['path'] for row in app}
members.update(p.relative_to(ROOT).as_posix() for p in BASE.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
members.update(row['path'] for row in live)
members.update(row['path'] for row in json.loads(data(BASE/'SOURCE-IDENTITIES.json'))['sources'])
members.update([
 'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv',
 'work/FOUNDATION-DB-PROOF-WORKSHEET.md','work/FOUNDATION-DB-PROOF-WORKSHEET-r2.md',
 'work/foundation-db-proof/AS-PREPARED.md','work/foundation-db-proof/SOURCE-IDENTITIES.json',
 'supervision/dispatches/E0-context-and-database-proof-package.md',
 'supervision/requests/S1A/S1A-REQ-046.md','supervision/requests/S1A/S1A-REQ-046/files-manifest.json',
 'evidence/e0/resumed/application-errors046-freeze-verification.json',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T2029.json',
 'supervision/reviews/S1B/r46/REVIEW-EVIDENCE-SHA256.json',
 'supervision/reviews/S1B/fex03/review.md','supervision/reviews/S1B/fex03/REVIEW-SHA256.json',
 'work/application-errors-repair/reviewer-probe/probes/BoundaryIndependentTest.php'])
review='supervision/reviews/S1B/r46/'
members.update(review+r['path'] for r in json.loads(data(ROOT/review/'REVIEW-EVIDENCE-SHA256.json'))['files'])
frozen.mkdir()
rows=[]
for rel in sorted(members):
    assert not Path(rel).is_absolute() and '..' not in Path(rel).parts
    content=data(ROOT/rel); put(frozen/rel,content)
    rows.append({'path':rel,'bytes':len(content),'sha256':sha(content)})
manifest={'request':name,'at_utc':datetime.now(timezone.utc).isoformat(),'branch':'main','HEAD':None,
    'scope':'Context/test-only proof/schema authoring; NOT database execution or stage acceptance',
    'base_request':'S1A-REQ-046 accepted bounded repair; APP045-F01/F02 CLOSED_SCOPED; all A58 prefixes preserved',
    'application_inputs':len(app),'live_prefixes_preserved':15,'files':rows}
put(frozen/'files-manifest.json',encoded(manifest))
request=f'''# {name} — TenantContext and test-only database proof/schema package

S1A requests independent review under the lead context/database-proof dispatch. Read work/dbp/REPORT.md, SOURCE-MAPPING.md, REPRODUCE.md, POSTGRESQL-CASES.md and application/tests/Support/Foundation/README.md in the immutable packet. New code is pending review; no database operation or stage acceptance is claimed.

Local final application + unchanged B045 probe:372 tests/4,332 assertions PASS. PHPStan level8 (app + test support), architecture, standards,34 migration tests and all four actual migration lint checks PASS. Sixteen captured commands retain seven failures and one earlier exit0-with-issues run. All18 real PostgreSQL cases are NOT_RUN/BLOCKED. Review actual context/isolation, safe tenant diagnostic projection, source-consistent DDL/privileges/guards, typed repository ownership, test-only boot exclusion, loader provenance/rights and unchanged execution gates. Do not infer atomicity/DDL validity from mocks/static lint.

The packet has {len(rows)} identified members,812 application inputs and all15 live records with one A59 append. Manifest SHA256 `{sha(encoded(manifest))}`. The append reconciles B+lead accepted046 and APP045-F01/F02 CLOSED_SCOPED once, preserving original045 failures/provenance and046 pending-at-capture evidence. The source2.1.0/approved1.0.1 inputs and original worksheet are unchanged. Previous046 identity/receipt are included; its nested historical packet is referenced in place, not recursively duplicated.

ZIP: outputs/LalaPay-E0-Tenant-Context-Database-Proof-Checkpoint-047.zip. Run work/dbp/verify_package.py against the frozen directory and ZIP to check every member and prefix. Short content-addressed author input blobs are mapped by each run; the current application remains directly runnable after separately identified dependency/runtime setup. No credentials, resolver, DB, public event, route/command, publisher, provisioning, hosted operation or source adoption is enabled.
'''
put(requests/(name+'.md'),request.encode())
zip_path=ROOT/'outputs/LalaPay-E0-Tenant-Context-Database-Proof-Checkpoint-047.zip'
assert not zip_path.exists()
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
    for row in rows: archive.writestr(row['path'],data(frozen/row['path']))
    archive.writestr('files-manifest.json',data(frozen/'files-manifest.json'))
    archive.writestr(name+'.md',request.encode())
print(json.dumps({'request':name,'members':len(rows),'manifest_sha256':sha(encoded(manifest)),
    'zip':zip_path.relative_to(ROOT).as_posix(),'zip_bytes':zip_path.stat().st_size,'zip_sha256':sha(data(zip_path))}))
