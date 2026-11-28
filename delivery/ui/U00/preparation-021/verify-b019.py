from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;B=ROOT/'supervision/reviews/S2B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=B/'review-019/S2B-SEM-019.md';manifest=B/'review-019/REPORT-MANIFEST.json';facts=B/'review-019/FACT-REVIEW.csv'
assert sha(report)=='2c5c552ff0355ee920ceba5fbb97247e1a540843b7cc4bb807334f692e0b546a'
assert sha(manifest)=='ab71c80cb522ac7fa77630e8d062db2a7fa5ea997e2af9b39382aa79bc97aa45'
assert sha(facts)=='a5d9aa6ac3c0688ad86100ab626e0c2d9218abf738fd7b116c8573cbd7c9d569'
files=json.loads(manifest.read_text())['files'];assert len(files)==220 and all(sha(B/r['path'])==r['sha256'] for r in files)
(OUT/'B019-DISPOSITION.json').write_text(json.dumps({'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'factReviewSha256':sha(facts),'verifiedFiles':220,'disposition':'PASS_SCOPED_150_NAMED_INTERPRETATIONS_NO_FINDINGS','confidence':'high','evidence':'207request/121software carry identities,150literal authored rows/134full source-context units,24disjoint new units;439facts81/208units127unnamed, no whole-unit acceptance. Prior004/016/967union/exact195reading-only IDs/124separate gaps preserved. All ten record prefixes/fivepaired appends verified. Original060823 ten mapped inputs and final062041 exactscript/validation/fullinputs/rawstreams verify.','qualification':'All150new implementation statusesOPEN. Intermediate061547 logs/reported hashes are history only; exact script/VALIDATION bytes absent, no repair requested. Initial reviewer cp1252 display error disclosed then full UTF8read. No new software test or producer script execution. Agent semantic review, not human/qualified-owner/stage acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'verifiedB019Files':220}))
