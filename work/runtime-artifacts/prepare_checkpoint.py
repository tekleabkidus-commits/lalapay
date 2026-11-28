"""Select the existing public artifact inventory for independent documentary review."""
from datetime import datetime, timezone
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def sha(data): return hashlib.sha256(data).hexdigest()
inventory_path='work/runtime-artifacts/PUBLIC-ARTIFACT-INVENTORY.json'
raw=(ROOT/inventory_path).read_bytes()
assert sha(raw)=='7e07c8f9dfc3bd86a2f783a39565ef0ae7f5e7dd113a44a9e281e1ac6cc50356'
inventory=json.loads(raw)
identities=inventory['accepted_support_files']+inventory['source_files']+[inventory['accepted_owner_repair_report'],
    inventory['saved_runtime_discovery']['report']]+inventory['saved_runtime_discovery']['raw_logs']
for row in identities:
    data=(ROOT/row['path']).read_bytes()
    assert sha(data)==row['sha256'] and len(data)==row['bytes'],row['path']
request='supervision/requests/S1A/S1A-REQ-033'
manifest=(ROOT/request/'files-manifest.json').read_bytes()
assert sha(manifest)=='5e122bebd23cf91241f928db05857677480c5aa3841ba005f5937f2c09b21801'
prefixes=pending=0
for row in json.loads(manifest)['files']:
    name=row['path']
    if name in ('candidate-fixture/cleanup_contract.py','candidate-fixture/test_cleanup_contract.py','candidate-fixture/CLEANUP-CONTRACT.md'):
        assert sha((ROOT/name).read_bytes())==row['sha256'];pending+=1
    if name.endswith(('EXECUTION.md','SESSION-HANDOFF.md','CONTINUITY-REGISTER.md')):
        assert (ROOT/name).read_bytes().startswith((ROOT/request/name).read_bytes());prefixes+=1
assert (prefixes,pending)==(15,3)
receipt='work/runtime-artifacts/PRESERVATION.json'
assert not (ROOT/receipt).exists()
(ROOT/receipt).write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'referenced_public_files_verified':len(identities),
    'req033_pending_files_unchanged':pending,'pre_A35_live_prefixes_preserved':prefixes,
    'scope':'Read-only actual file identity and historical-observation preservation; no runtime observation or execution.'},indent=2)+'\n',encoding='utf-8')
files=[row['path'] for row in identities]+[inventory_path,'work/runtime-artifacts/README.md',
    'work/runtime-artifacts/build_inventory.py','work/runtime-artifacts/prepare_checkpoint.py',receipt]
selection=ROOT/'work/fixture_artifact_inventory_selection.json'
assert not selection.exists()
selection.write_text(json.dumps({'base_request':'S1A-REQ-031+S1A-REQ-032; independent of pending S1A-REQ-033','files':sorted(set(files))},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reference_identities':len(identities),'pending_files_unchanged':pending,'prefixes':prefixes}))
