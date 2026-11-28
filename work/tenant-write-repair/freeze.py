"""One repair packet and one append per live record; no replacement of predecessor state."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,zipfile
from capture import ROOT,BASE,snapshot
def safe(p): return Path('\\\\?\\'+str(p.resolve())) if os.name=='nt' else p
def read(p): return safe(p).read_bytes()
def sha(b): return hashlib.sha256(b).hexdigest()
def encoded(v): return (json.dumps(v,indent=2)+'\n').encode()
def put(p,b):
    p=safe(p);p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists(),str(p);p.write_bytes(b)
requests=ROOT/'supervision/requests/S1A'
number=max(int(p.stem[-3:]) for p in requests.glob('S1A-REQ-*.md'))+1
assert number==48,'Request sequence changed; reconcile before freeze'
name='S1A-REQ-048';frozen=requests/name;assert not frozen.exists()
index=ROOT/'supervision/reviews/S1B/REVIEW-INDEX-20260909T2114.json'
assert sha(read(index))=='0b8295b26d7d767650e048f0c515d285f9a45e579916bd851322259b1a70263b'
prior=requests/'S1A-REQ-047';live=[];body=read(BASE/'HANDOFF-APPEND.md');marker=b'## E0-CHG-A60 '
assert body.count(marker)==1
for row in json.loads(read(prior/'work/dbp/CONTINUITY.json'))['live']:
    content=read(ROOT/row['path']);assert len(content)==row['after_bytes'] and sha(content)==row['after_sha256'] and marker not in content
    live.append({'path':row['path'],'before_bytes':len(content),'before_sha256':sha(content),'after_bytes':len(content+body),'after_sha256':sha(content+body)})
    put(BASE/'blobs'/sha(content),content)
assert len(live)==15
put(BASE/'FREEZE-PREPARATION.json',encoded({'request':name,'state':'PREAPPEND','live':live,'append_sha256':sha(body)}))
for row in live:
    path=ROOT/row['path'];assert sha(read(path))==row['before_sha256']
    with safe(path).open('ab') as handle:handle.write(body)
    assert sha(read(path))==row['after_sha256']
put(BASE/'CONTINUITY.json',encoded({'request':name,'live':live,'append_sha256':sha(body),'status':'ALL15_PRESERVED_SINGLE_A60'}))
app=snapshot();members={r['path'] for r in app}
members.update(p.relative_to(ROOT).as_posix() for p in BASE.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
members.update(r['path'] for r in live)
members.update(r['path'] for r in json.loads(read(BASE/'SOURCE-IDENTITIES.json'))['sources'])
members.update([
 'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv',
 'supervision/dispatches/E0-context-and-database-proof-package.md',
 'supervision/dispatches/E0-blocking-scans-and-ci-package.md',
 'supervision/requests/S1A/S1A-REQ-047.md','supervision/requests/S1A/S1A-REQ-047/files-manifest.json',
 'evidence/e0/resumed/context-db-proof047-freeze-verification.json',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T2114.json','supervision/reviews/S1B/r47/REVIEW-EVIDENCE-SHA256.json',
 'work/application-errors-repair/reviewer-probe/probes/BoundaryIndependentTest.php'])
review='supervision/reviews/S1B/r47/'
members.update(review+r['path'] for r in json.loads(read(ROOT/review/'REVIEW-EVIDENCE-SHA256.json'))['files'])
rows=[];frozen.mkdir()
for relative in sorted(members):
    assert not Path(relative).is_absolute() and '..' not in Path(relative).parts
    content=read(ROOT/relative);put(frozen/relative,content)
    rows.append({'path':relative,'bytes':len(content),'sha256':sha(content)})
assert len(list((BASE/'blobs').iterdir()))==256
manifest={'request':name,'at_utc':datetime.now(timezone.utc).isoformat(),'branch':'main','HEAD':None,
 'base_request':'S1A-REQ-047 REPAIR REQUIRED; DBP047-F01 OPEN pending retest',
 'application_inputs':len(app),'live_prefixes_preserved':15,
 'blobs':{'run_input_versions':241,'preserved_prior_handoffs':15,'total':256},'files':rows}
put(frozen/'files-manifest.json',encoded(manifest))
request=f'''# S1A-REQ-048 — ordinary Eloquent tenant mutation repair

S1A requests independent retest of DBP047-F01. Finding remains OPEN; source2.1.0/approved1.0.1 and047 originals are unchanged. Read frozen work/tenant-write-repair/REPORT.md, REPRODUCE.md, SOURCE-IDENTITIES.json, APPLICATION-DELTA.json and COMMANDS.json. Actual trait/base-query mutation enforcement now covers ordinary bulk and eventless paths, with explicit fail-closed unsupported forms and positive same-tenant behavior. No architecture/standards rule weakened; no DB qualification claimed.

Final full application plus unchanged B045 and B047 probes380 tests/4594 assertions PASS, strict issue flags/no result cache. PHPStan level8, architecture/standards PASS. Seven new tests260 assertions. Ten captured commands preserve three nonzero failures. Actual SQL generation/pretend uses zero PDO calls. Migration/proof/log/lock implementations are unchanged; all18 PG cases remain NOT_RUN/BLOCKED.

Manifest{len(rows)} members SHA256 `{sha(encoded(manifest))}`;815 application inputs/five delta paths,256 blobs (241 command-input versions +15 prior handoffs),85 sealed B047 entries,all15 exact A59 prefixes/single A60. Original047's1274 frozen members were verified before appending; its full historical tree is referenced in place, not recursively repackaged.

ZIP outputs/LalaPay-E0-Tenant-Mutation-Repair-Checkpoint-048.zip. The packet's verifier compares every frozen/ZIP member and live prefix. Stable scan/CI preparation remains outside this repair; resume that lead dispatch after submission unless a confirmed repair finding takes priority. No credentials, database, source adoption, UI product change, hosted action or stage acceptance.
'''
put(requests/(name+'.md'),request.encode())
archive=ROOT/'outputs/LalaPay-E0-Tenant-Mutation-Repair-Checkpoint-048.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as zipped:
    for row in rows:zipped.writestr(row['path'],read(frozen/row['path']))
    zipped.writestr('files-manifest.json',encoded(manifest));zipped.writestr(name+'.md',request.encode())
print(json.dumps({'request':name,'members':len(rows),'manifest_sha256':sha(encoded(manifest)),
 'zip_bytes':archive.stat().st_size,'zip_sha256':sha(read(archive))}))
