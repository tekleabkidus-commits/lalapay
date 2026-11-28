"""Reproduce the unchanged042 defect; exit0 means reproduction, never candidate PASS."""
from pathlib import Path
import ast,hashlib,json,sys
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'supervision/requests/S1A/S1A-REQ-042'
sys.path.insert(0,str(BASE/'candidate-fixture'))
import watchdog_controller as w
from test_watchdog_controller import Seams,run,data
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(BASE/'files-manifest.json')=='cd4e10732ddd87e820466af12240ee2b16d9302e28a50987f85480aec4060408'
tree=ast.parse((BASE/'candidate-fixture/protocol.py').read_bytes())
phases=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='PHASES' for t in n.targets))
active=tuple(p for p in phases if p!='DESTROYED')+('CLEANUP_PENDING',)
owner=(BASE/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text(encoding='utf-8')
assert 'TLS_START → TLS_VERIFIED → PROVISION' in owner
cases=[];transitions=[]
for plane in ('local','ci'):
    for phase in active:
        for health in ('OK_REPORTED','FAILED','MISSING'):
            for delta in (-1,0,1):
                s=Seams(run(plane));s.obs['phase']=phase;s.obs['health']['host']=health
                s.obs['clock']['monotonic_ns']=s.run['deadline_monotonic_ns']+delta
                c=s.controller();out=data(c.step());failure=health!='OK_REPORTED' or delta>=0
                expected_mode='FAILURE' if failure else 'MONITORING';expected_action='revoke-all-access' if failure else None
                actual=json.loads(s.requests[0])['action'] if s.requests else None
                matches=out['mode']==expected_mode and actual==expected_action and not out['progress_blocked']
                assert matches==(phase!='TLS_VERIFIED')
                cases.append({'plane':plane,'phase':phase,'host_health':health,'deadline_delta_ns':delta,
                    'expected_mode':expected_mode,'expected_action':expected_action,'actual_mode':out['mode'],
                    'actual_action':actual,'progress_blocked':out['progress_blocked'],'matches':matches})
    for health in ('OK_REPORTED','FAILED'):
        s=Seams(run(plane));s.obs['phase']='TLS_START';c=s.controller();assert data(c.step())['mode']=='MONITORING'
        s.obs['phase']='TLS_VERIFIED';s.obs['health']['host']=health;first=c.step()
        assert data(first)['progress_blocked'] and not s.requests
        s.obs['phase']='TEST';s.obs['health']['host']='FAILED';last=c.step()
        assert last.metadata==first.metadata and not s.requests
        transitions.append({'plane':plane,'health_at_TLS_VERIFIED':health,'permanent_block':True,'snapshot_sha256':last.metadata_sha256})
assert len(cases)==198 and sum(not row['matches'] for row in cases)==18 and len(transitions)==4
inputs=['candidate-fixture/watchdog_controller.py','candidate-fixture/test_watchdog_controller.py',
    'candidate-fixture/protocol.py','candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md']
result={'status':'DEFECT_REPRODUCED_NOT_CANDIDATE_PASS','cases':cases,'permanent_block_cases':transitions,
    'input_files':[{'path':(BASE/name).relative_to(ROOT).as_posix(),'sha256':sha(BASE/name)} for name in inputs],
    'scope':'Unchanged042 public synthetic no-effect inputs; no resource/host execution or code mutation.'}
out=ROOT/'work/watchdog043/unchanged042-reproduction.json';assert not out.exists()
out.write_bytes((json.dumps(result,indent=2)+'\n').encode())
print(json.dumps({'status':result['status'],'cases':198,'matching':180,'mismatches':18,'permanent_block_cases':4}))
