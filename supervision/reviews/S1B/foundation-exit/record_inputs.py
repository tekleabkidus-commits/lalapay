from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
a=P/'work/FOUNDATION-EXIT-ASSESSMENT.md';assert sha(a)=='bd4555d857abbb246c16bdfb6861a345b834c66f7d0670dc58542e197e291be6'
target=R/'ASSESSMENT-AS-REVIEWED.md';assert not target.exists();shutil.copy2(a,target)
links=[]
for name in re.findall(r'\]\(([^)]+)\)',a.read_text()):
 if '://' in name:continue
 p=(a.parent/name.split('#',1)[0]).resolve();assert p.is_relative_to(P.resolve()) and p.exists(),name
 links.append({'link':name,'resolved':p.relative_to(P).as_posix()})
base='implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/'
owners=['security/09-SECRETS-KEY-MANAGEMENT.md','security/12-SECURE-SDLC.md','infrastructure/01-LARAVEL-CLOUD-ARCHITECTURE.md','infrastructure/02-ENVIRONMENTS.md','infrastructure/11-DEPLOYMENT-ROLLBACK.md','database/01-POSTGRESQL-ARCHITECTURE.md','database/02-FULL-DATABASE-SCHEMA.md','database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md','qa/07-TENANT-ISOLATION-TESTS.md','qa/09-SECURITY-TESTS.md','implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md']
files=[base+n for n in owners]+['implementation-playbook-1.0.1/engineering/E00/README.md','implementation-playbook-1.0.1/engineering/E01/README.md','implementation-playbook-1.0.1/engineering/E01/E1.01/README.md','implementation-playbook-1.0.1/engineering/E02/README.md']+['implementation-playbook-1.0.1/engineering/E00/E0.0'+str(i)+'/README.md' for i in range(1,7)]
files+=['supervision/SUP-008-DB-FIXTURE-SECRET-SCOPE.md','supervision/SUP-009-FIXTURE-TLS-PROPOSAL-SCOPE.md','supervision/SUP-010-FIXTURE-STORE-ENCRYPTION-PROPOSAL.md','supervision/dispatches/E0-foundation-exit-priority-review.md','supervision/dispatches/E0-application-errors-correlation-redaction.md','application/tooling/ci/run_foundation.py','application/tooling/ci/README.md','application/config/database.php','application/app/Providers/SecretsServiceProvider.php','evidence/e0/E0.06/20260909T030632-e3322050/run.json','evidence/e0/E0.06/20260909T030632-e3322050/unit_feature.log','work/FOUNDATION-EXIT-ASSESSMENT.md']
run=json.loads((P/'evidence/e0/E0.06/20260909T030632-e3322050/run.json').read_text());assert run['status']=='FAIL' and len(run['results'])==10
counts={s:sum(x['status']==s for x in run['results']) for s in ['COMMAND_PASSED','FAIL','BLOCKED']};assert counts=={'COMMAND_PASSED':4,'FAIL':1,'BLOCKED':5}
log=P/'evidence/e0/E0.06/20260909T030632-e3322050/unit_feature.log';assert sha(log)==next(x['log_sha256'] for x in run['results'] if x['name']=='unit_feature') and 'OK (311 tests, 2744 assertions)' in log.read_text()
out=R/'input-record.json';assert not out.exists();out.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'assessment_sha256':sha(a),'assessment_relative_links_resolve':links,'selected_read_inputs':[{'path':n,'bytes':(P/n).stat().st_size,'sha256':sha(P/n)} for n in files],'historical_run_disposition':counts,'actual_migration_directory_members':[p.name for p in (P/'application/database/migrations').iterdir()],'read_only_git_observation':'git status --short --branch --untracked-files=no: No commits yet on main; git remote -v: no output. No git mutation.','navigation_note':'Initial multi-source output was truncated and necessary sections were reread. One rg supervision/SUP* Windows glob read failed; the exact SUP files were already read successfully. No application/test/evidence rerun.','scope':'Bounded assessment/source challenge; no adoption, actual qualification or implementation authority.'},indent=2)+'\n',encoding='utf-8')
seal=R/'REVIEW-SHA256.json';assert not seal.exists();seal.write_text(json.dumps({'disposition':'SUPPORTED_DIRECTION_WITH_ACTIONABLE_DECISION_AND_SCHEMA_CLARIFICATIONS','files':[{'path':p.name,'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.iterdir()) if p.is_file()]},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'review.md'),'record_sha256':sha(out),'seal_sha256':sha(seal),'inputs':len(files),'assessment_links':len(links),'historical_lanes':counts}))
