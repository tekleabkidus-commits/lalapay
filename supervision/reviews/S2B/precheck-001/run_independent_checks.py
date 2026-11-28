from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, platform, shutil, subprocess

own = Path(__file__).resolve().parent
front = own / 'frontend'
project = own.parents[3]
sha = lambda b: hashlib.sha256(b).hexdigest()
pin = json.loads((own / 'PRODUCER-INPUT-MANIFEST.json').read_text(encoding='utf-8'))
for rel, expected in pin.items():
    assert sha((front / rel).read_bytes()) == expected, rel
# Supply only the exact test source dependency beside the isolated frontend.
rel = Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
data = (project / rel).read_bytes()
dest = own / rel
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_bytes(data)
(own / 'delivery/ui/U00/screenshots').mkdir(parents=True, exist_ok=True)
logs = own / 'independent-commands'
logs.mkdir(exist_ok=True)
commands = [['npm','run','typecheck'], ['npm','run','check:boundaries'], ['npm','test'],
            ['npm','run','build'], ['npm','run','check:artifacts'], ['npm','run','test:browser']]
results=[]
for i, command in enumerate(commands, 1):
    start = datetime.now(timezone.utc).isoformat()
    run = subprocess.run([shutil.which('npm'), *command[1:]], cwd=front, capture_output=True)
    logfile = logs / f'{i:02d}-{command[-1].replace(":","-")}.log'
    logfile.write_bytes(run.stdout + b'\n' + run.stderr)
    row={'command':command,'cwd':str(front),'started_at_utc':start,
         'completed_at_utc':datetime.now(timezone.utc).isoformat(), 'exit_code':run.returncode,
         'log':str(logfile.relative_to(own)), 'log_sha256':sha(logfile.read_bytes())}
    results.append(row)
    print(json.dumps(row), flush=True)
    # Keep each failed check visible and continue independent unrelated checks.
    if run.returncode and command[-1] == 'build':
        break
result={'id':'S2B-PRECHECK-001-CHECKS','environment':platform.platform(),
        'source_dependency':{'path':str(rel),'sha256':sha(data)}, 'commands':results,
        'changed_code_inputs':[rel for rel,h in pin.items() if sha((front/rel).read_bytes()) != h],
        'scope':'Isolated rerun of prior producer code fixture checks; formal records and independent adversarial/browser observations separate',
        'acceptance':'NOT_GRANTED'}
(own/'INDEPENDENT-CHECKS.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
