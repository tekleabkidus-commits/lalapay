from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[2];entry=ROOT/'work/source-3.0.0/candidate_checkpoint.md'
for p in [ROOT/'delivery/engineering/E00/EXECUTION.md']+list((ROOT/'delivery/engineering/E00').glob('E0.*/EXECUTION.md')):
 with p.open('a',encoding='utf-8') as f:f.write('\n\n'+entry.read_text(encoding='utf-8')+'\n')
target=ROOT/'supervision/requests/S1A/S1A-REQ-011';target.mkdir(exist_ok=False)
names=[]
for base in ['candidate-documentation-3.0.0','documentation','work/source-3.0.0','evidence/source-candidate-3.0.0','delivery/engineering/E00']:
 for p in (ROOT/base).rglob('*'):
  if p.is_file() and p.suffix!='.pyc' and '__pycache__' not in p.parts:names.append(p.relative_to(ROOT).as_posix())
names += ['supervision/SUP-008-DB-FIXTURE-SECRET-SCOPE.md','supervision/SUP-009-FIXTURE-TLS-PROPOSAL-SCOPE.md','supervision/source-amendments/DB-CREDENTIAL-REGISTRY-PROPOSAL.md','supervision/source-amendments/DB-FIXTURE-TLS-KEYS-PROPOSAL.md','supervision/reviews/S1B/amendment-retest-001/S1B-AMEND-RETEST-001.md','supervision/reviews/S1B/tls-scope-intake/S1B-TLS-INTAKE-001.md','supervision/reviews/S1B/r10/S1B-REV-010.md','outputs/LalaPay-3.0.0-Candidate-Documentation.zip','outputs/LalaPay-3.0.0-Candidate-Documentation.zip.sha256','outputs/LalaPay-3.0.0-Candidate-Verification-Summary.json']
rows=[]
for n in sorted(set(names)):
 p=target/n;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/n,p);rows.append({'path':n,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
p=target/'files-manifest.json';p.write_bytes((json.dumps({'request':'S1A-REQ-011','at_utc':datetime.now(timezone.utc).isoformat(),'status':'CANDIDATE_NOT_ADOPTED','files':rows},indent=2)+'\n').encode());print(len(rows),hashlib.sha256(p.read_bytes()).hexdigest())
