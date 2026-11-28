"""Archive exact source-only inputs and raw results before executing bounded validators."""
from pathlib import Path
import csv,datetime,hashlib,json,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'); RUN=OUT/f'validation-{stamp}';RUN.mkdir(exist_ok=False)
pb=ROOT/'implementation-playbook-1.0.1'; docs={r['doc_id']:r for r in csv.DictReader((pb/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))};units={r['unit_id']:r for r in csv.DictReader((pb/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))}
journeys=json.loads((OUT/'AUTHORED-JOURNEYS.json').read_text(encoding='utf-8'))['records'];docids={'security/13','frontend/04','frontend/05','security/03','domains/18'}|{units[u]['doc_id'] for j in journeys for u in j['sourceUnitIds']}
paths={pb/'registers/SOURCE-DOCUMENTS.csv',pb/'registers/SOURCE-UNITS.csv'}|{pb/'reference/baseline-2.1.0'/docs[d]['source_path'] for d in docids}
paths.update(OUT/n for n in ['AUTHORED-JOURNEYS.json','author-journeys.py','build-role-map.py','verify-reviews.py','run-validation.py','PLAN.md','DRAFT-CONTINUITY.json'])
paths.update(OUT.parent/'U0.01'/n for n in ['inventory-agent-backoffice.json','inventory-admin-checkout.json'])
paths.update(pb/'ui/U00/U0.01'/n for n in ['PROMPT.md','README.md'])
paths.update(ROOT/f'supervision/reviews/S2B/review-{n}'/f for n in ['031','032'] for f in [f'S2B-UI-{n}.md','REPORT-MANIFEST.json'])
(RUN/'inputs').mkdir();mapping=[]
for i,p in enumerate(sorted(paths)):
 target=RUN/'inputs'/f'{i:03d}{p.suffix}';shutil.copyfile(p,target);mapping.append({'path':p.relative_to(ROOT).as_posix(),'archivePath':target.relative_to(RUN).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size})
save(RUN/'INPUT-ARCHIVE-MAP.json',mapping); results=[]
for name in ['verify-reviews.py','build-role-map.py']:
 cmd=[sys.executable,'-X','utf8',str(OUT/name)];r=subprocess.run(cmd,cwd=ROOT,capture_output=True);prefix=name.removesuffix('.py')
 (RUN/f'{prefix}.stdout.log').write_bytes(r.stdout);(RUN/f'{prefix}.stderr.log').write_bytes(r.stderr)
 results.append({'command':cmd,'cwd':str(ROOT),'exitCode':r.returncode,'stdout':f'{prefix}.stdout.log','stderr':f'{prefix}.stderr.log','stdoutSha256':sha(RUN/f'{prefix}.stdout.log'),'stderrSha256':sha(RUN/f'{prefix}.stderr.log')})
 if r.returncode:break
outputs=[]
if all(r['exitCode']==0 for r in results):
 (RUN/'outputs').mkdir()
 for name in ['ROLE-ROSTER.json','ROLE-MATRIX.json','JOURNEYS.json','COVERAGE-GAPS.json','SOURCE-READS.json','SOURCE-INPUTS.json','VALIDATION.json','ROLE-JOURNEY-MAP.md','B031-DISPOSITION.json','B032-DISPOSITION.json']:
  shutil.copyfile(OUT/name,RUN/'outputs'/name);outputs.append({'path':name,'sha256':sha(OUT/name)})
unchanged=all(sha(ROOT/r['path'])==r['sha256']==sha(RUN/r['archivePath']) for r in mapping)
save(RUN/'RESULT.json',{'runs':results,'inputMapSha256':sha(RUN/'INPUT-ARCHIVE-MAP.json'),'inputsUnchanged':unchanged,'outputs':outputs,'exitCode':max(r['exitCode'] for r in results),'endedAt':datetime.datetime.now(datetime.timezone.utc).isoformat()})
print(json.dumps({'run':RUN.relative_to(ROOT).as_posix(),'inputs':len(mapping),'outputs':len(outputs),'inputsUnchanged':unchanged,'exitCodes':[r['exitCode'] for r in results]}))
for r in results:
 if r['exitCode']:print((RUN/r['stderr']).read_text(encoding='utf-8'))
sys.exit(max(r['exitCode'] for r in results))
