"""Package the validated planning library and verify every archived byte."""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def sha(data): return hashlib.sha256(data).hexdigest()
def files():
    return sorted((p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts
                   and p.suffix!='.pyc' and p.name!='.DS_Store'),key=lambda p:p.relative_to(ROOT).as_posix())
def main():
    p=argparse.ArgumentParser(); p.add_argument('--output-dir',default=str(ROOT.parent/'outputs'))
    args=p.parse_args(); out=Path(args.output_dir).resolve()
    if out.is_relative_to(ROOT.resolve()): raise ValueError('Output directory must be outside the package')
    out.mkdir(parents=True,exist_ok=True)
    subprocess.run([sys.executable,str(ROOT/'authoring'/'validate_library.py')],check=True)
    report=json.loads((ROOT/'VALIDATION-RESULTS.json').read_text(encoding='utf-8'))
    if report['result']!='PASS': raise RuntimeError('Validation must pass before packaging')
    manifest=ROOT/'PACKAGE-CONTENTS-SHA256.csv'
    included=[f for f in files() if f!=manifest]
    with manifest.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f); w.writerow(['path','bytes','sha256'])
        for item in included:
            data=item.read_bytes(); w.writerow([item.relative_to(ROOT).as_posix(),len(data),sha(data)])
    archive=out/'LalaPay-Implementation-Playbook-1.0.1.zip'
    included=files(); prefix='LalaPay-Implementation-Playbook-1.0.1/'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for f in included: z.write(f,prefix+f.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(archive) as z:
        if len(z.infolist())!=len(included) or z.testzip() is not None: raise RuntimeError('ZIP integrity failure')
        for f in included:
            if z.read(prefix+f.relative_to(ROOT).as_posix())!=f.read_bytes(): raise RuntimeError('ZIP byte mismatch '+str(f))
    checksum=sha(archive.read_bytes())
    archive.with_suffix('.zip.sha256').write_text(checksum+'  '+archive.name+'\n',encoding='ascii')
    verification=dict(artifact=archive.name,sha256=checksum,bytes=archive.stat().st_size,files=len(included),
                      archive_byte_verification='PASS',planning_validation=report['result'],counts=report['counts'],
                      limitations=report['limitations'])
    (out/'LalaPay-Implementation-Playbook-1.0.1-Verification.json').write_text(json.dumps(verification,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(verification,indent=2))

if __name__=='__main__': main()
