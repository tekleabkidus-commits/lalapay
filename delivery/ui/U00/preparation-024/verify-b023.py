from pathlib import Path
import datetime,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;B=ROOT/'supervision/reviews/S2B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=B/'retest-023/S2B-UI-023.md';manifest=B/'retest-023/REPORT-MANIFEST.json'
assert sha(report)=='ec36a9b279d7595911d7895720fd33a01652393daad89691ff1e3b5f063e51ce'
assert sha(manifest)=='d70bb2c78e5bada7e4d07fc512a044ed8174912bf8b81f3dc4da4de191d79317'
files=json.loads(manifest.read_text())['files'];assert len(files)==1093 and all(sha(B/r['path'])==r['sha256'] for r in files)
value={'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'verifiedFiles':1093,'disposition':'PASS_SCOPED_F01_F02_CLOSED_NO_NEW_FINDINGS','confidence':'high','evidence':'Original byte-identical B021actual-hook24probes allpass; fresh independent install66units126browser/allchecks from023package-only catalog,129software/artifact identities match. All16artifacts exact021/022. Producer typed-this failure,24fail12pass baseline,36fixed/full66+126/package114input preflight verified; all10prefix5pairs and B0211001entries. Sourcebasis4units3aspects unchanged.','qualification':'First final verifier pass; one exploratory wrong-package-filename read error disclosed. No actual tenant-pack/AT/auth/provider/financial or U0acceptance. B022source103fact review separate and pending.'}
(OUT/'B023-DISPOSITION.json').write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
now=datetime.datetime.now(datetime.timezone.utc).isoformat();note=f'''\n\n## B023 closure and024 draft continuity, {now}

Verified B023 report{sha(report)} / manifest{sha(manifest)},1093files: PASS_SCOPED highconfidence; B021F01/F02CLOSED, no new finding. Original24Bhook probes pass and independent66units126browser/allchecks pass with catalog exclusively from023packet;129software identities and16artifacts match. Historical test/helper/packaging failures remain qualified. Source022103facts pending separately, allimplementation statusesOPEN; no stage advancement.

024source-ready on-behalf work is an isolated draft only: PLAN plus copy/fixture/component files under preparation-024/draft. No integration, typecheck, unit/browser verification or new acceptance yet. Draft distinguishes exact/custom dual confirmation from singlePNF and matches supplied evidence outcome/received amount; no client money math, auth/evidence operation or financial mutation. Live frontend and built artifacts remain frozen023. Next: wire isolated actual-App harness, complete source joins, validate source qualifiers and regressions, then publish bounded024. User REQ020 preview feedback remains exactly “all good”; current visual direction and lead4870viewer unchanged. U0 and every child NOT_GRANTED.
'''
paths=[]
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for p in [OUT.parent/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  assert '## B023 closure and024 draft continuity' not in p.read_text(encoding='utf-8')
  before=p.read_bytes()
  with p.open('a',encoding='utf-8') as f:f.write(note)
  assert p.read_bytes().startswith(before);paths.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)})
(OUT/'DRAFT-CONTINUITY.json').write_text(json.dumps({'createdAt':now,'records':paths,'scope':'Reviewed023closures and untested024draft only; no immutable024request yet'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'verifiedB023Files':1093,'appendedRecords':len(paths)}))
