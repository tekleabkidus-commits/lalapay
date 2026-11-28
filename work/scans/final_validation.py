"""Reinterpret saved actual outputs with final defensive parsers; not a new advisory fetch or full suite."""
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'application/tooling/security'))
sys.path.insert(0,str(ROOT/'application/tooling/ci'))
from scan_policy import composer_result,npm_result
from run_foundation import plan,read_scan_result
run=ROOT/'evidence/e0/scans-ci/20260910T145624-9d227ab0'
report=json.loads((run/'run.json').read_bytes());assert report['status']=='BLOCKED' and not report['changed_application_inputs']
checks=[]
for lane in plan(ROOT,run):
    if not lane.scan_report:continue
    old=next(r for r in report['results'] if r['name']==lane.name)
    result=read_scan_result(lane,(run/old['log']).read_bytes(),old['exit_code'],run)
    assert result['status']==old['status']
    checks.append({'lane':lane.name,'final_parser_status':result['status']})
dep=run/next(r for r in report['results'] if r['name']=='dependency_audit')['scan_report']
for label,parse in [('composer-audit',composer_result),('npm-audit',npm_result)]:
    metadata=json.loads((dep.parent/(label+'.command.json')).read_bytes())
    result=parse(json.loads((dep.parent/(label+'.stdout')).read_bytes()),metadata['exit_code'])
    assert result['status']=='COMMAND_PASSED'
    checks.append({'command':label,'saved_actual_output_final_interpretation':result})
out=ROOT/'work/scans/FINAL-INTERPRETATION.json';assert not out.exists()
out.write_text(json.dumps({'status':'PASS','scope':'Saved integrated outputs interpreted by final parsers; original fetch/runtime timestamp remains authoritative. No full rerun.', 'checks':checks},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks)}))
