"""Fixed local security commands with explicit missing-scope and infrastructure failures."""
from __future__ import annotations
import argparse,hashlib,json,os,re,shutil,stat,subprocess,sys,uuid
import tarfile
from tempfile import TemporaryDirectory
from pathlib import Path, PurePosixPath
from datetime import datetime,timezone
import frontend_candidate
from install_gitleaks import scanner_profile
from scan_policy import InvalidReport,composer_result,npm_result,gitleaks_result,aggregate

HERE=Path(__file__).resolve().parent
PIN=json.loads((HERE/'toolchain.json').read_bytes())
def sha(data):return hashlib.sha256(data).hexdigest()
def save(path,value):path.write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
def item(path,root):
    data=path.read_bytes();return {'path':path.relative_to(root).as_posix(),'bytes':len(data),'sha256':sha(data)}
def clean_env(out):
    env={k:v for k,v in os.environ.items() if k.upper() in {'PATH','PATHEXT','SYSTEMROOT','WINDIR','COMSPEC','TEMP','TMP'}}
    home=out/'tool-home';home.mkdir(exist_ok=True)
    env.update({'COMPOSER_HOME':str(home),'COMPOSER_CACHE_DIR':str(out/'composer-cache'),
        'COMPOSER_NO_INTERACTION':'1','HOME':str(home),'USERPROFILE':str(home),'CI':'true'})
    return env
def run_command(argv,cwd,out,label,*,private=False,timeout=300,input_bytes=None):
    started=datetime.now(timezone.utc).isoformat()
    try:
        child=subprocess.run(argv,cwd=cwd,env=clean_env(out),input=input_bytes,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=timeout)
        code=child.returncode;stdout=child.stdout;stderr=child.stderr;failure=None
    except subprocess.TimeoutExpired as error:
        code=None;stdout=error.stdout or b'';stderr=error.stderr or b'';failure=type(error).__name__
    except OSError as error:
        code=None;stdout=b'';stderr=b'';failure=type(error).__name__
    record={'argv':[str(a) for a in argv],'cwd':str(cwd),'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
        'exit_code':code,'stdout_sha256':sha(stdout),'stderr_sha256':sha(stderr),'failure_type':failure,
        'raw_output_retained':not private,'environment':'Allowlisted OS process fields; isolated HOME/Composer config; no inherited package-manager credentials/options'}
    if input_bytes is not None:record['stdin_sha256']=sha(input_bytes)
    if not private:
        (out/(label+'.stdout')).write_bytes(stdout);(out/(label+'.stderr')).write_bytes(stderr)
    else:
        record['privacy']='Raw scanner output stays in memory; Match/Secret/context and arbitrary stderr are never persisted or printed.'
    save(out/(label+'.command.json'),record)
    return code,stdout,record
def require_tool(name):
    found=shutil.which(name)
    if not found:raise InvalidReport('Required tool unavailable: '+name)
    return Path(found).resolve()
def tools(out):
    php=require_tool('php');node=require_tool('node')
    composer=require_tool('composer')
    if composer.suffix.lower()=='.bat':composer=composer.with_name('composer')
    npm=node.parent/'node_modules/npm/bin/npm-cli.js' if os.name=='nt' else require_tool('npm')
    if not composer.is_file() or not npm.is_file():raise InvalidReport('Package-manager entrypoint unavailable')
    commands={'composer':[str(php),str(composer)],'npm':[str(node),str(npm)]}
    versions={}
    code,raw,_=run_command([str(php),'-r','echo PHP_VERSION;'],out,out,'version-php')
    if code!=0 or raw.decode().strip()!=PIN['php_version']:raise InvalidReport('PHP runtime version differs from reviewed profile')
    versions['php']=raw.decode().strip()
    for name,argv in [('composer',commands['composer']),('npm',commands['npm']),('node',[str(node)])]:
        code,raw,_=run_command([*argv,'--version'],out,out,'version-'+name)
        if code!=0:raise InvalidReport('Tool version query failed')
        value=raw.decode('utf-8').strip()
        if (name=='composer' and not value.startswith('Composer version '+PIN['composer_version']+' ')) or (name!='composer' and value!=PIN[name+'_version']):
            raise InvalidReport('Tool version differs from reviewed profile: '+name)
        versions[name]=value
    save(out/'tool-identities.json',{'versions':versions,'files':[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in (php,composer,node,npm)],
        'limit':'Executable/entrypoint identity and observed versions; not a complete installed tool/dependency tree or signed runtime attestation.'})
    return commands
def frontend_inventory(workspace):
    pin=PIN['frontend_reference'];manifest_path=workspace/pin['manifest']
    if not manifest_path.is_file():raise InvalidReport('Required identified frontend manifest absent')
    manifest_bytes=manifest_path.read_bytes()
    if sha(manifest_bytes)!=pin['sha256']:raise InvalidReport('Required identified frontend manifest differs')
    manifest=json.loads(manifest_bytes)
    rows=[row for row in manifest['files'] if row['path'].startswith('frontend/')]
    if len(rows)!=156:raise InvalidReport('Frontend source/artifact scope is incomplete')
    return rows

def frontend_reference(workspace,out,*,rows=None):
    pin=PIN['frontend_reference'];root=workspace/pin['root']
    if rows is None:rows=frontend_inventory(workspace)
    for row in rows:
        rel=row['path'].removeprefix('frontend/');path=root/rel
        if path.is_symlink() or not path.is_file() or sha(path.read_bytes())!=row['sha256']:raise InvalidReport('Frozen frontend input changed/missing')
    save(out/'frontend-reference.json',{'root':str(root),'manifest_sha256':pin['sha256'],'files':rows,'scope':pin['scope']})
    return root,rows
def copy_file(source,target):
    target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists():raise InvalidReport('Isolated input already exists')
    target.write_bytes(source.read_bytes())
FRONTEND_WORKSPACE_ROOTS = ('apps', 'packages')


def verify_workspace_layout(frontend, manifests):
    patterns = json.loads((frontend/'package.json').read_bytes()).get('workspaces')
    expected_patterns = [name + '/*' for name in FRONTEND_WORKSPACE_ROOTS]
    if not isinstance(patterns, list) or len(patterns) != len(expected_patterns) or any(p not in patterns for p in expected_patterns):
        raise InvalidReport('Unreviewed npm workspace patterns')
    expected = {Path(name).parent.relative_to('frontend').as_posix()
                for name in manifests if name.endswith('/package.json') and name != 'frontend/package.json'}
    actual = set()
    for root in FRONTEND_WORKSPACE_ROOTS:
        directory = frontend/root
        if directory.is_symlink():
            raise InvalidReport('Linked npm workspace directory')
        if directory.is_dir():
            for child in directory.iterdir():
                if child.is_symlink():
                    raise InvalidReport('Linked npm workspace member')
                package = child/'package.json'
                if child.is_dir() and (package.is_file() or package.is_symlink()):
                    actual.add(root + '/' + child.name)
    if actual != expected:
        raise InvalidReport('Unreviewed npm workspace package layout')
    lock = json.loads((frontend/'package-lock.json').read_bytes())
    for package in lock.get('packages', {}).values():
        if package.get('link') and package.get('resolved') not in expected:
            raise InvalidReport('Unreviewed npm lock workspace link')


def current_dependency_inputs(workspace, out):
    """Authenticate the inputs used by both installers and record the historical comparison separately."""
    inventory = frontend_inventory(workspace)
    historical = {row['path']: row['sha256'] for row in inventory
                  if row['path'].endswith('/package.json') or row['path'] in ('frontend/.npmrc', 'frontend/package-lock.json')}
    try:
        frontend_reference(workspace, out, rows=inventory)
        frozen_verified = True
    except (InvalidReport, OSError):
        frozen_verified = False

    # npm gives a root shrinkwrap precedence over package-lock.json. Reject even
    # an untracked file or dangling symlink before staging the reviewed lock.
    shrinkwrap = workspace / 'frontend/npm-shrinkwrap.json'
    if shrinkwrap.exists() or shrinkwrap.is_symlink():
        raise InvalidReport('npm shrinkwrap overrides the reviewed package lock')
    backend = {'application/composer.json', 'application/composer.lock'}
    git = require_tool('git')
    code, raw, _ = run_command([git, 'rev-parse', '--verify', 'HEAD^{commit}'], workspace, out, 'current-dependency-commit')
    if code != 0 or not re.fullmatch(rb'(?:[0-9a-f]{40}|[0-9a-f]{64})', raw.strip()):
        raise InvalidReport('Current dependency inputs require an identifiable commit')
    revision = raw.strip().decode('ascii')
    code, raw, _ = run_command([git, 'ls-tree', '-rz', revision, '--', *sorted(backend), 'frontend'],
                               workspace, out, 'current-dependency-tree', private=True)
    if code != 0:
        raise InvalidReport('Current dependency tree is unavailable')
    tracked = {}
    for entry in raw.split(b'\0'):
        if not entry:
            continue
        meta, filename = entry.split(b'\t', 1)
        name = filename.decode()
        mode, kind, oid = meta.split()
        parts = name.split('/')
        if (len(parts) in (2, 3) and parts[0] == 'frontend' and parts[1] in FRONTEND_WORKSPACE_ROOTS
                and mode in (b'120000', b'160000')):
            raise InvalidReport('Linked or submodule npm workspace member in commit')
        if name in backend or name.endswith(('/package.json', '/package-lock.json', '/npm-shrinkwrap.json', '/.npmrc')):
            if mode not in (b'100644', b'100755') or kind != b'blob':
                raise InvalidReport('Non-regular dependency input in commit')
            tracked[name] = oid.decode('ascii')
    if set(tracked) != backend | set(historical):
        raise InvalidReport('Current workspace inventory differs from the reviewed package layout')
    current = []
    changed = []
    for index, (name, oid) in enumerate(sorted(tracked.items())):
        path = workspace / name
        if path.resolve() != path or not path.is_file():
            raise InvalidReport('Current dependency input is missing or not a regular file')
        code, blob, _ = run_command([git, 'cat-file', 'blob', oid], workspace, out,
                                    f'current-dependency-blob-{index}', private=True)
        if code != 0 or blob != path.read_bytes():
            raise InvalidReport('Current dependency input differs from its committed blob')
        identity = sha(blob)
        if name in historical and historical[name] != identity:
            changed.append(name)
        current.append({'path': name, 'bytes': len(blob), 'sha256': identity, 'git_blob': oid})
    verify_workspace_layout(workspace/'frontend', historical)
    if 'frontend/.npmrc' in changed:
        raise InvalidReport('npm policy differs from the pinned configuration')
    comparison = {'name': 'frozen-frontend-comparison', 'snapshot_verified': frozen_verified,
                  'status': 'COMMAND_PASSED' if frozen_verified and not changed else 'FAIL',
                  'changed_dependency_paths': changed, 'current_revision': revision,
                  'historical_manifest_sha256': PIN['frontend_reference']['sha256']}
    save(out/'frozen-dependency-comparison.json', comparison)
    return current, comparison


def dependency_audit(workspace,out):
    rows=[];commands=tools(out);inputs,comparison=current_dependency_inputs(workspace,out)
    backend=out/'install/backend';frontend=out/'install/frontend';backend.mkdir(parents=True);frontend.mkdir(parents=True)
    for row in inputs:
        source=workspace/row['path']
        target=backend/source.name if row['path'].startswith('application/') else frontend/row['path'].removeprefix('frontend/')
        copy_file(source,target)
        if sha(target.read_bytes()) != row['sha256']:
            raise InvalidReport('Committed input changed during isolated staging')
    package=json.loads((backend/'composer.json').read_bytes());lock=json.loads((backend/'composer.lock').read_bytes())
    if package.get('repositories') or package.get('config',{}).get('audit') or not lock.get('packages'):
        raise InvalidReport('Unreviewed Composer repository/audit policy or empty lock')
    verify_workspace_layout(frontend, [row['path'] for row in inputs])
    npm_lock=json.loads((frontend/'package-lock.json').read_bytes())
    if npm_lock.get('lockfileVersion')!=3 or len(npm_lock.get('packages',{}))<2:raise InvalidReport('Missing supported nonempty npm lock')
    save(out/'dependency-inputs.json',inputs)
    for config in ('npm-userconfig','npm-globalconfig'):(out/config).write_bytes(b'')
    npm=[*commands['npm'],'--userconfig',str(out/'npm-userconfig'),'--globalconfig',str(out/'npm-globalconfig'),
        '--registry=https://registry.npmjs.org','--cache',str(out/'npm-cache'),'--ignore-scripts=true']
    composer=[*commands['composer'],'--no-plugins','--no-scripts','--no-interaction']
    actions=[
      ('composer-lock-validation',[*composer,'validate','--check-lock','--no-check-publish'],backend),
      ('composer-install',[*composer,'install','--prefer-dist','--no-progress','--no-autoloader'],backend),
      ('npm-ci',[*npm,'ci','--include=dev','--include=optional','--include=peer','--audit=false','--fund=false'],frontend)]
    for name,argv,cwd in actions:
        code,_,_=run_command(argv,cwd,out,name)
        rows.append({'name':name,'status':'COMMAND_PASSED' if code==0 else 'FAIL','exit_code':code,
            'scope':'Actual isolated install/lock validation; lifecycle scripts disabled; no live workspace install or lock mutation'})
    for name,argv,cwd,parse in [
      ('composer-audit',[*composer,'--no-cache','audit','--locked','--format=json','--abandoned=fail'],backend,composer_result),
      ('npm-audit',[*npm,'audit','--package-lock-only','--include=dev','--include=optional','--include=peer','--json','--audit-level=low'],frontend,npm_result)]:
        code,raw,_=run_command(argv,cwd,out,name)
        try:result=parse(json.loads(raw),code)
        except (ValueError,TypeError,KeyError) as error:result={'status':'FAIL','reason':'Missing/incomplete/malformed advisory result or infrastructure failure','error_type':type(error).__name__}
        save(out/(name+'.result.json'),result);rows.append({'name':name,**result})
    for row in inputs:
        current=workspace/row['path']
        isolated=backend/current.name if row['path'].startswith('application/') else frontend/row['path'].removeprefix('frontend/')
        if sha(current.read_bytes())!=row['sha256'] or sha(isolated.read_bytes())!=row['sha256']:
            rows.append({'name':'lock-preservation','status':'FAIL','reason':'Source or isolated lock/manifest changed'})
    save(out/'install-provenance.json',{'input_hashes':inputs,'commands':rows[:3],
        'limit':'Actual script-disabled isolated installer outcomes. Not signed build/remote provenance; installed dependency payloads remain outside source snapshots.'})
    rows.append(dependency_negative_control(npm,out))
    save(out/'current-dependency-result.json', {'revision': comparison['current_revision'],
         'status': aggregate(rows), 'results': rows,
         'scope': 'Current locked installs, audits and advisory enforcement. The frozen comparison is separately mandatory.'})
    rows.append(comparison)
    return rows

def gitleaks_tool(workspace,out):
    _, relative, _, expected = scanner_profile(PIN['gitleaks'])
    path=workspace/relative
    if not path.is_file():raise InvalidReport('Pinned scanner executable unavailable for this runtime profile')
    if sha(path.read_bytes())!=expected:raise InvalidReport('Scanner identity differs')
    code,raw,_=run_command([str(path),'version'],out,out,'gitleaks-version')
    if code!=0 or raw.decode().strip()!=PIN['gitleaks']['version']:raise InvalidReport('Scanner version differs')
    return path
def checked_ignore_state(out,roots):
    # Gitleaks8.30.1 loads source/.gitleaksignore in addition to the explicit flag.
    # stdin uses the process cwd. Reject every native load location, without
    # reading, changing, deleting or trusting the unauthorized file's contents.
    for root in set(roots):
        native=root/'.gitleaksignore'
        try:native.lstat()
        except FileNotFoundError:pass
        else:raise InvalidReport('Unauthorized target-local ignore entry')
    ignore=out/'empty.gitleaksignore'
    try:info=ignore.lstat()
    except FileNotFoundError:
        with ignore.open('xb'):pass
        info=ignore.lstat()
    if not stat.S_ISREG(info.st_mode) or ignore.read_bytes()!=b'':
        raise InvalidReport('Controlled ignore input is not an empty regular file')
    return ignore

def guarded_secret_command(executable,arguments,cwd,roots,out,label,input_bytes=None):
    result={'status':'FAIL','reason':'Unauthorized/unavailable ignore state; scanner not started','scanner_started':False}
    try:
        ignore=checked_ignore_state(out,roots)
        argv=[str(executable),*arguments,'--config',str(HERE/'gitleaks.toml'),'--gitleaks-ignore-path',str(ignore),
            '--ignore-gitleaks-allow','--redact=100','--no-banner','--no-color','--log-level=error',
            '--max-decode-depth=5','--exit-code=20','--report-format=json','--report-path=-','--timeout=120']
        code,raw,_=run_command(argv,cwd,out,label,private=True,timeout=150,input_bytes=input_bytes)
        stream=sha(input_bytes) if arguments==['stdin'] and input_bytes is not None else None
        try:result={**gitleaks_result(json.loads(raw),code,stdin_sha256=stream),'scanner_started':True,'scanner_exit_code':code}
        except (ValueError,TypeError,KeyError) as error:
            result={'status':'FAIL','reason':'Secret scanner failure or invalid/incomplete report','error_type':type(error).__name__,'scanner_started':True,'scanner_exit_code':code}
        checked_ignore_state(out,roots)
    except (OSError,InvalidReport):
        result.update(status='FAIL',reason='Unauthorized/unavailable ignore state; no clean scan',ignore_policy_failed=True)
    save(out/(label+'.result.json'),result)
    return result

def scan_target(executable,target,out,label):
    if target.is_symlink():
        result={'status':'FAIL','reason':'Unreviewed symlink scan target','scanner_started':False}
        save(out/(label+'.result.json'),result)
    else:
        roots=[target if target.is_dir() else target.parent,target.parent]
        result=guarded_secret_command(executable,['dir',str(target)],target.parent,roots,out,label)
    return {'name':label,**result}

def scan_git_scopes(workspace,out,executable,diff_base):
    try:checked_ignore_state(out,[workspace])
    except (OSError,InvalidReport):
        return [{'name':name,'status':'FAIL','reason':'Unauthorized/unavailable repository ignore state; no clean scan','scanner_started':False,'ignore_policy_failed':True} for name in ('repository-history','diff')]
    git=shutil.which('git')
    if not git:return [{'name':name,'status':'BLOCKED','reason':'Git unavailable'} for name in ('repository-history','diff')]
    code,raw,_=run_command([git,'rev-parse','--verify','HEAD'],workspace,out,'git-head')
    if code!=0:return [{'name':name,'status':'BLOCKED','reason':'Unborn/unavailable Git HEAD; no history/diff scan','lookup_exit':code} for name in ('repository-history','diff')]
    head=raw.decode().strip()
    # Read only path metadata before allowing a repository-wide scan. Rejected
    # task inputs must never enter a scanner just because a future Git tree exists.
    code,paths,_=run_command([git,'log','--all','--format=','--no-renames','--name-only','-z'],workspace,out,'git-history-paths',private=True)
    forbidden=('interactive-demo/','work/lalapay-demo.tar.gz')
    rows=[]
    if code!=0 or any(line.lstrip('\n').replace('\\','/').lower().startswith(forbidden) for line in paths.decode('utf-8',errors='strict').split('\0')):
        rows.append({'name':'repository-history','status':'BLOCKED','reason':'Repository scope is unavailable or includes explicitly rejected inputs'})
    else:
        result=guarded_secret_command(executable,['git',str(workspace),'--log-opts=--all'],workspace,[workspace],out,'repository-history')
        rows.append({'name':'repository-history','head':head,**result});save(out/'repository-history.result.json',result)
    if not diff_base or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}',diff_base):
        rows.append({'name':'diff','status':'BLOCKED','reason':'Exact existing diff-base commit identity has not been supplied'});return rows
    code,base_raw,_=run_command([git,'rev-parse','--verify',diff_base+'^{commit}'],workspace,out,'git-diff-base')
    if code!=0 or base_raw.decode().strip()!=diff_base:
        rows.append({'name':'diff','status':'BLOCKED','reason':'Provided diff-base commit is unavailable'});return rows
    code,paths,_=run_command([git,'diff','--no-ext-diff','--no-textconv','--no-renames','--name-only','-z',diff_base,'--'],workspace,out,'git-diff-paths',private=True)
    if code!=0 or any(path.replace('\\','/').lower().startswith(forbidden) for path in paths.decode('utf-8',errors='strict').split('\0')):
        rows.append({'name':'diff','status':'BLOCKED','reason':'Diff scope is unavailable or includes explicitly rejected inputs'});return rows
    code,patch,_=run_command([git,'diff','--no-ext-diff','--no-textconv','--no-renames',diff_base,'--'],workspace,out,'git-diff-input',private=True)
    if code!=0:rows.append({'name':'diff','status':'FAIL','reason':'Actual Git diff generation failed'});return rows
    try:checked_ignore_state(out,[workspace])
    except (OSError,InvalidReport):
        rows.append({'name':'diff','status':'FAIL','reason':'Unauthorized/unavailable diff ignore state; no clean scan','scanner_started':False,'ignore_policy_failed':True});return rows
    if not patch:
        rows.append({'name':'diff','status':'COMMAND_PASSED','scope':'Verified successful explicit-base comparison has zero changed bytes; not a missing diff','base':diff_base,'head':head});return rows
    result=guarded_secret_command(executable,['stdin'],workspace,[workspace],out,'diff-scan',input_bytes=patch)
    result.update({'base':diff_base,'head':head,'location_basis':'stdin/stream line in exact hashed Git diff, not asserted original source-file line'})
    save(out/'diff.result.json',result);rows.append({'name':'diff',**result});return rows

def expected_secret_detection(result,rule_id='github-pat'):
    findings=result.get('findings')
    return (result.get('status')=='FAIL' and result.get('scanner_started') is True and result.get('scanner_exit_code')==20
        and not result.get('ignore_policy_failed') and isinstance(findings,list) and len(findings)>0
        and result.get('finding_count')==len(findings) and any(isinstance(r,dict) and r.get('rule_id')==rule_id for r in findings))

def secret_negative_control(workspace,out,executable):
    control=out/'synthetic-secret-control';control.mkdir()
    source=workspace/'application/docs/governance/secret-contract-source-pins.json'
    copy=control/'secret-contract-source-pins.json';copy.write_bytes(source.read_bytes())
    clean=scan_target(executable,copy,out,'public-pin-positive-control')
    # Never-issued deterministic data generated only in the isolated test input.
    seed='gh'+'p_'+hashlib.sha256(b'LalaPay unmistakably synthetic scanner enforcement control').hexdigest()[:36]
    document=json.loads(copy.read_bytes());document['SYNTHETIC_NEVER_ISSUED_NEGATIVE_CONTROL']=seed
    copy.write_text(json.dumps(document,indent=2)+'\n',encoding='utf-8')
    denied=scan_target(executable,control,out,'synthetic-secret-negative-control')
    enforced=clean['status']=='COMMAND_PASSED' and expected_secret_detection(denied)
    # Use the real native fingerprint only within isolated synthetic input, never
    # in reports. This catches native source/.gitleaksignore loading regressions.
    native_args=json.loads((out/'synthetic-secret-negative-control.command.json').read_bytes())['argv']
    code,raw,_=run_command(native_args,control.parent,out,'synthetic-native-fingerprint',private=True,timeout=150)
    findings=json.loads(raw)
    if code!=20 or not isinstance(findings,list) or not findings or any(not isinstance(r.get('Fingerprint'),str) or not r['Fingerprint'] for r in findings):
        raise InvalidReport('Missing real synthetic native fingerprints')
    native_ignore=control/'.gitleaksignore';native_ignore.write_text('\n'.join(r['Fingerprint'] for r in findings)+'\n',encoding='utf-8')
    ignore_hash=sha(native_ignore.read_bytes());source_hash=sha(copy.read_bytes())
    ignored=scan_target(executable,control,out,'synthetic-local-ignore-negative-control')
    enforced=enforced and ignored['status']=='FAIL' and ignored.get('ignore_policy_failed') is True and ignored.get('scanner_started') is False
    enforced=enforced and sha(native_ignore.read_bytes())==ignore_hash and sha(copy.read_bytes())==source_hash
    # The exact real scanner negative result must also poison an otherwise-passing aggregate.
    enforced=enforced and aggregate([{'status':'COMMAND_PASSED'},denied])=='FAIL' and aggregate([{'status':'COMMAND_PASSED'},ignored])=='FAIL'
    record={'name':'seeded-secret-enforcement','status':'COMMAND_PASSED' if enforced else 'FAIL',
        'scope':'Isolated never-issued fixture; expected scanner FAIL is preserved and must block an aggregate. Not a source finding.',
        'positive':clean,'expected_negative':denied,'unauthorized_ignore_negative':ignored,'unauthorized_ignore_sha256':ignore_hash,
        'synthetic_inputs_preserved':True,'seed_value_retained_in_reports':False,'input_sha256':sha(copy.read_bytes())}
    if seed in json.dumps(record):raise InvalidReport('Unsafe secret-control reporting')
    save(out/'seeded-secret-enforcement.json',record);return record

def dependency_negative_control(npm,out):
    control=out/'synthetic-advisory-control';control.mkdir()
    (control/'package.json').write_text(json.dumps({'name':'lalapay-synthetic-advisory-negative-control','version':'0.0.0','private':True})+'\n',encoding='utf-8')
    code,_,_=run_command([*npm,'install','--package-lock-only','--ignore-scripts=true','--audit=false','--fund=false','--save-exact','lodash@4.17.20'],control,out,'synthetic-advisory-lock')
    if code!=0:return {'name':'seeded-dependency-enforcement','status':'FAIL','reason':'Could not prepare the explicit isolated old-dependency lock fixture'}
    before=sha((control/'package-lock.json').read_bytes())
    code,raw,_=run_command([*npm,'audit','--package-lock-only','--json','--audit-level=low'],control,out,'synthetic-advisory-negative-control')
    try:denied=npm_result(json.loads(raw),code)
    except (ValueError,TypeError,KeyError):denied={'status':'FAIL','reason':'No valid scanner finding was obtained'}
    enforced=denied['status']=='FAIL' and denied.get('counts',{}).get('total',0)>0 and aggregate([{'status':'COMMAND_PASSED'},denied])=='FAIL'
    if before!=sha((control/'package-lock.json').read_bytes()):enforced=False
    record={'name':'seeded-dependency-enforcement','status':'COMMAND_PASSED' if enforced else 'FAIL',
        'scope':'Actual npm advisory scan of deliberately old public lodash in an isolated generated lock. No payload install/script execution; not application advisory data.',
        'lock_sha256':before,'expected_negative':denied}
    save(out/'seeded-dependency-enforcement.json',record);return record
def source_partitions(app):
    excluded={'vendor','storage','.phpstan-cache','.phpunit.cache','.git','node_modules','__pycache__'}
    result=[]
    for path in sorted(app.iterdir()):
        if path.name in excluded:continue
        if path.is_symlink():raise InvalidReport('Source symlink requires an explicit reviewed scope')
        if path.name=='bootstrap':result.extend(p for p in sorted(path.iterdir()) if p.name!='cache')
        else:result.append(path)
    if not result:raise InvalidReport('Empty source scan scope')
    return result
def files_in(target):
    if target.is_file():return [target]
    result=[]
    for directory,children,files in os.walk(target,followlinks=False):
        for name in children+files:
            if (Path(directory)/name).is_symlink():raise InvalidReport('Unreviewed symlink in scan input')
        result.extend(Path(directory)/name for name in files)
    return sorted(result)
def scan_backend_candidate(workspace, out, executable):
    """Only the archive made by this invocation can enter the artifact scan."""
    profile = PIN['backend_candidate']
    cache = workspace/'work/scans/tools/backend-dist'
    provenance = cache/'provenance.json'
    release = {'status': 'BLOCKED', 'reason': 'Intended release and signed build provenance unavailable'}
    local = {'status': 'BLOCKED', 'scanner_started': False,
             'reason': 'Pinned offline backend build inputs unavailable'}
    directory = out/'backend-candidate'
    directory.mkdir(mode=0o700)
    try:
        if provenance.resolve() != provenance:
            raise InvalidReport('Linked build input')
        if provenance.exists():
            if not provenance.is_file() or sha(provenance.read_bytes()) != profile['distribution_provenance_sha256']:
                raise InvalidReport('Distribution provenance mismatch')
            code, raw, _ = run_command([require_tool('git'), 'rev-parse', '--verify', 'HEAD^{commit}'],
                                       workspace, out, 'backend-candidate-revision')
            if code != 0 or not re.fullmatch(rb'[0-9a-f]{40}', raw.strip()):
                raise InvalidReport('Unavailable backend revision')
            revision = raw.strip().decode('ascii')
            code, tree, _ = run_command([require_tool('git'), 'rev-parse', revision + ':application'],
                                        workspace, out, 'backend-candidate-tree')
            if code != 0 or not re.fullmatch(rb'[0-9a-f]{40}', tree.strip()):
                raise InvalidReport('Unavailable Git application tree')
            code, lock, _ = run_command([require_tool('git'), 'cat-file', 'blob', revision + ':application/composer.lock'],
                                        workspace, out, 'backend-candidate-lock', private=True)
            if code != 0:
                raise InvalidReport('Unavailable Git production lock')
            build = directory/'build'
            command = [sys.executable, '-B', str(HERE.parent/'ci/build_backend_candidate.py'),
                       '--repo', str(workspace), '--revision', revision, '--image', profile['image'],
                       '--composer-cache', str(cache), '--dist-provenance', str(provenance),
                       '--dist-provenance-sha256', profile['distribution_provenance_sha256'],
                       '--output', str(build)]
            code, _, _ = run_command(command, workspace, out, 'backend-candidate-build', private=True, timeout=600)
            if code != 0:
                raise InvalidReport('Canonical offline build failed')
            identity = json.loads((build/'artifact.json').read_bytes())
            artifact = build/'backend-runtime.tar.gz'
            if (identity['revision'] != revision or identity['provenance'] != 'LOCAL_UNSIGNED'
                    or identity['artifact'] != artifact.name or identity['image'] != profile['image']
                    or identity['distribution_provenance_sha256'] != profile['distribution_provenance_sha256']
                    or identity['application_tree'] != tree.strip().decode('ascii')
                    or identity['composer_lock_sha256'] != sha(lock)
                    or identity['production_packages'] <= 0):
                raise InvalidReport('Invalid backend build identity')
            with TemporaryDirectory(dir=directory) as temp, artifact.open('rb') as stream:
                if hashlib.file_digest(stream, 'sha256').hexdigest() != identity['artifact_sha256']:
                    raise InvalidReport('Backend archive differs from canonical build')
                stream.seek(0)
                with tarfile.open(fileobj=stream, mode='r:gz') as archive:
                    members = archive.getmembers()
                    if any(not (m.isdir() or m.isfile()) or not m.name or PurePosixPath(m.name).is_absolute()
                           or '..' in PurePosixPath(m.name).parts or '\\' in m.name for m in members):
                        raise InvalidReport('Unexpected archive member')
                    archive.extractall(temp, members=members, filter='data')
                target = Path(temp)
                if not (target/'vendor/composer/installed.json').is_file() or sha((target/'composer.lock').read_bytes()) != identity['composer_lock_sha256']:
                    raise InvalidReport('Incomplete locked backend archive')
                local = scan_target(executable, target, out, 'backend-local-candidate')
                local['build'] = identity
                local['regular_files'] = sum(m.isfile() for m in members)
            code, head, _ = run_command([require_tool('git'), 'rev-parse', '--verify', 'HEAD^{commit}'],
                                        workspace, out, 'backend-candidate-final-revision')
            if code != 0 or head.strip() != revision.encode('ascii'):
                local.update(status='FAIL', reason='Workspace HEAD changed during candidate verification')
    except (OSError, ValueError, KeyError, TypeError, tarfile.TarError) as error:
        local = {'status': 'FAIL', 'scanner_started': False,
                 'reason': 'Offline build or archive verification failed', 'error_type': type(error).__name__}
    result = {'name': 'backend-built-artifact', 'status': aggregate([local, release]),
              'local_candidate': local, 'intended_release': release}
    save(out/'backend-built-artifact.result.json', result)
    return result

def scan_frontend_candidate(workspace, out, executable):
    tools_dir = workspace/'work/scans/tools/frontend-build'
    release = {'status': 'BLOCKED', 'reason': 'Intended frontend release and signed build provenance unavailable'}
    local = {'status': 'BLOCKED', 'reason': 'Pinned offline Node distribution and npm cache required', 'apps': []}

    def command(label, argv, stdin=None):
        code, raw, _ = run_command(argv, workspace, out, 'frontend-candidate-' + label,
                                   input_bytes=stdin, private=True, timeout=600)
        if label == 'offline-build':
            # Only the fixed wrapper may emit rows. Never retain arbitrary output from build scripts.
            steps = []
            for line in raw.splitlines():
                match = re.fullmatch(rb'(npm-ci|agent-portal|backoffice|saas-admin|iframe-checkout) (\d+) ([0-9a-f]{64})', line)
                if match:
                    name, exit_code, log_hash = match.groups()
                    steps.append({'name': name.decode('ascii'), 'exit_code': int(exit_code),
                                  'log_sha256': log_hash.decode('ascii')})
            save(out/'frontend-candidate-steps.json', steps)
        if code != 0:
            raise InvalidReport('Candidate command failed: ' + label)
        return raw

    try:
        if tools_dir.resolve() != tools_dir or (tools_dir/frontend_candidate.NODE_ARCHIVE).is_symlink() or (tools_dir/'npm-cache').is_symlink():
            raise InvalidReport('Linked frontend tool input')
        if sys.platform.startswith('linux') and (tools_dir/frontend_candidate.NODE_ARCHIVE).exists() and (tools_dir/'npm-cache').exists():
            with TemporaryDirectory(dir=out) as tmp:
                front, identity = frontend_candidate.build(workspace, Path(tmp), tools_dir, PIN, command,
                                                          verify_workspace_layout)
                local['build'] = identity
                for app in frontend_candidate.APPS:
                    label = 'frontend-local-' + app
                    dist = front/'apps'/app/'dist'
                    try:
                        files = frontend_candidate.artifact_files(dist)
                        scan = scan_target(executable, dist, out, label)
                        scan['files'] = files
                        scan['files_sha256'] = sha(json.dumps(files, sort_keys=True, separators=(',', ':')).encode())
                        if frontend_candidate.artifact_files(dist) != files:
                            scan.update(status='FAIL', reason='Built files changed during scan')
                    except (OSError, ValueError, KeyError, TypeError):
                        scan = {'name': label, 'status': 'FAIL', 'reason': 'Incomplete or unscannable current build'}
                    local['apps'].append(scan)
                head = command('final-revision', ['git', '--no-replace-objects', 'rev-parse', '--verify', 'HEAD^{commit}'])
                if head.strip().decode('ascii') != identity['revision']:
                    raise InvalidReport('Workspace revision changed during candidate verification')
                local['status'] = aggregate(local['apps'])
                del local['reason']
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        local.update(status='FAIL', reason=str(error) if isinstance(error, InvalidReport)
                     else 'Frontend build or artifact verification failed', error_type=type(error).__name__)
    result = {'name': 'current-frontend-build', 'status': aggregate([local, release]),
              'local_candidate': local, 'intended_release': release}
    save(out/'current-frontend-build.result.json', result)
    return result


def secret_scan(workspace,out,diff_base=None):
    executable=gitleaks_tool(workspace,out)
    rows=[]
    targets=source_partitions(workspace/'application')
    try:
        front,_=frontend_reference(workspace,out)
    except (InvalidReport, OSError):
        front=None
        rows.append({'name':'frozen-frontend-reference','status':'FAIL',
                     'reason':'Required frozen frontend manifest or bytes unavailable or inconsistent'})
    else:
        targets.append(front)
    ci=workspace/'.github'
    if ci.is_dir():targets.append(ci)
    else:rows.append({'name':'ci-source','status':'BLOCKED','reason':'Required CI source scope absent'})
    before=[]
    for index,target in enumerate(targets):
        files=files_in(target)
        if not files: # Keep empty scaffold directories visible, never count them as a clean scan.
            rows.append({'name':'empty-source-partition-'+str(index),'status':'BLOCKED','reason':'Empty required source partition'});continue
        before.extend(item(p,workspace) for p in files)
        rows.append(scan_target(executable,target,out,'source-'+str(index)))
    for index,name in enumerate(('agent-portal','backoffice','saas-admin','iframe-checkout')):
        target=front/'apps'/name/'dist' if front is not None else None
        if target is None or not (target/'index.html').is_file():rows.append({'name':'artifact-'+str(index),'status':'BLOCKED','reason':'Required frontend artifact absent'});continue
        rows.append(scan_target(executable,target,out,'artifact-'+str(index)))
    rows.extend(scan_git_scopes(workspace,out,executable,diff_base))
    rows += [scan_frontend_candidate(workspace,out,executable), scan_backend_candidate(workspace,out,executable)]
    for row in before:
        path=workspace/row['path']
        if not path.is_file() or sha(path.read_bytes())!=row['sha256']:rows.append({'name':'source-preservation','status':'FAIL','reason':'Scanned input changed during execution'});break
    save(out/'secret-inputs.json',{'files':before,'excluded_application_roots':['vendor','storage','.phpstan-cache','.phpunit.cache','.git','node_modules','bootstrap/cache'],
        'scope':'Backend source partitions including environment files if present; identified frozen frontend source/dist; CI files. This manifest covers source inputs. Current local builds and separate release holds are recorded in current-frontend-build.result.json and backend-built-artifact.result.json.'})
    rows.append(secret_negative_control(workspace,out,executable))
    return rows

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lane',choices=['dependency_audit','secret_scan']);parser.add_argument('--workspace-root',type=Path,required=True)
    parser.add_argument('--evidence-root',type=Path,required=True);parser.add_argument('--diff-base');args=parser.parse_args()
    workspace=args.workspace_root.resolve(strict=True);base=args.evidence_root.resolve()
    if not (base.is_relative_to(workspace/'evidence') or base.is_relative_to(workspace/'work/scans')):
        parser.error('Evidence must be inside this workspace evidence or work/scans directory')
    out=base/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+args.lane+'-'+uuid.uuid4().hex[:6]);out.mkdir(parents=True)
    try:rows=dependency_audit(workspace,out) if args.lane=='dependency_audit' else secret_scan(workspace,out,args.diff_base)
    except (InvalidReport,OSError,ValueError,KeyError,TypeError) as error:
        rows=[{'name':'required-input-or-tool','status':'FAIL','reason':'Required input/tool/profile unavailable or invalid; no clean scan','error_type':type(error).__name__}]
    status=aggregate(rows);save(out/'run.json',{'lane':args.lane,'status':status,'results':rows,'acceptance':'NOT_GRANTED'})
    print(json.dumps({'lane':args.lane,'status':status,'report':str(out/'run.json')}))
    return 0 if status=='COMMAND_PASSED' else (2 if status=='BLOCKED' else 1)
if __name__=='__main__':sys.exit(main())
