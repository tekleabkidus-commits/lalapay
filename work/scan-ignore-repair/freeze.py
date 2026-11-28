"""Freeze the two-finding repair and append once, preserving all predecessor state."""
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
assert number==50,'Request sequence changed; reconcile before freeze'
name='S1A-REQ-050';frozen=requests/name;assert not frozen.exists()
assert json.loads(read(BASE/'AUDIT.json'))['status']=='PASS'
prior=requests/'S1A-REQ-049';live=[];body=read(BASE/'HANDOFF-APPEND.md');marker=b'## E0-CHG-A62 ';assert body.count(marker)==1
for row in json.loads(read(prior/'work/scans/CONTINUITY.json'))['live']:
    content=read(ROOT/row['path']);assert len(content)==row['after_bytes'] and sha(content)==row['after_sha256'] and marker not in content
    live.append({'path':row['path'],'before_bytes':len(content),'before_sha256':sha(content),'after_bytes':len(content+body),'after_sha256':sha(content+body)})
    put(BASE/'blobs'/sha(content),content)
assert len(live)==15
put(BASE/'FREEZE-PREPARATION.json',encoded({'request':name,'state':'PREAPPEND','live':live,'append_sha256':sha(body)}))
for row in live:
    path=ROOT/row['path'];assert sha(read(path))==row['before_sha256']
    with safe(path).open('ab') as handle:handle.write(body)
    assert sha(read(path))==row['after_sha256']
put(BASE/'CONTINUITY.json',encoded({'request':name,'live':live,'append_sha256':sha(body),'status':'ALL15_PRESERVED_SINGLE_A62'}))
app=snapshot();assert len(app)==823
members={r['path'] for r in app}|set(json.loads(read(BASE/'EVIDENCE-SELECTION.json'))['files'])
members.update(p.relative_to(ROOT).as_posix() for p in BASE.iterdir() if p.is_file())
members.update(p.relative_to(ROOT).as_posix() for p in (BASE/'blobs').iterdir() if p.is_file())
members.update(r['path'] for r in live)
members.update(r['path'] for r in json.loads(read(BASE/'SOURCE-IDENTITIES.json'))['sources'])
pin=json.loads(read(ROOT/'application/tooling/security/toolchain.json'))['frontend_reference'];front_manifest=ROOT/pin['manifest']
assert sha(read(front_manifest))==pin['sha256'];members.add(pin['manifest'])
for row in json.loads(read(front_manifest))['files']:
    if row['path'].startswith('frontend/'):
        relative=pin['root']+'/'+row['path'].removeprefix('frontend/');assert sha(read(ROOT/relative))==row['sha256'];members.add(relative)
members.update(['implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv',
 'supervision/dispatches/E0-blocking-scans-and-ci-package.md','supervision/requests/S1A/S1A-REQ-049.md','supervision/requests/S1A/S1A-REQ-049/files-manifest.json',
 'evidence/e0/resumed/scans-ci049-freeze-verification.json','supervision/reviews/S1B/REVIEW-INDEX-20260910T1527.json',
 'supervision/reviews/S1B/r49/REVIEW-EVIDENCE-SHA256.json','supervision/monitoring/S1B-REV-049-LEAD-DISPOSITION.md',
 'supervision/monitoring/S1B-REV-049-identity.json','.github/workflows/documentation-baseline.yml'])
members.update('work/scans/tools/'+name for name in ('gitleaks.exe','checksums.txt','PROVENANCE.json','release.json','version.txt'))
review='supervision/reviews/S1B/r49/'
members.update(review+r['path'] for r in json.loads(read(ROOT/review/'REVIEW-EVIDENCE-SHA256.json'))['files'])
rows=[];frozen.mkdir()
for relative in sorted(members):
    assert not Path(relative).is_absolute() and '..' not in Path(relative).parts
    content=read(ROOT/relative);put(frozen/relative,content);rows.append({'path':relative,'bytes':len(content),'sha256':sha(content)})
assert len(list((BASE/'blobs').iterdir()))==275
manifest={'request':name,'at_utc':datetime.now(timezone.utc).isoformat(),'branch':'main','HEAD':None,'remotes':[],
 'base_request':'S1A-REQ-049 REPAIR REQUIRED; SCN049-F01/F02 OPEN pending independent retest',
 'application_inputs':len(app),'live_prefixes_preserved':15,'blobs':{'run_input_versions':260,'preserved_prior_handoffs':15,'total':275},'files':rows}
put(frozen/'files-manifest.json',encoded(manifest))
request=f'''# S1A-REQ-050 — native-ignore boundary and truthful stdin detection repair

Independent retest requested for SCN049-F01/F02. Both P2 findings remain OPEN; original049 is REPAIR REQUIRED and accepted048 is unchanged. Read frozen work/scan-ignore-repair/REPORT.md, REPRODUCE.md, APPLICATION-DELTA.json, COMMANDS.json, PROOF-DISPOSITIONS.json and AUDIT.json. All15 A62 appends reconcile the complete B049 report and lead disposition once, without closure or template reset.

Native target/cwd and controlled ignore inputs now fail closed before/after scans; unauthorized bytes are preserved. Actual pinned directory/Git/stdin controls demonstrate native suppression and repaired denial. Valid native stdin findings retain an explicit hashed stream location, native exit20 and safe rule/line evidence. Detection proof requires actual expected findings; original status-only PASS claims remain preserved/disqualified for that scope.

Final14 policy tests, actual directory/stdin/evidence-based Git controls and the changed fixed secret-lane integration PASS within their stated scopes. Actual lane remains BLOCKED/exit2 for four missing scopes;22 source partitions/four frozen039 artifacts and enhanced seeded controls pass. Other Foundation peers in aggregate controls are explicitly synthetic; no broad PHP/dependency/migration/Foundation rerun. Twelve captured commands preserve two author reproductions and9876 input joins.823 application inputs/four changed security files; PHP/SQL/locks/CI runner/source/frontend unchanged.

Manifest{len(rows)} members SHA256 `{sha(encoded(manifest))}`;275 blobs (260 command-input versions +15 A61 handoffs),354 sealed B049 entries,156 frozen frontend files,70 separately bound nonexported synthetic input identities,all15 preserved prefixes/single A62. All1920 frozen049 members and its original ZIP were verified; full historical tree is referenced in place, not recursively duplicated.

ZIP outputs/LalaPay-E0-Secret-Scan-Repair-Checkpoint-050.zip. Verify every member with work/scan-ignore-repair/verify_package.py and independently retest both findings. The first F01-phase Git control's PASS still included F02's parser failure; it is explicitly disqualified as stdin detection proof and superseded by actual-exit/finding controls. No earlier evidence is rewritten. Full E0.06/E0, PG18/G004/source/qualified/hosted/security/artifact/signed/remote/health/deployment-N−1 gates remain open.
'''
put(requests/(name+'.md'),request.encode())
archive=ROOT/'outputs/LalaPay-E0-Secret-Scan-Repair-Checkpoint-050.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as zipped:
    for row in rows:zipped.writestr(row['path'],read(frozen/row['path']))
    zipped.writestr('files-manifest.json',encoded(manifest));zipped.writestr(name+'.md',request.encode())
print(json.dumps({'request':name,'members':len(rows),'manifest_sha256':sha(encoded(manifest)),'zip_bytes':archive.stat().st_size,'zip_sha256':sha(read(archive))}))
