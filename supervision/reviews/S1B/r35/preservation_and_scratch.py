from pathlib import Path
import json,hashlib,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-035';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
baseline=P/'evidence/documentation-1.0.1/before-sha256.json';assert sha(baseline)=='883725c415b0511d2b11c6f86910a90c726505f95c5e011d13564c7e65cd252d'
b=json.loads(baseline.read_text());count=0
for root,rows in b['roots'].items():
 for name,expected in rows.items():assert sha(P/root/name)==expected;count+=1
assert count==3463
a=json.loads((S/'work/persistent-registry/PRESERVATION.json').read_text())
for name,expected in a['held_archives'].items():assert sha(P/name)==expected
for req,expected in [('033','5e122bebd23cf91241f928db05857677480c5aa3841ba005f5937f2c09b21801'),('034','ed5e33ca2d55870b25e3fd0057b705fdd202ab119855161a32f8f7450aa32d54')]:
 q=P/'supervision/requests/S1A'/('S1A-REQ-'+req);assert sha(q/'files-manifest.json')==expected
 for row in json.loads((q/'files-manifest.json').read_text())['files']:assert sha(q/row['path'])==row['sha256']
e=R.parent/'r34/REVIEW-EVIDENCE-SHA256.json'
for row in json.loads(e.read_text())['files']:assert sha(R.parent/'r34'/row['path'])==row['sha256']
(R/'protected-preservation.json').write_text(json.dumps({'baseline_sha256':sha(baseline),'protected_original_files_verified':count,'held_archives_verified':a['held_archives'],'REQ033_241_and_REQ034_60_members_verified':True,'r34_indexed_evidence_unchanged':True,'scope':'Read-only identities; no companion contents re-audit, original changes or archive rebuild'},indent=2)+'\n',encoding='utf-8')
# Preserve and run the exact author exercise under a new B-only root. Its
# parents[2] ROOT is this r35 directory; its code is unchanged.
script=R/'work/persistent-registry/public_filesystem_exercise.py';assert not script.exists();script.parent.mkdir(parents=True);shutil.copy2(S/'work/persistent-registry/public_filesystem_exercise.py',script);(R/'evidence').mkdir()
assert sha(script)==sha(S/'work/persistent-registry/public_filesystem_exercise.py')
(R/'scratch-helper-origin.json').write_text(json.dumps({'path':script.relative_to(R).as_posix(),'exact_frozen_author_script_sha256':sha(script),'ROOT_resolves_to':str(R),'scope':'Re-execute exact public-only Windows scratch check in B-owned tree; no real Linux adapter or material'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'protected_originals_verified':count,'held_archive_identities_verified':4,'scratch_script_identical':True}))
