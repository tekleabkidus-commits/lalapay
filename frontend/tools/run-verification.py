"""Records actual local commands and immutable input identities, never a stage PASS."""
from pathlib import Path
import datetime, hashlib, json, platform, shutil, subprocess, re
root=Path(__file__).resolve().parents[1]
out=root.parent/'delivery/ui/U00'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
run=out/'verification'/stamp
run.mkdir(parents=True)
files=[p for base in ['apps','packages','tests','tools'] for p in (root/base).rglob('*') if p.is_file() and not any(x in p.parts for x in ['dist','node_modules','__pycache__'])]
files += [root/p for p in ['package.json','package-lock.json','tsconfig.json','playwright.config.ts','vitest.config.ts','.npmrc']]
inputs={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
(run/'INPUT-MANIFEST.json').write_text(json.dumps(inputs,indent=2),encoding='utf-8')
commands=[['npm','run','typecheck'],['npm','run','check:boundaries'],['npm','test'],['npm','run','build'],['npm','run','check:artifacts'],['node','tools/verify-independence.mjs'],['npm','run','test:browser'],['npm','audit','--ignore-scripts','--audit-level=high']]
results=[]
for i,cmd in enumerate(commands,1):
    start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    result=subprocess.run([shutil.which(cmd[0]),*cmd[1:]],cwd=root,capture_output=True,encoding='utf-8',errors='replace')
    logfile=run/f'{i:02d}-{re.sub(r"[^A-Za-z0-9._-]", "-", cmd[-1])}.log'
    logfile.write_text(result.stdout+'\n'+result.stderr,encoding='utf-8')
    row={'command':cmd,'cwd':str(root),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'log':logfile.relative_to(out).as_posix()}
    results.append(row)
    print(json.dumps(row),flush=True)
    if result.returncode: break
changed=[p for p,h in inputs.items() if not (root/p).exists() or hashlib.sha256((root/p).read_bytes()).hexdigest()!=h]
report={'run':stamp,'environment':platform.platform(),'inputManifestSha256':hashlib.sha256((run/'INPUT-MANIFEST.json').read_bytes()).hexdigest(),'commands':results,'changedInputs':changed,'status':'PASS_SCOPED' if len(results)==len(commands) and all(r['exitCode']==0 for r in results) and not changed else 'INCOMPLETE_OR_FAILED','limitations':['Contract-only fixtures; no real backend integration','Screen reader and Safari/iOS/Android NOT_RUN','Asset-retention file fixture does not prove old live sessions finish','No release-wide CI or deployed-host evidence']}
(run/'RESULTS.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
(out/'LATEST-VERIFICATION.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({'status':report['status'],'run':str(run),'changedInputs':changed}),flush=True)
