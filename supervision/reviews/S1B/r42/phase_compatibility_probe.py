from pathlib import Path
import sys,json,hashlib,ast
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import watchdog_controller as w
from test_watchdog_controller import Seams,run,data
tree=ast.parse((R/'candidate-fixture/protocol.py').read_text())
phases=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='PHASES' for t in n.targets))
active=tuple(p for p in phases if p!='DESTROYED')+('CLEANUP_PENDING',)
owner=(R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text()
assert 'TLS_START → TLS_VERIFIED → PROVISION' in owner
results=[];mismatches=[];recoveries=[]
for plane in ('local','ci'):
 for phase in active:
  for health in ('OK_REPORTED','FAILED','MISSING'):
   for delta in (-1,0,1):
    s=Seams(run(plane));s.obs['phase']=phase;s.obs['health']['host']=health;s.obs['clock']['monotonic_ns']=s.run['deadline_monotonic_ns']+delta
    c=s.controller();out=data(c.step());failure=health!='OK_REPORTED' or delta>=0
    expected='FAILURE' if failure else 'MONITORING';expected_action='revoke-all-access' if failure else None
    actual=json.loads(s.requests[0])['action'] if s.requests else None
    matches=out['mode']==expected and actual==expected_action and not out['progress_blocked']
    row={'plane':plane,'phase':phase,'host_health':health,'deadline_delta_ns':delta,'expected_mode':expected,'expected_first_action':expected_action,'actual_mode':out['mode'],'actual_first_action':actual,'progress_blocked':out['progress_blocked'],'failures':out['failures'],'matches_phase_and_failure_oracle':matches}
    results.append(row)
    if not matches:mismatches.append(row)
    assert matches==(phase!='TLS_VERIFIED'),row
 for health in ('OK_REPORTED','FAILED'):
  s=Seams(run(plane));s.obs['phase']='TLS_START';c=s.controller();assert data(c.step())['mode']=='MONITORING'
  s.obs['phase']='TLS_VERIFIED';s.obs['health']['host']=health;out=c.step();frozen=out.metadata
  assert data(out)['progress_blocked'] and data(out)['failures']==['OBSERVATION_UNAVAILABLE_OR_INVALID'] and not s.requests
  s.obs['phase']='TEST';s.obs['health']['host']='FAILED';again=c.step()
  assert again.metadata==frozen and not s.requests
  recoveries.append({'plane':plane,'health_at_TLS_VERIFIED':health,'legitimate_phase_transition_permanently_blocks':True,'later_critical_failure_cannot_prepare_revocation':True,'snapshot_sha256':out.metadata_sha256})
assert len(results)==198 and len(mismatches)==18 and len(recoveries)==4
result={'status':'CONFIRMED_FINDING_WDG042_F01','source_active_phases':active,'phase_health_deadline_cases':198,'matching_cases':180,'mismatches':mismatches,'permanent_block_reproductions':recoveries,'watchdog_sha256':hashlib.sha256((R/'candidate-fixture/watchdog_controller.py').read_bytes()).hexdigest(),'source_protocol_sha256':hashlib.sha256((R/'candidate-fixture/protocol.py').read_bytes()).hexdigest(),'scope':'No-effect frozen candidate reproduction. Candidate source was not edited. A successful probe means the documented defect was reproduced, not a controller PASS.'}
(R/'phase-compatibility-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'status':result['status'],'cases':198,'matching':180,'mismatches':18,'permanent_block_cases':4,'example':mismatches[0]},indent=2))
