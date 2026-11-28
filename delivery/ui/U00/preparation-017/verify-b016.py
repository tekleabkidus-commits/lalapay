from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;B=ROOT/'supervision/reviews/S2B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=B/'review-016/S2B-SEM-016.md';manifest=B/'review-016/REPORT-MANIFEST.json';facts=B/'review-016/FACT-REVIEW.csv'
assert sha(report)=='15ae7133cbf40dd188172b7c41f9ac0d5a00c3a858f19fb862f2270276794a17'
assert sha(manifest)=='7df70231f2ed56f206d9ad7bb7efd82a01f44dd976ebea1ce845ab7618f4769f'
assert sha(facts)=='bec74dec68f8da55bcc209d951bf53111e15cbf988921e0d9e8e883f67a7cde6'
files=json.loads(manifest.read_text())['files'];assert len(files)==174 and all(sha(B/r['path'])==r['sha256'] for r in files)
(OUT/'B016-DISPOSITION.json').write_text(json.dumps({'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'factReviewSha256':sha(facts),'verifiedFiles':len(files),'disposition':'PASS_SCOPED_97_NAMED_INTERPRETATIONS_NO_FINDINGS','confidence':'high','evidence':'163 request files,116 unchanged015 software identities,97 authored facts/31 source-context refs/20 new units,all208 joins,original192/37/171byte preservation,967union/exact195reading-onlyIDs,ten prefix-preserving records,producer053009Zexit0 streams','qualification':'289 facts across57/208 units,151 without named facts; all97 new implementation statuses OPEN. No whole-unit/stage acceptance, software retest or producer-script execution. Agent semantic review, not human or qualified-owner review. Submitted-never-expire, transfer privacy and persisted statement window qualifications remain.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'B016VerifiedFiles':len(files)}))
