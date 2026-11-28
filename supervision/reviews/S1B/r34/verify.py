from pathlib import Path
import json,hashlib,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-034';B=P/'supervision/requests/S1A/S1A-REQ-033'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='ed5e33ca2d55870b25e3fd0057b705fdd202ab119855161a32f8f7450aa32d54'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==60 and len({f['path'] for f in m['files']})==60
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'manifest_sha256':sha(S/'files-manifest.json'),'manifest':m});shutil.copy2(S.parent/'S1A-REQ-034.md',R/'request.md')
assert not (R/'inputs').exists();(R/'inputs').mkdir()
for f in m['files']:
 src=S/f['path'];dst=R/'inputs'/f['path'];dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
inv=R/'inputs/work/runtime-artifacts/PUBLIC-ARTIFACT-INVENTORY.json';assert sha(inv)=='7e07c8f9dfc3bd86a2f783a39565ef0ae7f5e7dd113a44a9e281e1ac6cc50356';a=json.loads(inv.read_text());old=json.loads((R.parent/'r32/copied-inputs.json').read_text())
assert {f['path'].removeprefix('candidate-fixture/'):f['sha256'] for f in a['accepted_support_files']}==old['code']
identities=a['accepted_support_files']+a['source_files']+[a['accepted_owner_repair_report'],a['saved_runtime_discovery']['report']]+a['saved_runtime_discovery']['raw_logs'];assert len(identities)==len({r['path'] for r in identities})==37
for row in identities:
 for root in [S,P]:assert sha(root/row['path'])==row['sha256'] and (root/row['path']).stat().st_size==row['bytes']
assert a['active_source']=='2.1.0' and a['active_kit']=='1.0.1' and a['candidate_source_status']=='NOT_ADOPTED' and a['runtime_state']=='UNAVAILABLE_NOT_CREATED' and a['qualified_state']=='NOT_GRANTED'
assert len(a['artifact_groups'])==17 and len({g['role'] for g in a['artifact_groups']})==17
expected=('source-owner','fixture-contract','broker-code','crypto-library-provider','runner-image','kernel-host-controls','postgres-initdb-binaries','libpq-client-binaries','broker-launch-profile','four-client-profiles','three-native-profiles','lease-adapter','persistent-resource-registry','independent-watchdog','next-start-reconciler','resource-absence-observer','audit-writer-recovery-contract')
assert {g['role'] for g in a['artifact_groups']}==set(expected)
known={f['path'] for f in a['accepted_support_files']+a['source_files']}
for g in a['artifact_groups']:
 assert set(g['actual_supporting_files'])<=known and len(set(g['actual_supporting_files']))==len(g['actual_supporting_files'])
 assert g['support_scope']=='REVIEWED_PUBLIC_METADATA_OR_DISABLED_CODE_ONLY' and g['operational_artifact_state']=='MISSING_OR_NOT_QUALIFIED' and g['missing_concrete_public_artifacts']
 if g['role'] in ('independent-watchdog','next-start-reconciler'):assert g['actual_supporting_files']==[]
d=a['saved_runtime_discovery'];original=json.loads((S/d['report']['path']).read_text());assert original['status']=='NOT_READY_ISSUANCE_DISABLED' and original['exit_code']==2 and d['observation_time_utc']==original['at_utc']=='2026-09-09T03:19:32.740862+00:00'
assert d['fresh_discovery_run'] is False and d['qualified_fixture_runner']=='NOT_PROVIDED' and d['postgres_libpq_openssl_actual_binary_identity']=='NOT_INSPECTED_OR_QUALIFIED'
assert d['reported_docker_client']==original['runtime_discovery']['docker_client'] and d['reported_daemon_and_image_metadata']==[{'label':r['label'],'metadata':r['metadata']} for r in original['runtime_discovery']['observations']]
for observation,row in zip(original['runtime_discovery']['observations'],d['raw_logs'],strict=True):assert observation['log_sha256']==row['sha256'] and row['path'].endswith('/'+observation['log'])
assert original['precheck_code_sha256']==old['code']['precheck.py']
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);prior=B/rel;assert p.read_bytes().startswith(prior.read_bytes()) and '## E0-CHG-A35' in p.read_text();continuity.append({'path':rel.as_posix(),'prior_sha256':sha(prior),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
for n in ['cleanup_contract.py','test_cleanup_contract.py','CLEANUP-CONTRACT.md']:assert sha(P/'candidate-fixture'/n)==sha(B/'candidate-fixture'/n)==sha(R.parent/'r33/candidate-fixture'/n)
# Independently reconstitute exactly the builder's explicit 73 read inputs.
captured=set();effective={}
for req in ['S1A-REQ-031','S1A-REQ-032']:
 root=P/'supervision/requests/S1A'/req;manifest=root/'files-manifest.json';captured.add(manifest)
 assert sha(manifest)=={'S1A-REQ-031':'e7076a40904c9b945aa9423747256719e518accdf554d39a25616630927859b7','S1A-REQ-032':'e7455d7786127f7bc19f75d419985eaaa6d4a8c5e0989bbc0379493383c6d31d'}[req]
 for row in json.loads(manifest.read_text())['files']:
  if row['path'].startswith('candidate-fixture/'):
   assert sha(root/row['path'])==row['sha256'];captured.add(root/row['path']);effective[row['path']]=row
for name,row in effective.items():assert sha(P/name)==row['sha256'];captured.add(P/name)
for row in identities:captured.add(P/row['path'])
assert len(captured)==73
dump('reconstructed-builder-inputs.json',[{'path':p.relative_to(P).as_posix(),'sha256':sha(p)} for p in sorted(captured)])
receipt=json.loads((S/'work/runtime-artifacts/PRESERVATION.json').read_text());assert receipt['referenced_public_files_verified']==37 and receipt['req033_pending_files_unchanged']==3 and receipt['pre_A35_live_prefixes_preserved']==15
out={'immutable_members_verified':60,'referenced_file_identities_verified_original_and_frozen':37,'accepted_support_files_exact_REQ032':31,'operational_groups_explicitly_missing_or_unqualified':17,'historical_observation_timestamp':d['observation_time_utc'],'historical_NOT_READY_exit_code':2,'historical_raw_logs_verified':2,'builder_read_inputs_independently_reconstructed':73,'REQ033_three_new_files_still_identical':True,'A35_prefixes_preserved':15,'runtime_or_behavioral_execution':'NONE','scope':'Read-only document/file-byte provenance inspection; builder not re-executed'};dump('verification-results.json',out);print(json.dumps(out,indent=2))
