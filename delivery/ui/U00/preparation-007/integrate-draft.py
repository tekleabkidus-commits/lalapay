"""Integrate the exercised draft only after the separate combobox repair is independently closed."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONTEND=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=ROOT/'supervision/reviews/S2B/retest-006/S2B-UI-006.md'
if sha(report)!='e0b14e06617f05ac52e76b530693e332fbe197c371397cb72179a01bf9166c23':raise SystemExit('Independent repair closure identity mismatch')
base=json.loads((ROOT/'supervision/requests/S2A/S2A-REQ-006/SNAPSHOT-MANIFEST.json').read_text())
for item in base['files']:
 if item['path'].startswith('frontend/') and '/dist/' not in item['path'] and sha(ROOT/item['path'])!=item['sha256']:raise SystemExit('Live frontend diverged from006')
prototype=OUT/'prototype-20260909T025253Z'
if json.loads((prototype/'RESULTS.json').read_text())['status']!='PROTOTYPE_PASS_ONLY':raise SystemExit('Prototype not passed')
for name in ['VirtualizedTable.tsx','virtualized-table.css']:shutil.copyfile(OUT/'draft'/name,FRONTEND/'packages/design-system/src'/name)
for name in ['CollectionExample.tsx','collection-copy.ts']:shutil.copyfile(OUT/'draft'/name,FRONTEND/'apps/agent-portal/src'/name)
shutil.copyfile(OUT/'draft/large-collection.spec.ts',FRONTEND/'tests/browser/large-collection.spec.ts')
index=FRONTEND/'packages/design-system/src/index.ts';index.write_text(index.read_text()+"export * from './VirtualizedTable';\n",encoding='utf-8')
main=FRONTEND/'apps/agent-portal/src/main.tsx';main.write_text(main.read_text().replace("import {FoundationInputs} from './FoundationInputs';","import {FoundationInputs} from './FoundationInputs';\nimport {CollectionExample} from './CollectionExample';").replace('<FoundationInputs/>','<FoundationInputs/><CollectionExample/>'),encoding='utf-8')
commands=[['npm','install','--workspace','@lalapay/design-system','--save-exact','--ignore-scripts','--no-audit','@tanstack/react-virtual@3.14.11'],['npm','audit','--json']];records=[]
for index,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();result=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=FRONTEND,capture_output=True)
 for suffix,stream in [('stdout',result.stdout),('stderr',result.stderr)]:(OUT/f'integration-{index:02d}-{suffix}.log').write_bytes(stream)
 records.append({'command':command,'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'stdoutSha256':sha(OUT/f'integration-{index:02d}-stdout.log'),'stderrSha256':sha(OUT/f'integration-{index:02d}-stderr.log')});(OUT/'INTEGRATION-COMMANDS.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8');print(json.dumps(records[-1]),flush=True)
 if result.returncode:raise SystemExit(result.returncode)
for path in ['packages/design-system/src/VirtualizedTable.tsx','packages/design-system/src/virtualized-table.css','apps/agent-portal/src/CollectionExample.tsx','apps/agent-portal/src/collection-copy.ts','apps/agent-portal/src/main.tsx','packages/design-system/src/index.ts','packages/design-system/package.json','package-lock.json']:
 if sha(FRONTEND/path)!=sha(prototype/'inputs/frontend'/path):raise SystemExit('Integrated input differs from tested draft: '+path)
print('Integrated application/dependency bytes match the exercised prototype. Full default verification remains required.',flush=True)
