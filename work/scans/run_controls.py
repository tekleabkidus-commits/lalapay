"""Actual scanner controls in isolated, explicitly synthetic inputs. No application or remote Git writes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys,uuid
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'application/tooling/security'))
from scan_gates import tools,gitleaks_tool,secret_negative_control,dependency_negative_control,scan_git_scopes,run_command,save

out=ROOT/'work/scans/controls'/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:6]);out.mkdir(parents=True)
scanner=gitleaks_tool(ROOT,out)
rows=[secret_negative_control(ROOT,out,scanner)]
commands=tools(out)
for name in ('npm-userconfig','npm-globalconfig'):(out/name).write_bytes(b'')
npm=[*commands['npm'],'--userconfig',str(out/'npm-userconfig'),'--globalconfig',str(out/'npm-globalconfig'),
     '--registry=https://registry.npmjs.org','--cache',str(out/'npm-cache'),'--ignore-scripts=true']
rows.append(dependency_negative_control(npm,out))
repository=out/'synthetic-git-fixture';repository.mkdir()
def git(label,*args):
    code,raw,_=run_command(['git',*args],repository,out,label)
    if code!=0:raise RuntimeError('Synthetic Git preparation failed: '+label)
    return raw.decode().strip()
git('fixture-init','init','-b','synthetic-scan-control')
git('fixture-name','config','user.name','Synthetic scanner control')
git('fixture-email','config','user.email','synthetic-scanner@example.invalid')
path=repository/'synthetic.txt';path.write_text('Public nonsecret scanner fixture.\n')
git('fixture-add','add','synthetic.txt');git('fixture-commit','-c','commit.gpgsign=false','commit','-m','Synthetic scanner baseline only')
base=git('fixture-head','rev-parse','HEAD')
clean=out/'git-clean';clean.mkdir();clean_rows=scan_git_scopes(repository,clean,scanner,base)
seed='gh'+'p_'+hashlib.sha256(b'LalaPay synthetic never-issued Git scan control').hexdigest()[:36]
path.write_text('Synthetic never-issued control: '+seed+'\n')
diff=out/'git-diff-negative';diff.mkdir();diff_rows=scan_git_scopes(repository,diff,scanner,base)
git('fixture-add-negative','add','synthetic.txt');git('fixture-commit-negative','-c','commit.gpgsign=false','commit','-m','Synthetic never-issued scanner negative only')
history=out/'git-history-negative';history.mkdir();history_rows=scan_git_scopes(repository,history,scanner,base)
passed=[r['status'] for r in clean_rows]==['COMMAND_PASSED','COMMAND_PASSED'] and [r['status'] for r in diff_rows]==['COMMAND_PASSED','FAIL'] and [r['status'] for r in history_rows]==['FAIL','FAIL']
rows.append({'name':'actual-git-controls','status':'COMMAND_PASSED' if passed else 'FAIL','scope':'Isolated unsigned synthetic Git repository, not application commits/provenance.',
             'clean':clean_rows,'uncommitted_negative':diff_rows,'committed_negative':history_rows})
save(out/'controls.json',{'scope':'REAL_SCANNERS_SYNTHETIC_INPUTS_ONLY','results':rows})
print(json.dumps({'report':str(out/'controls.json'),'results':[{'name':r['name'],'status':r['status']} for r in rows]}))
sys.exit(0 if all(r['status']=='COMMAND_PASSED' for r in rows) else 1)
