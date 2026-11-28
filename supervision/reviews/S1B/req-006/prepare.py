"""Read/verify A's immutable checkpoint; create only a new B-owned copy."""
import hashlib, json, shutil
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
SOURCE = ROOT / 'supervision/requests/S1A/S1A-REQ-006'
OLD = ROOT / 'supervision/requests/S1A/S1A-REQ-003'
EXPECTED = '6f1b79e6acdd8458d0a843a72c34b2faac88a2e5ef796bcfa23b493594472ff1'
APP = OUT / 'project/application'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name, obj): (OUT/name).write_text(json.dumps(obj,indent=2),encoding='utf-8')
assert sha(SOURCE/'files-manifest.json') == EXPECTED
manifest=json.loads((SOURCE/'files-manifest.json').read_text(encoding='utf-8'))
seen=set()
for item in manifest['files']:
    rel=item['path']; p=(SOURCE/rel).resolve(); pure=PurePosixPath(rel)
    assert not pure.is_absolute() and '..' not in pure.parts and ':' not in rel and '\\' not in rel
    assert p.is_relative_to(SOURCE.resolve()) and rel not in seen and not p.is_symlink()
    assert p.stat().st_size == item['bytes'] and sha(p)==item['sha256'], rel
    seen.add(rel)
assert len(seen)==818
assert not APP.exists(), 'Refuse to overwrite earlier reviewer evidence'
original={x['path']:x['sha256'] for x in json.loads((OLD/'files-manifest.json').read_text(encoding='utf-8'))['files']}
current={x['path']:x['sha256'] for x in manifest['files']}
write('manifest-audit.json', {'utc':datetime.now(timezone.utc).isoformat(),'request':'S1A-REQ-006','manifest_sha256':EXPECTED,'verified_files':len(seen),'errors':[]})
write('request-delta.json', {'added':[p for p in current if p not in original], 'changed':[p for p in current if p in original and current[p]!=original[p]], 'removed':[p for p in original if p not in current]})
appfiles=[x for x in manifest['files'] if x['path'].startswith('application/')]
for item in appfiles:
    dest=OUT/'project'/item['path']; dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(SOURCE/item['path'],dest)
    assert sha(dest)==item['sha256']
vendor_source=OUT.parent/'req-003/e002-runtime/project/application/vendor'
assert sha(APP/'composer.lock')==sha(vendor_source.parent/'composer.lock')
assert not any(p.is_symlink() for p in vendor_source.rglob('*'))
shutil.copytree(vendor_source,APP/'vendor')
vendor_records=[{'path':p.relative_to(vendor_source).as_posix(),'sha256':sha(p),'copy_matches':sha(p)==sha(APP/'vendor'/p.relative_to(vendor_source))} for p in vendor_source.rglob('*') if p.is_file()]
assert all(x['copy_matches'] for x in vendor_records)
write('vendor-copy-hashes.json',vendor_records)
for name in ['temp','composer-home','composer-cache','xdg-cache','xdg-config','logs']: (OUT/name).mkdir()
pins=json.loads((APP/'docs/governance/secret-contract-source-pins.json').read_text(encoding='utf-8'))
source_records=[]
for rel,h in pins['sources'].items():
    live=ROOT/'documentation/docs-engineering'/rel
    frozen=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering'/rel
    assert sha(live)==sha(frozen)==h
    dest=OUT/'source'/rel; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(frozen,dest)
    source_records.append({'source':rel,'sha256':h,'live_and_frozen_match':True})
write('source-audit.json',source_records)
write('copy-audit.json',{'application_files':len(appfiles),'vendor_files':len(vendor_records),'vendor_source':str(vendor_source),'lock_sha256':sha(APP/'composer.lock'),'required_directories':{p:(APP/p).is_dir() for p in ['tests/Unit','bootstrap/cache','storage/framework/testing']},'originals':appfiles})
print(json.dumps({'verified_files':len(seen),'application_files':len(appfiles),'vendor_files':len(vendor_records),'source_pins':len(source_records)},indent=2))
