"""Retain the first audit; generate a separately named final audit against the last real source scan."""
from pathlib import Path
import json,subprocess,sys
base=Path(__file__).resolve().parent
runs=sorted((base/'runs').glob('*-final-mapping-source-scan-*'));assert len(runs)==1
command=json.loads((runs[0]/'command.json').read_bytes());assert command['exit_code']==2 and command['inputs_unchanged']
pointer=json.loads((runs[0]/'command.log').read_bytes());report=Path(pointer['report'])
assert report.is_file() and pointer['status']=='BLOCKED'
source=(base/'prepare.py').read_text()
assert "path=BASE/name;" in source and "executions/20260910T150000-secret_scan-202da3" in source
source=source.replace("path=BASE/name;","path=BASE/('FINAL-'+name);")
source=source.replace('executions/20260910T150000-secret_scan-202da3',report.parent.relative_to(base).as_posix())
target=base/'prepare_final.py';assert not target.exists();target.write_text(source,encoding='utf-8')
sys.exit(subprocess.run([sys.executable,'-B',str(target)],check=False).returncode)
