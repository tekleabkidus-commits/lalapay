from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, base64
own=Path(__file__).resolve().parent; root=own.parents[2]; out=own/'review-005'; snap=out/'snapshot'; add=out/'addendum'
sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]; appends=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
    pair=[]
    for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
        before=(own/'review-004/snapshot'/rel).read_bytes(); current=(snap/rel).read_bytes(); after=(add/rel).read_bytes()
        assert current.startswith(before) and after.startswith(current), rel
        block=current[len(before):]; erratum=after[len(current):]
        assert b'192' in block and b'NOT_GRANTED' in block
        assert b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417' in erratum
        pair.append((block,erratum)); appends.append(erratum)
        records.append({'path':rel.as_posix(),'REQ004_prefix_preserved':True,'REQ005_prefix_preserved_in_addendum':True,'REQ005_append_bytes':len(block),'attribution_append_bytes':len(erratum),'final_sha256':sha(after)})
    assert pair[0]==pair[1],stage
assert len(set(appends))==1
erratum_rel=Path('supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md')
assert (add/erratum_rel).read_bytes()==(root/erratum_rel).read_bytes()
design=Path('delivery/ui/U00/U0.02/DESIGN-SYSTEM.md')
assert (snap/design).read_bytes().startswith((own/'retest-003/snapshot'/design).read_bytes())
identity=json.loads((snap/'delivery/ui/U00/preparation-005/CHECKPOINT-IDENTITY.json').read_bytes())
source_checks=[]
for ref in identity['sources']:
    assert sha((snap/ref['path']).read_bytes())==ref['sha256']==sha((root/ref['path']).read_bytes())
    source_checks.append(ref)
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta']
actual_delta={r['path']:r for r in delta if r['state']!='UNCHANGED'}
assert set(actual_delta)=={r['path'] for r in identity['frontendDelta']}
for row in identity['frontendDelta']:
    assert actual_delta[row['path']]['sha256']==row['afterSha256'] and actual_delta[row['path']]['old_sha256']==row['beforeSha256']
run_checks=[]; previous=None
for stamp in ['20260909T021749Z','20260909T022042Z','20260909T022409Z']:
    folder=snap/'delivery/ui/U00/preparation-005'/stamp
    inputs=json.loads((folder/'INPUT-MANIFEST.json').read_bytes())
    for rel,digest in inputs.items():
        file=(snap/'frontend'/rel) if stamp=='20260909T022409Z' else folder/'inputs/frontend'/rel
        assert sha(file.read_bytes())==digest,(stamp,rel)
    result=json.loads((folder/'RESULTS.json').read_bytes())
    assert not result['changedInputs']
    assert result['inputManifestSha256']==sha((folder/'INPUT-MANIFEST.json').read_bytes())
    for command in result['commands']:
        assert sha((folder/command['stdout']).read_bytes())==command['stdoutSha256']
        assert sha((folder/command['stderr']).read_bytes())==command['stderrSha256']
    browser=json.loads((folder/'artifacts/browser-results.json').read_bytes())
    run_checks.append({'run':stamp,'inputs':len(inputs),'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':browser['stats'],'changed_since_prior':[] if previous is None else [key for key in set(inputs)|set(previous) if inputs.get(key)!=previous.get(key)]})
    previous=inputs
assert len(previous)==64
assert run_checks[0]['browser_stats']['expected']==28 and run_checks[0]['browser_stats']['unexpected']==5
for r in run_checks[1:]:
    assert r['browser_stats']['expected']==33 and r['browser_stats']['unexpected']==0 and r['browser_stats']['flaky']==0 and r['browser_stats']['skipped']==0
assert run_checks[-1]['changed_since_prior']==['tests/browser/combobox.spec.ts']
browser=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())
assert browser['stats']['expected']==33 and browser['stats']['unexpected']==0
probes=json.loads((out/'independent-probes/results.json').read_bytes())
observations=[]
def collect(suite):
    for spec in suite.get('specs',[]):
        for test in spec.get('tests',[]):
            for result in test.get('results',[]):
                data={'test':spec['title'],'status':result['status'],'observations':[]}
                for attachment in result.get('attachments',[]):
                    if attachment.get('name')=='observed-state':
                        if 'body' in attachment:data['observations'].append(json.loads(base64.b64decode(attachment['body'])))
                observations.append(data)
    for child in suite.get('suites',[]):collect(child)
for suite in probes['suites']:collect(suite)
assert probes['stats']['expected']==3 and probes['stats']['unexpected']==4
result={'created_utc':datetime.now(timezone.utc).isoformat(),'record_checks':records,'paired_REQ005_appends':5,'paired_attribution_appends':5,'all_attribution_appends_identical':True,'erratum_identical':True,'design_system_append_only':True,'source_identity_checks':source_checks,'frontend_inputs':64,'frontend_changes':len(actual_delta),'producer_run_checks':run_checks,'independent_browser_stats':browser['stats'],'independent_probe_stats':probes['stats'],'probe_observations':observations,'stage_acceptance':'NOT_GRANTED','semantic_review':'No semantic/source-fact rerun; retained prior decisions with corrected agent attribution'}
(out/'RECORD-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'records_verified':len(records),'paired_appends':10,'source_hashes':len(source_checks),'frontend_inputs':64,'deltas':len(actual_delta),'producer_runs':run_checks,'independent_browser':browser['stats'],'independent_probes':probes['stats']},indent=2))
