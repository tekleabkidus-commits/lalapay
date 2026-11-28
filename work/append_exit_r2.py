"""Append the current r2 exit handoff once to each existing live record."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'work'
def safe(p):return Path('\\\\?\\'+str(p.resolve())) if os.name=='nt' else p
def read(p):return safe(p).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(path,data):
    path=safe(path);assert not path.exists(),str(path);path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
assessment=read(BASE/'FOUNDATION-EXIT-ASSESSMENT-r2.md');assert len(assessment)>10000
marker=b'## E0-EXIT-R2-A63 '
append=(b'\n'+marker+b'\n'
b'Current E0 exit handoff r2, recorded 2026-09-11. This substantive append updates the status from the accepted application, database-proof/mutation and scan repairs while preserving every earlier live record, finding, failure and evidence. The original FOUNDATION-EXIT-ASSESSMENT.md remains historical.\n\n'
b'Lead verification is complete for B050: SCN049-F01 and SCN049-F02 are CLOSED_SCOPED_050. The B050 report, 182-entry seal and lead acceptance are reconciled once here. Accepted048 and DBP047-F01 CLOSED_SCOPED_048, and APP045-F01/F02 CLOSED_SCOPED_046, remain unchanged and are not duplicated. The pending-at-capture wording in A62/050 is preserved in the preceding record.\n\n'
b'Current r2 assessment: work/FOUNDATION-EXIT-ASSESSMENT-r2.md. It maps E0.01-E0.06 to exact accepted evidence and remaining work. Local evidence now includes the fixed dependency/secret scans, safe scanner policy, four actual migrations/lint, strict local test/architecture/static checks, safe logging/error/correlation work and bounded tenant mutation/proof work. The integrated Foundation run remains BLOCKED/nonzero: available commands passed, while PostgreSQL, security integration, repository/diff/current release-artifact and deployment/health scopes remain unavailable or unresolved.\n\n'
b'Concrete next action is to obtain the actual repository/runner/owner/provenance and PostgreSQL/TLS/store/role inputs, record the E0 versus E1/E2 scope decision, then authorize one fresh application-to-PostgreSQL vertical slice. Until those facts exist, continue only focused local checks and source-consistent preparation with direct E0 payoff; do not dispatch E1, create generic fixture infrastructure, rerun broad suites, recapture immutable packages or claim stage/project acceptance.\n\n'
b'Source 2.1.0 and corrected Playbook/Stage Kit 1.0.1 remain unchanged. Candidate 3.0.0-r3 remains not adopted. No credential, database, hosted, deployment, source-adoption, remote-signing or UI-owned action occurred. B should review only the changed assessment and this normal append against the cited immutable evidence.\n')
assert append.count(marker)==1
prior=ROOT/'work/scan-ignore-repair/CONTINUITY.json';state=json.loads(read(prior));assert len(state['live'])==15
records=[]
for row in state['live']:
    path=ROOT/row['path'];content=read(path)
    assert len(content)==row['after_bytes'] and sha(content)==row['after_sha256']
    assert marker not in content and content.count(b'## E0-CHG-A62 ')==1
    records.append({'path':row['path'],'before_bytes':len(content),'before_sha256':sha(content),
                    'after_bytes':len(content+append),'after_sha256':sha(content+append)})
put(BASE/'EXIT-R2-PREAPPEND.json',(json.dumps({'state':'PREAPPEND','append_sha256':sha(append),'records':records},indent=2)+'\n').encode())
for row in records:
    path=ROOT/row['path'];assert sha(read(path))==row['before_sha256']
    with safe(path).open('ab') as handle:handle.write(append)
    assert len(read(path))==row['after_bytes'] and sha(read(path))==row['after_sha256']
put(BASE/'EXIT-R2-CONTINUITY.json',(json.dumps({'status':'ALL15_PRESERVED_SINGLE_A63','append_sha256':sha(append),'records':records},indent=2)+'\n').encode())
put(BASE/'EXIT-R2-HANDOFF-APPEND.md',append)
print(json.dumps({'status':'PASS','records':len(records),'append_bytes':len(append),'append_sha256':sha(append),'assessment_sha256':sha(assessment)}))
