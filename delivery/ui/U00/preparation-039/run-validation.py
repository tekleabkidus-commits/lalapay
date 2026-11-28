from pathlib import Path
import datetime,hashlib,json,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
run=OUT/('validation-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'));run.mkdir(exist_ok=False)
paths={ROOT/r['path'] for r in read(OUT/'SOURCE-INPUTS.json')['files']};paths.update(OUT/n for n in ['PLAN.md','DRAFT-CONTINUITY.json','read-sources.py','SOURCE-READS.json','SOURCE-INPUTS.json','author-overlay.py','AUTHORED-OVERLAY.json','build-overlay.py','run-validation.py','verify-b037.py','B037-DISPOSITION.json','verify-b038.py','B038-DISPOSITION.json'])
paths.update(U0/'U0.01'/n for n in ['inventory-agent-backoffice.json','inventory-admin-checkout.json']);paths.update(U0/'preparation-037'/n for n in ['CURRENT-JOURNEYS.json','JOURNEY-SUPPLEMENT.json','VALIDATION.json','COVERAGE-DELTA.json'])
paths.update(ROOT/'supervision/reviews/S2B/review-037'/n for n in ['S2B-SRC-037.md','REPORT-MANIFEST.json']);paths.update(ROOT/'supervision/reviews/S2B/review-038'/n for n in ['S2B-SRC-038.md','REPORT-MANIFEST.json']);paths.add(ROOT/'supervision/requests/S2A/S2A-REQ-038/SNAPSHOT-MANIFEST.json')
(run/'inputs').mkdir();mapping=[]
for i,p in enumerate(sorted(paths)):
 dest=run/'inputs'/f'{i:03d}{p.suffix}';shutil.copyfile(p,dest);mapping.append({'path':p.relative_to(ROOT).as_posix(),'archivePath':dest.relative_to(run).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size})
save(run/'INPUT-ARCHIVE-MAP.json',mapping);cmd=[sys.executable,'-X','utf8',str(OUT/'build-overlay.py')];start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run(cmd,cwd=ROOT,capture_output=True)
(run/'stdout.log').write_bytes(r.stdout);(run/'stderr.log').write_bytes(r.stderr);outputs=[]
if r.returncode==0:
 (run/'outputs').mkdir()
 for n in ['FIELD-ACTION-OVERLAY.json','ERROR-GUIDANCE.json','CONTRACT-GAPS.json','VALIDATION.json','FIELD-ACTION-MAP.md']:
  shutil.copyfile(OUT/n,run/'outputs'/n);outputs.append({'path':n,'sha256':sha(OUT/n)})
same=all(sha(ROOT/m['path'])==m['sha256']==sha(run/m['archivePath']) for m in mapping)
save(run/'RESULT.json',{'command':cmd,'cwd':str(ROOT),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':r.returncode,'stdout':'stdout.log','stdoutSha256':sha(run/'stdout.log'),'stderr':'stderr.log','stderrSha256':sha(run/'stderr.log'),'inputMapSha256':sha(run/'INPUT-ARCHIVE-MAP.json'),'inputsUnchanged':same,'outputs':outputs,'status':'PASS_SOURCE_IDENTITIES_ONLY' if r.returncode==0 and same else 'FAILED_SOURCE_VALIDATION'})
print(json.dumps({'run':run.name,'inputs':len(mapping),'outputs':len(outputs),'inputsUnchanged':same,'exitCode':r.returncode}))
if r.returncode:print(r.stderr.decode('utf-8','replace'))
sys.exit(r.returncode or (0 if same else 1))
