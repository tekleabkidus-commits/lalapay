from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[2];entry=ROOT/'work/source-3.0.0/r3_checkpoint.md'
for p in [ROOT/'delivery/engineering/E00/EXECUTION.md']+list((ROOT/'delivery/engineering/E00').glob('E0.*/EXECUTION.md')):
 with p.open('a',encoding='utf-8') as f:f.write('\n\n'+entry.read_text(encoding='utf-8')+'\n')
target=ROOT/'supervision/requests/S1A/S1A-REQ-015';target.mkdir(exist_ok=False);names=[]
for base in ['candidate-documentation-3.0.0-r3','documentation','work/source-3.0.0','evidence/source-candidate-3.0.0/r3','delivery/engineering/E00']:
 for p in (ROOT/base).rglob('*'):
  if p.is_file() and p.suffix!='.pyc' and '__pycache__' not in p.parts:names.append(p.relative_to(ROOT).as_posix())
kit=ROOT/'claude-codex-stage-kit-1.0.1';names += [(kit/'CONTINUITY-REGISTER.md').relative_to(ROOT).as_posix(),(kit/'engineering/E00/SESSION-HANDOFF.md').relative_to(ROOT).as_posix()]
names += [p.relative_to(ROOT).as_posix() for p in (kit/'engineering/E00').glob('E0.*/SESSION-HANDOFF.md')]
names += ['supervision/SUP-008-DB-FIXTURE-SECRET-SCOPE.md','supervision/SUP-009-FIXTURE-TLS-PROPOSAL-SCOPE.md','supervision/SUP-010-FIXTURE-STORE-ENCRYPTION-PROPOSAL.md','supervision/reviews/S1B/r14/S1B-REV-014.md','supervision/reviews/S1B/r13/S1B-REV-013.md','outputs/LalaPay-3.0.0-Candidate-r3-Documentation.zip','outputs/LalaPay-3.0.0-Candidate-r3-Documentation.zip.sha256','outputs/LalaPay-3.0.0-Candidate-r3-Verification-Summary.json','supervision/requests/S1A/S1A-REQ-014/files-manifest.json']
rows=[]
for n in sorted(set(names)):
 p=target/n;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/n,p);rows.append({'path':n,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
p=target/'files-manifest.json';p.write_bytes((json.dumps({'request':'S1A-REQ-015','at_utc':datetime.now(timezone.utc).isoformat(),'status':'CANDIDATE_NOT_ADOPTED','predecessor_candidate_request':'S1A-REQ-014','files':rows},indent=2)+'\n').encode());print(len(rows),hashlib.sha256(p.read_bytes()).hexdigest())
