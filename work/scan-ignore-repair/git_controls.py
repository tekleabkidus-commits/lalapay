"""Actual pinned scanner native ignore counterexamples and repaired Git/stdin rejection, synthetic only."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys,uuid
ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'application/tooling/security'))
from scan_gates import gitleaks_tool,scan_git_scopes,run_command,save,expected_secret_detection
from scan_policy import gitleaks_result,aggregate
out=BASE/'git-controls'/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:6]);out.mkdir(parents=True)
scanner=gitleaks_tool(ROOT,out);repository=out/'synthetic-repository';repository.mkdir()
def git(label,*args,private=False):
    code,raw,_=run_command(['git',*args],repository,out,label,private=private)
    assert code==0,label
    return raw
git('init','init','-b','synthetic-only');git('name','config','user.name','Synthetic ignore control')
git('email','config','user.email','synthetic-ignore@example.invalid')
source=repository/'synthetic.txt';source.write_text('Public baseline\n')
git('add-baseline','add','synthetic.txt');git('commit-baseline','-c','commit.gpgsign=false','commit','-m','Synthetic baseline only')
base=git('base','rev-parse','HEAD').decode().strip()
clean=out/'clean';clean.mkdir();clean_rows=scan_git_scopes(repository,clean,scanner,base)
assert [r['status'] for r in clean_rows]==['COMMAND_PASSED','COMMAND_PASSED']
seed='gh'+'p_'+hashlib.sha256(b'Never issued S1A SCN049-F01 Git and stdin control').hexdigest()[:36]
source.write_text('SYNTHETIC_NEVER_ISSUED = "'+seed+'"\n')
git('add-negative','add','synthetic.txt');git('commit-negative','-c','commit.gpgsign=false','commit','-m','Synthetic negative only')
leaking=out/'leaking';leaking.mkdir();leaking_rows=scan_git_scopes(repository,leaking,scanner,base)
assert all(expected_secret_detection(r) for r in leaking_rows),'Parser/infrastructure FAIL cannot stand in for actual expected scanner findings'
diff_row=next(r for r in leaking_rows if r['name']=='diff')
assert all(f.get('location_kind')=='STDIN_STREAM_LINE' and len(f.get('stream_sha256',''))==64 for f in diff_row['findings'])
patch=git('diff-bytes','diff','--no-ext-diff','--no-textconv',base,'--',private=True)
fingerprints=[];native_commands=[]
for label,input_bytes in [('repository-history',None),('diff-scan',patch)]:
    argv=json.loads((leaking/(label+'.command.json')).read_bytes())['argv']
    code,raw,_=run_command(argv,repository,out,'native-'+label+'-before',private=True,input_bytes=input_bytes)
    native=json.loads(raw);assert code==20 and native and any(r['RuleID']=='github-pat' for r in native)
    fingerprints.extend(r['Fingerprint'] for r in native)
    native_commands.append((label,argv,input_bytes))
ignore=repository/'.gitleaksignore';ignore.write_text('\n'.join(fingerprints)+'\n')
source_hash=hashlib.sha256(source.read_bytes()).hexdigest();ignore_hash=hashlib.sha256(ignore.read_bytes()).hexdigest()
native_after=[]
for label,argv,input_bytes in native_commands:
    code,raw,_=run_command(argv,repository,out,'native-'+label+'-after',private=True,input_bytes=input_bytes)
    result=gitleaks_result(json.loads(raw),code);assert result['status']=='COMMAND_PASSED'
    native_after.append({'name':label,**result,'scope':'Deliberately unwrapped upstream command proves native ignore loading; not an accepted scan.'})
guarded=out/'guarded';guarded.mkdir();guarded_rows=scan_git_scopes(repository,guarded,scanner,base)
assert all(r['status']=='FAIL' and r.get('ignore_policy_failed') and r.get('scanner_started') is False for r in guarded_rows)
assert aggregate([{'status':'COMMAND_PASSED'},*guarded_rows])=='FAIL'
assert hashlib.sha256(source.read_bytes()).hexdigest()==source_hash and hashlib.sha256(ignore.read_bytes()).hexdigest()==ignore_hash
record={'status':'PASS','scope':'Actual pinned scanner on isolated unsigned synthetic repository only; no application Git writes.',
    'clean':clean_rows,'actual_negative':leaking_rows,'native_ignored_false_clean':native_after,'repaired_boundary':guarded_rows,
    'source_sha256':source_hash,'ignore_sha256':ignore_hash,'inputs_preserved':True}
assert seed not in json.dumps(record);save(out/'result.json',record)
print(json.dumps({'status':'PASS','report':str(out/'result.json'),'native_modes_proved':2,'repaired_modes_failed_closed':2}))
