"""Reconcile exact application/source/command inputs and sealed r44 before any live append."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'work/application-errors'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def row(path): return {'path':path.relative_to(ROOT).as_posix(), 'bytes':path.stat().st_size, 'sha256':sha(path)}
def read(path): return json.loads(path.read_bytes())
def write(name, data):
    path=OUT/name
    assert not path.exists(), name
    path.write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8')

checks = {
 'supervision/reviews/S1B/r44/S1B-REV-044.md':'91e369d1f2bf19667e5a8d9f7bdf2c7d3cacead1b2f06b35a777654e7a265657',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T1935.json':'af2ea55c8b17cbb03226db2843132f2fdd055fc8efe56894d44135fa796b4c3b',
 'supervision/reviews/S1B/r44/REVIEW-EVIDENCE-SHA256.json':'040a1c4713ad5d63045f00d59a927177c4222ee736f6ec53599e39415dcf276c',
 'supervision/requests/S1A/S1A-REQ-044/files-manifest.json':'92b7f9990f6875df1a97cd00a68aa90551d1e29da3ba63a0d4da7f8d511928c0',
 'work/FOUNDATION-EXIT-ASSESSMENT.md':'bd4555d857abbb246c16bdfb6861a345b834c66f7d0670dc58542e197e291be6',
}
for name, expected in checks.items(): assert sha(ROOT/name)==expected, name
breview=ROOT/'supervision/reviews/S1B/r44'
evidence=read(breview/'REVIEW-EVIDENCE-SHA256.json')['files']
for item in evidence:
    path=breview/item['path']
    assert path.stat().st_size==item['bytes'] and sha(path)==item['sha256'], str(path)
base=ROOT/'supervision/requests/S1A/S1A-REQ-044'
frozen=read(base/'files-manifest.json')['files']; copies=0
for item in frozen:
    name=item['path']
    assert sha(base/name)==item['sha256'] and sha(ROOT/name)==item['sha256'], name
    if name.startswith(('candidate-fixture/', 'candidate-documentation-3.0.0-r3/')):
        assert sha(breview/name)==item['sha256'], name
        copies+=1
assert len(evidence)==27 and len(frozen)==280 and copies==240
live=read(ROOT/'evidence/e0/resumed/watchdog044-freeze-verification.json')['live']
for item in live:
    path=ROOT/item['path']
    assert sha(path)==item['after_sha256'] and path.stat().st_size==item['after_bytes'], str(path)
    assert b'E0-CHG-A57' not in path.read_bytes(), str(path)
write('R44-PREAPPEND-RECONCILIATION.json', {'at_utc':datetime.now(timezone.utc).isoformat(),
 'checks':checks, 'sealed_evidence_verified':27, 'frozen_and_current_verified':280,
 'current_and_B_code_source_verified':240, 'live_before':[row(ROOT/x['path']) for x in live],
 'disposition':'B and lead accepted no-effect watchdog journal preparation only; no new finding; WDG042-F01 remains closed',
 'closure_append':'Pending E0-CHG-A57 combined closure/application freeze; this script does not append live records'})

baseline=ROOT/'implementation-playbook-1.0.1'
catalog={x['path']:x for x in csv.DictReader((baseline/'PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
owners=['00-README-DOCUMENTATION-INDEX.md','api/01-API-ARCHITECTURE.md','api/09-ERROR-CATALOG.md',
 'backend/03-DOMAIN-SERVICES-AND-COMMANDS.md','backend/10-ERROR-HANDLING.md','infrastructure/08-OBSERVABILITY.md',
 'spec/ERRATA-V4.4.md','spec/agent_payment_platform_authoritative_v4_4_Final.md']
sources=[baseline/'reference/baseline-2.1.0/docs-engineering'/name for name in owners]
sources += [baseline/'engineering/E00/E0.05/README.md']
for path in sources:
    relative=path.relative_to(baseline).as_posix()
    assert sha(path)==catalog[relative]['sha256'], relative
framework=[ROOT/'application/vendor'/p for p in [
 'laravel/framework/src/Illuminate/Foundation/Exceptions/Handler.php',
 'laravel/framework/src/Illuminate/Foundation/Configuration/ApplicationBuilder.php',
 'laravel/framework/src/Illuminate/Foundation/Configuration/Exceptions.php',
 'laravel/framework/src/Illuminate/Routing/Route.php','laravel/framework/src/Illuminate/Routing/Pipeline.php',
 'laravel/framework/src/Illuminate/Log/LogManager.php','laravel/framework/src/Illuminate/Log/Logger.php',
 'monolog/monolog/src/Monolog/LogRecord.php','monolog/monolog/src/Monolog/Formatter/FormatterInterface.php']]
for path in framework:
    target=OUT/'framework-source'/path.relative_to(ROOT/'application/vendor')
    target.parent.mkdir(parents=True, exist_ok=True); target.write_bytes(path.read_bytes())

excluded={'vendor','node_modules','storage','cache','.phpunit.cache','.phpstan-cache','.git','__pycache__'}
application=[p for p in (ROOT/'application').rglob('*') if p.is_file()
    and not excluded.intersection(p.relative_to(ROOT/'application').parts)
    and not p.name.startswith('.env') and p.suffix not in {'.pyc','.log'}]
snapshots={folder.name:{x['path']:x for x in read(folder/'MANIFEST.json')}
    for folder in OUT.iterdir() if folder.is_dir() and (folder/'MANIFEST.json').is_file()}
commands=[]; supplement={}
for path in sorted((ROOT/'evidence/e0/resumed/commands').glob('*application-errors*.json')):
    record=read(path); label=path.stem.split('-application-errors-',1)[1].rsplit('-',1)[0]
    if label=='initial': snapshot='initial'
    elif label=='binding-fix': snapshot='binding-fix'
    elif label in ('response-boundary','architecture','static'): snapshot='response-boundary'
    elif label=='expanded': snapshot='expanded'
    elif label in ('final-scoped','regression','final-static','standards'): snapshot='final'
    else: snapshot='secret-diagnostics-fix'
    assert sha(path.with_suffix('.log'))==record['log_sha256'], str(path)
    for name, item in snapshots[snapshot].items():
        assert sha(OUT/snapshot/name)==item['sha256'], name
        assert record['application_sha256'][name.removeprefix('application/')]==item['sha256'], (label,name)
    # The initial captures retained code but omitted scaffold .gitkeep markers.
    # Supplement those unchanged bytes only after matching every run's contemporaneous map.
    for current in application:
        name=current.relative_to(ROOT).as_posix(); appname=current.relative_to(ROOT/'application').as_posix()
        if name in snapshots[snapshot] or appname not in record['application_sha256']: continue
        expected=record['application_sha256'][appname]
        assert sha(current)==expected, (label,name)
        target=OUT/'historical-tree-supplement'/name
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists(): assert sha(target)==expected
        else: target.write_bytes(current.read_bytes())
        supplement[name]=expected
    commands.append({'metadata':row(path),'raw_log':row(path.with_suffix('.log')),
       'snapshot':snapshot,'exit_code':record['exit_code'],'argv':record['argv']})
assert len(commands)==15 and sum(x['exit_code']!=0 for x in commands)==3
before=snapshots['before']; final=snapshots['secret-diagnostics-fix']
changes=[{'path':name, 'before':before.get(name), 'after':item}
    for name,item in final.items() if name not in before or before[name]['sha256']!=item['sha256']]
assert all(sha(ROOT/name)==item['sha256'] for name,item in final.items())
links=re.findall(r'\]\(([^)]+)\)', (OUT/'SOURCE-MAPPING.md').read_text(encoding='utf-8'))
for link in links: assert (OUT/link.split('#')[0]).is_file(), link
write('INPUT-RECONCILIATION.json', {'at_utc':datetime.now(timezone.utc).isoformat(),
 'sources_match_approved_package_inventory':[row(p) for p in sources],
 'actual_installed_framework_sources':[row(p) for p in framework], 'application_current':[row(p) for p in application],
 'changes':changes,'commands':commands, 'failed_command_count':3,
 'historical_tree_supplement':supplement,
 'supplement_qualification':'Reconstructed after execution from unchanged current bytes, each matched against every applicable contemporaneous command input map; initial code snapshots remain unchanged.',
 'source_mapping_links_verified':len(links),
 'limits':'No runtime/host/dependency vulnerability/DB/source adoption claims; original archives and prior companion unchanged; only nine relevant approved documentation inventory joins checked.'})
write('selection-draft.json', {'base_request':'S1A-REQ-044 bounded r44 accepted; independent application E0.05 preparation',
 'files': sorted({*(p.relative_to(ROOT).as_posix() for p in application),*(p.relative_to(ROOT).as_posix() for p in sources),
     *(p.relative_to(ROOT).as_posix() for p in (ROOT/'evidence/e0/resumed/commands').glob('*application-errors*')),
     *checks.keys(), 'supervision/dispatches/E0-application-errors-correlation-redaction.md',
     'supervision/DOCUMENTATION-POLICY.md', 'work/run_e0.py',
     'evidence/e0/resumed/watchdog044-freeze-verification.json',
     'evidence/e0/E0.06/20260909T030632-e3322050/run.json',
     *(p.relative_to(ROOT).as_posix() for p in OUT.rglob('*') if p.is_file())})})
print(json.dumps({'sources':len(sources),'app_files':len(application),'changed_or_new':len(changes),
 'commands':len(commands),'failed_preserved':3,'scaffold_supplement':len(supplement),'r44_evidence':27,'live_prefixes':15}))
