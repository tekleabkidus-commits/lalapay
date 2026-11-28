"""Execute only the changed fixed secret lane; verify nested status and synthetic aggregate propagation."""
from pathlib import Path
from datetime import datetime,timezone
import json,sys,uuid
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'application/tooling/ci'))
from run_foundation import plan,execute_lane,aggregate,REQUIRED,application_snapshot,save_json
out=ROOT/'evidence/e0/scan-ignore-repair'/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:6]);out.mkdir(parents=True)
before=application_snapshot(ROOT/'application');save_json(out/'application-before.json',before)
lane=next(lane for lane in plan(ROOT,out) if lane.name=='secret_scan')
result=execute_lane(lane,out)
after=application_snapshot(ROOT/'application');save_json(out/'application-after.json',after)
assert before==after and result['status']=='BLOCKED' and result['exit_code']==2
assert {r['name'] for r in result['scan_results'] if r['status']=='BLOCKED'}=={'repository-history','diff','current-frontend-build','backend-built-artifact'}
assert not any(r['status']=='FAIL' for r in result['scan_results'])
control=next(r for r in result['scan_results'] if r['name']=='seeded-secret-enforcement')
denied=control['unauthorized_ignore_negative'];assert denied['status']=='FAIL' and denied['ignore_policy_failed'] and not denied['scanner_started']
rows=[{'name':name,'status':'COMMAND_PASSED'} for name in REQUIRED if name!='secret_scan']
blocked=aggregate([*rows,result],[])
# The denied result includes its fixture name; assign the mandatory lane name last.
failure=aggregate([*rows,{**denied,'name':'secret_scan'}],[])
assert blocked=='BLOCKED' and failure=='FAIL'
report={'status':'PASS','scope':'Actual changed secret lane only; other Foundation lanes were not rerun. Aggregate peers below are explicitly synthetic.',
        'actual_secret_lane':result,'synthetic_aggregate_with_actual_blocked_lane':blocked,'synthetic_aggregate_with_actual_ignore_denial':failure,
        'application_inputs_unchanged':True}
save_json(out/'repair-run.json',report)
print(json.dumps({'status':'PASS','actual_secret_lane':'BLOCKED','actual_child_exit':2,'report':str(out/'repair-run.json')}))
