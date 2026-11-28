from pathlib import Path
import hashlib,json,subprocess,sys
OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
before=json.loads((OUT/'DRAFT-IDENTITY.json').read_text());paths=[OUT/'draft/apps'/app/'vite.config.ts' for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']];old={p.relative_to(OUT).as_posix():sha(p) for p in paths}
script=OUT/'prepare-draft.py';body=script.read_text();assert body.count("from './src/app-copy';")==1;script.write_text(body.replace("from './src/app-copy';","from './src/app-copy.ts';"),encoding='utf-8')
r=subprocess.run([sys.executable,'-X','utf8',str(script)],capture_output=True);assert r.returncode==0,r.stderr.decode('utf-8','replace')
(OUT/'CONFIG-IMPORT-REFINEMENT.json').write_text(json.dumps({'prototype':'prototype-20260909T064804Z','firstPrototype':'All7commands/4titlecases/30units pass; four Vite native-config future-compatibility warnings preserved.','reason':'Use explicit.ts config imports; existing tsconfig already permits TypeScript extensions. No flag or warning suppression added.','priorDraftIdentity':before,'files':[{'path':p.relative_to(OUT).as_posix(),'beforeSha256':old[p.relative_to(OUT).as_posix()],'afterSha256':sha(p)} for p in paths],'setupCommandExit':r.returncode,'setupStdout':r.stdout.decode('utf-8','replace'),'setupStderr':r.stderr.decode('utf-8','replace'),'newValidation':'REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'refinedConfigs':len(paths)}))
