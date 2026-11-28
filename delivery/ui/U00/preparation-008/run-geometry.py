"""Capture exact raw streams and runner identity for the separate geometry/console check."""
from pathlib import Path
import datetime,hashlib,json,re,shutil,subprocess,sys
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3];run=sys.argv[1];suffix=sys.argv[2] if len(sys.argv)>2 else ''
if not re.fullmatch(r'\d{8}T\d{6}Z',run):raise SystemExit('Expected a verified run stamp')
if suffix and not re.fullmatch(r'-\d+',suffix):raise SystemExit('Expected a numeric attempt suffix')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
runner=OUT/'geometry-probe.mjs';start=datetime.datetime.now(datetime.timezone.utc).isoformat();command=[shutil.which('node'),str(runner),run,suffix];runner_sha=sha(runner)
result=subprocess.run(command,cwd=ROOT,capture_output=True)
stdout=OUT/f'geometry-{run}{suffix}-stdout.log';stderr=OUT/f'geometry-{run}{suffix}-stderr.log';stdout.write_bytes(result.stdout);stderr.write_bytes(result.stderr)
row={'command':command,'cwd':str(ROOT),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'runnerSha256':runner_sha,'stdout':stdout.name,'stdoutSha256':sha(stdout),'stderr':stderr.name,'stderrSha256':sha(stderr)}
(OUT/f'geometry-{run}{suffix}-COMMAND.json').write_text(json.dumps(row,indent=2)+'\n',encoding='utf-8')
if (OUT/f'geometry-{run}{suffix}').is_dir():shutil.copyfile(runner,OUT/f'geometry-{run}{suffix}/RUNNER.mjs')
print(json.dumps(row));raise SystemExit(result.returncode)
