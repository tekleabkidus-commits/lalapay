"""Record fresh immutable candidate checks outside the package; no operational material."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,subprocess,sys,uuid
ROOT=Path(__file__).resolve().parents[2];C=ROOT/'candidate-documentation-3.0.0'
out=ROOT/'evidence/source-candidate-3.0.0'/('run-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:6]);out.mkdir(parents=True)
python=ROOT/'work/.venv/Scripts/python.exe'
env=os.environ.copy();env.update(LALAPAY_DOCS_ROOT=str(C),LALAPAY_E0_EVIDENCE_DIR=str(out/'literal'),LALAPAY_VERIFY_WORKDIR=str(out/'temporary'))
jobs=[('focused-verifier',[str(python),'-B',str(C/'scripts/verify_documentation.py'),'--root',str(C),'--baseline',str(ROOT/'documentation'),'--json',str(out/'focused-verification.json')]),('frozen-regressions',[str(python),'-B','-m','unittest','discover','-s',str(C/'scripts'),'-p','test_verify_documentation.py','-v']),('adapted-literal-regressions',[str(python),'-B','-m','unittest','discover','-s',str(C/'scripts'),'-p','test_candidate_literal_acceptance.py','-v']),('contract-regressions',[str(python),'-B',str(ROOT/'work/source-3.0.0/test_candidate_contract.py')]),('candidate-mechanical',[str(python),'-B',str(ROOT/'work/source-3.0.0/verify_candidate_contract.py'),'--root',str(C),'--baseline',str(ROOT/'documentation'),'--json',str(out/'candidate-mechanical.json')])]
identities={p.relative_to(C).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in C.rglob('*') if p.is_file()}
rows=[]
for name,args in jobs:
 start=datetime.now(timezone.utc).isoformat();r=subprocess.run(args,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=out/(name+'.log');log.write_bytes(r.stdout)
 rows.append({'name':name,'argv':args,'cwd':str(ROOT),'started':start,'finished':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'log':log.name,'raw_log_sha256':hashlib.sha256(log.read_bytes()).hexdigest()})
 print(name,r.returncode,r.stdout.decode('utf-8',errors='replace')[-1200:],flush=True)
after={p.relative_to(C).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in C.rglob('*') if p.is_file()}
report={'scope':'Candidate documentary/model verification only; no operational secrets, services or qualified approvals','candidate_input_sha256':identities,'commands':rows,'candidate_unchanged':identities==after,'result':'PASS' if all(r['exit_code']==0 for r in rows) and identities==after else 'FAIL'}
(out/'report.json').write_bytes((json.dumps(report,indent=2)+'\n').encode());print(out,report['result']);sys.exit(0 if report['result']=='PASS' else 1)
