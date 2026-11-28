"""Verify sealed B031/B032 files; no replay of software checks or frozen rewrites."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent; B=ROOT/'supervision/reviews/S2B'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
specs=[('031',1340,'f7ad863804ae3e7fa423ba3ce8d827a177b5cf70dff6a64aeaf308f3959e4750','d671eec4e2770d96bf25959dc69890be6991ac2b79a29f89e7d133df83c61e65'),('032',1499,'3ce79922e289160cb2236725b9e31b790f7731a25b1e9ec8cbca8cf2816df6f2','566eb74ffeb546fc362193424a1d4d59d4024b6c46fa04370bc3cb5ba4d5d7c7')]
for n,count,rh,mh in specs:
 report=B/f'review-{n}/S2B-UI-{n}.md'; manifest=B/f'review-{n}/REPORT-MANIFEST.json'
 assert sha(report)==rh and sha(manifest)==mh
 rows=json.loads(manifest.read_text(encoding='utf-8'))['files']
 assert len(rows)==count and all(sha(B/r['path'])==r['sha256'] for r in rows)
 d={'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':rh,'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':mh,'verifiedFiles':count,'disposition':'PASS_SCOPED_NO_NEW_PRODUCT_FINDINGS','AReview':'Full sealed reports read; all manifest members verified. No software reruns.','leadDisposition':'Lead message independently verified same report and all entries; accepted only local statement display (031) or controlled mask/synthetic destination (032). No stage advancement.','history':'031 original full browser exit1:180 pass, one unchanged withdrawal screenshot timeout after layout/axe/focus; cause unproven; narrow unchanged retry1PASS. Six extras5PASS1 reviewer exact reason selector failure, affected-only corrected1PASS. 032 fresh66units216browser; seven extras5PASS2 ambiguous-heading selector errors, affected-only corrected2PASS. Original failures/raw retained. A032 guard baseline32PASS3 true failures; first malformed loop stopped at assignee before fresh/reachable/unknown-scope checks. Later35PASS covers full loop.','qualifications':'032 B031-pending-at-capture and033 initial031/032-pending records remain truthful history. Print masking is visual, retaining authorized value in DOM/state; not forensic zeroization. Real report/Auth/Files/canonical/digest/page coherence/support case, audited reveal/assignment/clipboard/staff/telemetry/AT/device/locale/runtime gates OPEN. 828facts147/20861 structural identities remain OPEN; original967/exact195/124 unchanged;124 legacy queue inherited, not resupplied/newly verified here. SEM004 paired with agent-attribution erratum. User all good is visual direction only.','stageAcceptance':'NOT_GRANTED'}
 (OUT/f'B{n}-DISPOSITION.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'review':n,'verifiedFiles':count,'disposition':d['disposition']}))
