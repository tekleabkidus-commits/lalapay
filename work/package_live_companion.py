"""Capture current live records/evidence additively; never restore or overwrite a live file."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,zipfile,os
ROOT=Path(__file__).resolve().parents[1];KIT=ROOT/'claude-codex-stage-kit-1.0.1'
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha(p):return sha_bytes(p.read_bytes())
now=datetime.now(timezone.utc);stamp=now.strftime('%Y%m%dT%H%M%S')
out=ROOT/'outputs'/('LalaPay-1.0.1-Live-Handoffs-and-Validation-'+stamp+'.zip')
assert not out.exists()
live=json.loads((KIT/'LIVE-RECORDS-PRESERVATION.json').read_text(encoding='utf-8'))['live_sha256']
names={str((KIT/p).relative_to(ROOT)).replace('\\','/') for p in live}
for base in ['evidence','claude-codex-stage-kit-1.0.1/execution-evidence','claude-codex-stage-kit-1.0.1/reviews']:
 names.update(p.relative_to(ROOT).as_posix() for p in (ROOT/base).rglob('*') if p.is_file() and p.suffix!='.pyc' and '__pycache__' not in p.parts)
for base in ['delivery/engineering','delivery/ui']:
 names.update(p.relative_to(ROOT).as_posix() for p in (ROOT/base).rglob('*.md'))
indexed_evidence=[]
for base in ['supervision/reviews/S1B','supervision/reviews/S2B']:
 review_root=ROOT/base
 for directory,children,files in os.walk(review_root):
  children[:]=[n for n in children if n not in {'vendor','node_modules','npm-cache','.git','__pycache__','.phpunit.cache','.phpstan-cache'}]
  for name in files:
   p=Path(directory)/name
   if (name.startswith(('S1B-','S2B-')) and name.endswith('.md')) or name.startswith(('REVIEW-INDEX','FINAL-EVIDENCE-VERIFICATION')):
    names.add(p.relative_to(ROOT).as_posix())
   if name!='REVIEW-EVIDENCE-SHA256.json' and not (name.startswith('REPORT-MANIFEST') and name.endswith('.json')):continue
   names.add(p.relative_to(ROOT).as_posix())
   value=json.loads(p.read_text(encoding='utf-8-sig'))
   for row in value.get('files',[]):
    if not isinstance(row,dict) or not {'path','sha256'}<=row.keys():continue
    candidates=[]
    for origin in [p.parent,review_root]:
     candidate=(origin/row['path']).resolve()
     if candidate.is_relative_to(review_root.resolve()) and candidate.is_file() and sha(candidate)==row['sha256'] and candidate not in candidates:candidates.append(candidate)
    assert candidates,('Indexed evidence missing or changed; inspect before capture',str(p),row['path'])
    selected=candidates[0];names.add(selected.relative_to(ROOT).as_posix())
    indexed_evidence.append({'manifest':p.relative_to(ROOT).as_posix(),'declared_path':row['path'],'captured_path':selected.relative_to(ROOT).as_posix(),'sha256':row['sha256']})
names.update(p.relative_to(ROOT).as_posix() for p in (ROOT/'supervision').glob('SUP-*.md'))
names.update(p.relative_to(ROOT).as_posix() for p in (ROOT/'supervision/requests/S1A').glob('S1A-REQ-*.md'))
names.update(p.relative_to(ROOT).as_posix() for p in (ROOT/'supervision/requests/S2A').glob('S2A-REQ-*.md'))
names.update(p.relative_to(ROOT).as_posix() for p in (ROOT/'implementation-playbook-1.0.1/registers').glob('*.csv'))
names.update(p.relative_to(ROOT).as_posix() for p in (ROOT/'reviews').rglob('*') if p.is_file())
names.update(['supervision/CONTROL.json','supervision/DECISIONS.md','claude-codex-stage-kit-1.0.1/LIVE-RECORDS-GUIDE.md','claude-codex-stage-kit-1.0.1/LIVE-RECORDS-PRESERVATION.json','claude-codex-stage-kit-1.0.1/RELEASE-NOTES.md','work/package_live_companion.py'])
names.update(['supervision/PROGRESS.md','supervision/DOCUMENTATION-POLICY.md','outputs/LalaPay-1.0.1-Delivery-Guide.md','outputs/LalaPay-Implementation-Playbook-1.0.1-Verification.json','outputs/LalaPay-Claude-Codex-Stage-Kit-1.0.1-Verification.json','outputs/LalaPay-Implementation-Playbook-1.0.1.zip.sha256','outputs/LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip.sha256'])
names={n for n in names if (ROOT/n).is_file()}
# Read each member once, then verify it did not change during capture.
blobs={n:(ROOT/n).read_bytes() for n in sorted(names)}
assert all(sha_bytes(blobs[r['captured_path']])==r['sha256'] for r in indexed_evidence)
held={'LalaPay-Implementation-Playbook-1.0.1.zip':'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b','LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip':'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d','LalaPay-2.1.0-Updated-Documentation.zip':'5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552'}
assert all(sha(ROOT/'outputs'/n)==h for n,h in held.items())
comparisons=[]
with zipfile.ZipFile(ROOT/'outputs/LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip') as z:
 for rel in live:
  candidates=[n for n in z.namelist() if n.endswith('/'+rel)]
  assert len(candidates)==1,(rel,candidates)
  old=z.read(candidates[0]);new=blobs['claude-codex-stage-kit-1.0.1/'+rel]
  if old==new:state='BYTE_IDENTICAL'
  elif new.startswith(old):state='EXACT_PREFIX_PLUS_APPENDS'
  elif new.replace(b'\r\n',b'\n').startswith(old.replace(b'\r\n',b'\n')):state='LF_NORMALIZED_PREFIX_PLUS_APPENDS'
  else:state='CONTENT_RECONCILIATION_REQUIRED'
  comparisons.append({'path':rel,'archive_sha256':sha_bytes(old),'current_sha256':sha_bytes(new),'disposition':state})
assert not [r for r in comparisons if r['disposition']=='CONTENT_RECONCILIATION_REQUIRED'], 'Inspect live differences before packaging'
original=json.loads((ROOT/'evidence/documentation-1.0.1/before-sha256.json').read_text(encoding='utf-8'))['roots'];checked=0
for base,files in original.items():
 for rel,h in files.items():assert sha(ROOT/base/rel)==h
 checked+=len(files)
changed_during_capture=[n for n,b in blobs.items() if sha(ROOT/n)!=sha_bytes(b)]
assert not changed_during_capture,changed_during_capture
receipt={'at_utc':now.isoformat(),'purpose':'Additive latest live records and validation; no source/archive replacement','held_archive_hashes_unchanged':held,'original_files_unchanged':checked,'live_record_count':len(live),'live_comparison_to_approved_archive':comparisons,'capture_stability':'All selected inputs byte-identical before/after capture','snapshot_boundary':'Records can advance after this capture; compare and append by stable IDs. Never extract over a newer working kit.','review_state':'Read latest dated execution/review entries; prior PENDING/FAIL entries remain chronological evidence. Source candidates are separate NOT_ADOPTED artifacts.','files':[{'path':n,'bytes':len(b),'sha256':sha_bytes(b)} for n,b in blobs.items()]}
receipt['indexed_review_evidence']=indexed_evidence
blobs['COMPANION-MANIFEST.json']=(json.dumps(receipt,indent=2)+'\n').encode()
blobs['START-HERE.md']=('''# Playbook and Stage Kit1.0.1 — live handoffs and validation companion

This is an additive capture of current live state and evidence. The approved1.0.1 ZIPs and original2.1.0 source remain unchanged; their hashes and captured file identities are in COMPANION-MANIFEST.json.

Review the latest E0 execution append, current continuity/handoffs and independent review reports. Earlier pending, failed and superseded entries are intentionally retained; they are history, not reset templates. Source candidate3.0.0 is a separate unadopted proposal, never a replacement for active2.1.0. Qualified/source/runtime/hosting gates remain as recorded.

Unpack into a separate review directory. Do not extract this or an original template over a newer live kit. Reconcile stable IDs and append evidence/status transitions after comparing current hashes. The companion includes all268 kit live records, current engineering/UI Markdown delivery records, source/planning CSV registers, available independent review reports, and all workspace evidence at the captured instant. Immutable review input snapshots and installed dependencies remain in the workspace; review requests identify their hashes. Capturing files does not accept the truth of every historical status.
''').encode()
with zipfile.ZipFile(out,'x',zipfile.ZIP_DEFLATED) as z:
 for n,b in blobs.items():z.writestr(n,b)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(blobs)
 assert all(z.read(n)==b for n,b in blobs.items())
summary={k:v for k,v in receipt.items() if k not in {'files','live_comparison_to_approved_archive','indexed_review_evidence'}}
summary['indexed_review_evidence_entries']=len(indexed_evidence)
summary.update(zip=out.name,zip_sha256=sha(out),zip_bytes=out.stat().st_size,zip_members=len(blobs),live_comparison_counts={state:sum(r['disposition']==state for r in comparisons) for state in sorted({r['disposition'] for r in comparisons})})
out.with_suffix('.zip.sha256').write_text(sha(out)+'  '+out.name+'\n',encoding='ascii')
out.with_suffix('.json').write_bytes((json.dumps(summary,indent=2)+'\n').encode())
print(json.dumps(summary,indent=2))
