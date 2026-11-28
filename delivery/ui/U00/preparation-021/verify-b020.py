from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;B=ROOT/'supervision/reviews/S2B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=B/'review-020/S2B-UI-020.md';manifest=B/'review-020/REPORT-MANIFEST.json'
assert sha(report)=='f0560ed9e6cce1b882f49eb9bc24bee3c17f235ad74732d12a48680e8b551a84'
assert sha(manifest)=='e005a61464bed109793e31748d43c3625d45ab3814d1ebbefaf220a19b8f9be2'
files=json.loads(manifest.read_text())['files'];assert len(files)==849 and all(sha(B/r['path'])==r['sha256'] for r in files)
(OUT/'B020-DISPOSITION.json').write_text(json.dumps({'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'verifiedFiles':849,'disposition':'PASS_SCOPED_LOCAL_FROZEN_REVIEW_NO_FINDINGS','confidence':'high','evidence':'570 request and126 software/artifact identities; independent122browser30unit/all checks. Eight new probes firstpass:90material/draft consent resets,40checker guards,8permission combinations across3verdicts,scope/case/permission purge; empty console/page-error/nonGET arrays. Native paid/checker copy/default/edit/local-completion and stale-version guards.76source/context units12aspects; exact prototype16/final122 and all10record prefixes; B018791identities verify.','qualification':'Per-case checker decision drafts may persist across reopen; fresh affirmation required. Complete supplied checker payloads and intact-hold examples only. Full cause/revoked-hold and incomplete-evidence reject eligibility remain open. First reviewer literal OPEN assertion corrected to actual all open implementation gaps wording; original script/raw retained. Native attach/binding helper errors separately disclosed. Agent review, not authenticated/runtime/stage acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'verifiedB020Files':849}))
