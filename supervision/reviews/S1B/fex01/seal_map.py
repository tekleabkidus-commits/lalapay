from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re
R=Path(__file__).resolve().parent;P=R.parents[3];sha=lambda raw:hashlib.sha256(raw).hexdigest()
files=['application/bootstrap/app.php','application/app/Support/InternalAccess.php','application/app/Support/SurfaceDisabled.php','application/app/Support/ModuleServiceProvider.php','application/app/Providers/AppServiceProvider.php','application/app/Providers/SecretsServiceProvider.php','application/tests/Feature/FoundationBootTest.php','application/tests/Feature/ModuleScaffoldTest.php','application/tooling/ci/run_foundation.py']
files += ['application/routes/'+n+'.php' for n in ('agent','backoffice','saas','iframe','provider','internal')]
files += ['application/config/'+n+'.php' for n in ('auth','database','cache','filesystems','queue','session','logging')]
files += ['application/app/Modules/SystemHealth/'+n for n in ('Http/Routes/internal.php','Http/Policies/HealthPolicy.php','Http/Requests/HealthRequest.php','Http/Controllers/HealthController.php','Application/Handlers/HealthQueryHandler.php','Application/DTOs/HealthSummary.php')]
observations=[]
for name in files:
 raw=(P/name).read_bytes();target=R/'observed'/name;target.parent.mkdir(parents=True,exist_ok=True);assert not target.exists();target.write_bytes(raw)
 observations.append({'path':name,'bytes':len(raw),'sha256':sha(raw),'copy':target.relative_to(R).as_posix()})
sources=['supervision/FOUNDATION-DECISION-QUEUE.md']
base='implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/'
sources += [base+n for n in ('security/04-MULTI-TENANT-ISOLATION.md','security/12-SECURE-SDLC.md','qa/07-TENANT-ISOLATION-TESTS.md','qa/09-SECURITY-TESTS.md','backend/07-TENANT-CONTEXT.md','api/03-INTERNAL-API.md','infrastructure/03-NETWORK-AND-EDGE.md','infrastructure/11-DEPLOYMENT-ROLLBACK.md','database/02-FULL-DATABASE-SCHEMA.md')]
sources += ['implementation-playbook-1.0.1/engineering/'+n+'/README.md' for n in ('E00','E01','E01/E1.01','E02','E03','E05','E16','E18')]
routes=[]
for p in (P/'application/app').rglob('*.php'):
 text=p.read_text(encoding='utf-8')
 for line in text.splitlines():
  if re.search(r'Route::(?:get|post|put|delete|patch|match|any)\(',line):routes.append({'path':p.relative_to(P).as_posix(),'declaration':line})
assert len(routes)==1 and "Route::get('/health'" in routes[0]['declaration']
out=R/'input-record.json';assert not out.exists();out.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'scope':'Source and static surface map, no runtime route enumeration/test execution; candidate application not independently accepted','application_observations':observations,'source_identities':[{'path':n,'sha256':sha((P/n).read_bytes())} for n in sources],'module_endpoint_declarations':routes,'migration_directory':[p.name for p in (P/'application/database/migrations').iterdir()],'navigation_note':'Initial rg included nonexistent application/app/Http; actual module HTTP paths were then read. No implementation/test failure inferred.','packet045_discovered':'61846f42b9b4bc55dd112e41edd3dffc6db35f780829c6f7ddc583283330b278; application review takes priority after saving this completed map.','authority':'NONE; D1/D2/D3 await lead/source-owner disposition, existing security lane stays BLOCKED.'},indent=2)+'\n',encoding='utf-8')
seal=R/'MAP-SHA256.json';assert not seal.exists();seal.write_text(json.dumps({'files':[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(R.rglob('*')) if p.is_file()]},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'report_sha256':sha((R/'foundation-surface-map.md').read_bytes()),'input_sha256':sha(out.read_bytes()),'seal_sha256':sha(seal.read_bytes()),'application_files':len(files),'source_files':len(sources)}))
