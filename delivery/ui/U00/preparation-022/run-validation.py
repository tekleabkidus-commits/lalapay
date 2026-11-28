"""Archive exact inputs and outputs for every validation attempt, before any rerun."""
from pathlib import Path
import csv,datetime,hashlib,json,shutil,subprocess,sys
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3];PB=ROOT/'implementation-playbook-1.0.1';U0=OUT.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');dest=OUT/f'validation-{stamp}';dest.mkdir()
config=json.loads((OUT/'CONTEXT-RANGES.json').read_text());docids={'frontend/03'}|set(config['common'])|{d for ranges in config['groups'].values() for d in ranges}
docs=list(csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig',newline='')))
inputs=[PB/'registers/SOURCE-UNITS.csv',PB/'registers/SOURCE-DOCUMENTS.csv',U0/'U0.01/source-coverage.csv',PB/'ui/U00/SOURCE-READING-LIST.md']
inputs += [OUT/n for n in ['build-reconciliation.py','curated-facts.py','CONTEXT-RANGES.json','REVIEW-LEDGER.md','run-validation.py']]
for folder,names in [('semantic-004',['FACT-LEDGER.json','UNIT-RECONCILIATION-QUEUE.json','NAVIGATION-DISCREPANCY.json']),('preparation-016',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('preparation-019',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]:inputs += [U0/folder/n for n in names]
inputs += [PB/'reference/baseline-2.1.0'/d['source_path'] for d in docs if d['doc_id'] in docids]
manifest=[]
for p in inputs:
 rel=p.relative_to(ROOT);target=dest/'inputs'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);manifest.append({'path':rel.as_posix(),'sha256':sha(target)})
(dest/'INPUT-MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
script=OUT/'build-reconciliation.py';before=sha(script);start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run([sys.executable,'-X','utf8',str(script)],capture_output=True)
(dest/'stdout.log').write_bytes(r.stdout);(dest/'stderr.log').write_bytes(r.stderr)
outputs=[]
for n in ['FACT-LEDGER.json','SOURCE-READS.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json','SUPPLEMENTAL-SURFACE-SELECTION.json','VALIDATION.json']:
 p=OUT/n
 if p.exists():
  target=dest/'outputs'/n;target.parent.mkdir(exist_ok=True);shutil.copyfile(p,target);outputs.append({'path':n,'sha256':sha(target)})
assert all(sha(ROOT/i['path'])==i['sha256'] for i in manifest)
if r.returncode==0:
 archived={i['path']:i['sha256'] for i in manifest};assert all(archived[i['path']]==i['sha256'] for i in json.loads((OUT/'VALIDATION.json').read_text())['inputs'])
(dest/'RESULT.json').write_text(json.dumps({'command':[sys.executable,'-X','utf8',str(script)],'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':r.returncode,'scriptSha256':before,'scriptUnchanged':sha(script)==before,'stdoutSha256':sha(dest/'stdout.log'),'stderrSha256':sha(dest/'stderr.log'),'inputManifestSha256':sha(dest/'INPUT-MANIFEST.json'),'outputs':outputs,'boundary':'Source identities/fact anchors only; exact inputs and output bytes captured per invocation; no software or semantic acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'evidence':str(dest),'exitCode':r.returncode}));print(r.stdout.decode('utf-8','replace'));print(r.stderr.decode('utf-8','replace'));sys.exit(r.returncode)
