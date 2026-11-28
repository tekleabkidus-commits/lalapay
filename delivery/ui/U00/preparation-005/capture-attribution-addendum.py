"""Preserve REQ005; pair its S2B semantic references with the subsequent attribution erratum."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];U0=ROOT/'delivery/ui/U00'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-005-ADDENDUM'
ERR=ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if sha(ERR)!='7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417':raise SystemExit('Unexpected erratum identity')
REQ.mkdir(parents=True,exist_ok=False);now=datetime.datetime.now(datetime.timezone.utc).isoformat()
addition=f'''\n\n## REQ005 attribution addendum — {now}

Pair all references to S2B-SEM-004 with its immutable [attribution erratum]({ERR.as_posix()}), SHA256 `7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417`. The reviewer was **Codex task S2B**, `01a082f0-efb7-7212-9b0f-e44153dc2e62`; the original report's phrase “human semantic review” was inaccurate attribution. No human review or qualified source-owner approval is implied. S2A's curated/manual source preparation also means agent-authored analysis, not a claim of human review. Manual assistive-technology/device checks remain unrun as previously stated.

This corrects attribution only. The original S2B report/manifest/FACT-REVIEW.csv, all192named fact decisions/qualifications and192open fact gaps,124inventory gaps,171unreconciled units and all stage/integration gates remain unchanged. No test or semantic review was rerun. SUP-R002 lead verification was pending when S2B supplied the erratum; S2A does not close that supervisor finding. The410-file REQ005 snapshot remains immutable. This addendum separately snapshots these ten record appends and the erratum for downstream review.
'''
records=[]
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  with p.open('a',encoding='utf-8') as f:f.write(addition)
  records.append(p)
entries=[]
for p in [*records,ERR,Path(__file__).resolve()]:
 rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);entries.append({'path':rel.as_posix(),'sha256':sha(dest),'bytes':dest.stat().st_size})
manifest={'requestId':'S2A-REQ-005-ADDENDUM','baseRequest':'S2A-REQ-005','baseManifestSha256':'cf4e5747c281539c4f8349213533d50f4f9daf4f4bf3a1684b8525774df0b10e','createdAt':now,'scope':'Attribution-only record appends; no code/test/semantic change','snapshotRoot':'snapshot','files':entries}
mp=REQ/'SNAPSHOT-MANIFEST.json';mp.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
note=addition+f'\nImmutable [addendum manifest](S2A-REQ-005-ADDENDUM/SNAPSHOT-MANIFEST.json): SHA256 `{sha(mp)}`, {len(entries)} files.\n'
with (REQ.parent/'S2A-REQ-005.md').open('a',encoding='utf-8') as f:f.write(note)
print(json.dumps({'files':len(entries),'manifestSha256':sha(mp)}))
