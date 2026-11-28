"""Freeze one cohesive scan package; append once to existing live records with exact prefix preconditions."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,zipfile
from capture import ROOT,BASE,snapshot
def safe(p):return Path('\\\\?\\'+str(p.resolve())) if os.name=='nt' else p
def read(p):return safe(p).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
def encoded(v):return (json.dumps(v,indent=2)+'\n').encode()
def put(p,b):
    p=safe(p);p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists(),str(p);p.write_bytes(b)
requests=ROOT/'supervision/requests/S1A';number=max(int(p.stem[-3:]) for p in requests.glob('S1A-REQ-*.md'))+1
assert number==49,'Request sequence changed; reconcile before freeze'
name='S1A-REQ-049';frozen=requests/name;assert not frozen.exists()
audit=json.loads(read(BASE/'FINAL-AUDIT.json'));assert audit['status']=='PASS'
prior=requests/'S1A-REQ-048';live=[];body=read(BASE/'HANDOFF-APPEND.md');marker=b'## E0-CHG-A61 ';assert body.count(marker)==1
for row in json.loads(read(prior/'work/tenant-write-repair/CONTINUITY.json'))['live']:
    content=read(ROOT/row['path']);assert len(content)==row['after_bytes'] and sha(content)==row['after_sha256'] and marker not in content
    live.append({'path':row['path'],'before_bytes':len(content),'before_sha256':sha(content),'after_bytes':len(content+body),'after_sha256':sha(content+body)})
    put(BASE/'blobs'/sha(content),content)
assert len(live)==15
put(BASE/'FREEZE-PREPARATION.json',encoded({'request':name,'state':'PREAPPEND','live':live,'append_sha256':sha(body)}))
for row in live:
    path=ROOT/row['path'];assert sha(read(path))==row['before_sha256']
    with safe(path).open('ab') as handle:handle.write(body)
    assert sha(read(path))==row['after_sha256']
put(BASE/'CONTINUITY.json',encoded({'request':name,'live':live,'append_sha256':sha(body),'status':'ALL15_PRESERVED_SINGLE_A61'}))
app=snapshot();assert len(app)==823
members={r['path'] for r in app}|set(json.loads(read(BASE/'FINAL-EVIDENCE-SELECTION.json'))['files'])
members.update(p.relative_to(ROOT).as_posix() for p in BASE.iterdir() if p.is_file())
members.update(p.relative_to(ROOT).as_posix() for p in (BASE/'blobs').iterdir() if p.is_file())
members.update(r['path'] for r in live)
members.update(r['path'] for r in json.loads(read(BASE/'FINAL-SOURCE-IDENTITIES.json'))['sources'])
pin=json.loads(read(ROOT/'application/tooling/security/toolchain.json'))['frontend_reference']
front_manifest=ROOT/pin['manifest'];assert sha(read(front_manifest))==pin['sha256'];members.add(pin['manifest'])
for row in json.loads(read(front_manifest))['files']:
    if row['path'].startswith('frontend/'):
        relative=pin['root']+'/'+row['path'].removeprefix('frontend/');assert sha(read(ROOT/relative))==row['sha256'];members.add(relative)
members.update(['implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv',
 'supervision/dispatches/E0-blocking-scans-and-ci-package.md','supervision/requests/S1A/S1A-REQ-048.md',
 'supervision/requests/S1A/S1A-REQ-048/files-manifest.json','evidence/e0/resumed/tenant-mutation-repair048-freeze-verification.json',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T2143.json','supervision/reviews/S1B/r48/REVIEW-EVIDENCE-SHA256.json',
 '.github/workflows/documentation-baseline.yml'])
review='supervision/reviews/S1B/r48/'
members.update(review+r['path'] for r in json.loads(read(ROOT/review/'REVIEW-EVIDENCE-SHA256.json'))['files'])
rows=[];frozen.mkdir()
for relative in sorted(members):
    assert not Path(relative).is_absolute() and '..' not in Path(relative).parts
    content=read(ROOT/relative);put(frozen/relative,content);rows.append({'path':relative,'bytes':len(content),'sha256':sha(content)})
assert len(list((BASE/'blobs').iterdir()))==276
manifest={'request':name,'at_utc':datetime.now(timezone.utc).isoformat(),'branch':'main','HEAD':None,'remotes':[],
 'base_request':'S1A-REQ-048 scoped repair accepted by B and lead; DBP047-F01 CLOSED_SCOPED_048',
 'application_inputs':len(app),'live_prefixes_preserved':15,'blobs':{'run_input_versions':261,'preserved_prior_handoffs':15,'total':276},'files':rows}
put(frozen/'files-manifest.json',encoded(manifest))
request=f'''# S1A-REQ-049 — actual blocking scans and Foundation CI integration

Independent review requested for the lead-authorized scans/CI package. Read frozen work/scans/REPORT.md, SOURCE-MAPPING.md, REPRODUCE.md, FINAL-APPLICATION-DELTA.json, FINAL-COMMANDS.json, FINAL-AUDIT.json and FINAL-EVIDENCE-SELECTION.json. Original2.1.0/approved1.0.1 and accepted048 remain unchanged. DBP047-F01 CLOSED_SCOPED_048 is reconciled once in all15 A61 appends; no other acceptance is claimed.

Real Composer/npm advisory scans and isolated script-disabled installs PASS at their captured fetch times;102 Composer/61 installed npm metadata joins and7804 current application vendor identity checks PASS. Actual Gitleaks passes22 source partitions/four frozen frontend artifacts. The initial public-checksum false positive and capture preparation race remain evidence; no scanner rule/ignore weakened. Actual seeded secret/dependency/Git controls PASS. Final10 policy/14 runner tests PASS. The integrated run's configured373 tests3917 assertions/static/architecture/migration/dependency commands passed, but Foundation is BLOCKED/nonzero. Documentary nested PASS_WITH_SKIPS and actual Git/diff/current release/PG/security/deploy blockers remain visible.

The integrated run precedes four final defensive Python guards and a corrected README section pointer; final focused controls, saved-output interpretation and a fresh source scan bind those final changes. No broad rerun or retroactive input claim. Thirteen captures preserve four nonzero outcomes plus one separate pre-scanner preparation failure. Proposed remote CI is inactive and has unresolved real runner/owner/provenance/bootstrap inputs. No database, credential, UI mutation, hosted job or source adoption.

Manifest{len(rows)} members SHA256 `{sha(encoded(manifest))}`;823 application inputs/12 delta paths;276 blobs (261 run-input versions +15 A60 handoffs);39 sealed B048 entries;156 frozen owner-provided frontend files;all15 preserved prefixes/single A61. Full historical048 tree remains referenced in place, not recursively duplicated.

ZIP outputs/LalaPay-E0-Blocking-Scans-CI-Checkpoint-049.zip. Verify every frozen/ZIP member with work/scans/verify_package.py. Independent review should test real scan interpretation, missing-scope failure and negative enforcement; retain original results. Full E0.06/E0, PostgreSQL18 cases, G004/source/qualified/hosting/security/health/signed/remote/deployment-N−1 gates remain open.
'''
put(requests/(name+'.md'),request.encode())
archive=ROOT/'outputs/LalaPay-E0-Blocking-Scans-CI-Checkpoint-049.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as zipped:
    for row in rows:zipped.writestr(row['path'],read(frozen/row['path']))
    zipped.writestr('files-manifest.json',encoded(manifest));zipped.writestr(name+'.md',request.encode())
print(json.dumps({'request':name,'members':len(rows),'manifest_sha256':sha(encoded(manifest)),'zip_bytes':archive.stat().st_size,'zip_sha256':sha(read(archive))}))
