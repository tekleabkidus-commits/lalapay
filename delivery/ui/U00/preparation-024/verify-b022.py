from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;B=ROOT/'supervision/reviews/S2B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=B/'review-022/S2B-SEM-022.md';manifest=B/'review-022/REPORT-MANIFEST.json';facts=B/'review-022/FACT-REVIEW.csv'
assert sha(report)=='a6e3cf211eeed124271fb92a485342bacb0456f4cda57e24b6019b1b4ea42133'
assert sha(manifest)=='59e80fb9beed98a038b01b8a65545cfbd7959ee9a32964e1fa308ddce344f05e'
assert sha(facts)=='9a7b818bb75d500dc21032c80156ac946b0fc3c4abf59bfbfc364f40c7833812'
files=json.loads(manifest.read_text())['files'];assert len(files)==351 and all(sha(B/r['path'])==r['sha256'] for r in files)
(OUT/'B022-DISPOSITION.json').write_text(json.dumps({'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'factReviewSha256':sha(facts),'verifiedFiles':351,'disposition':'PASS_SCOPED_103_NAMED_INTERPRETATIONS_NO_FINDINGS','confidence':'high','evidence':'103literalASTfacts/172exactsource-context refs,12newdisjointunits,542facts93/208units115unnamed; all103implementationOPEN, no wholeunitacceptance. Ten selected supplementaladdenda outside967inside208 withU14/U13/U8allocations; original967/exact195/prior004016019 preserved. Both28input validation archives/exits1then0/sixoutputs andunchangedfacts verify. Original52partialcapturefiles copied atrecordedhashes as supplementalhistory. All10prefix5pairs/recoveryhashes/scopeduserfeedback verify.','qualification':'Manual statement correctionMFA/dual distinctfrom finality basis; cap nofalsecash; fullwriteoff/noautofloatrelease/twopeople notthree; RECORDED dispute no newdual while recoveryrecordingdual; fullcountertransfer debt/AVAILABLE/recoveryimpact/stops/riskpolicy guards. First Bverifierpass, broadreadtruncations followed boundedreads.128softwareidentities exact021; no softwaretests. Original021pending historical; B023separatelyclosedboth. Agentreview only, U0NOT_GRANTED.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'verifiedB022Files':351}))
