"""Install only the reviewed Windows scanner into workspace-local tooling; no latest-version resolution."""
from pathlib import Path
import argparse,hashlib,io,json,os,urllib.request,zipfile

def digest(data):return hashlib.sha256(data).hexdigest()
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace-root',type=Path,required=True)
    args=parser.parse_args();root=args.workspace_root.resolve(strict=True)
    pin=json.loads(Path(__file__).with_name('toolchain.json').read_bytes())['gitleaks']
    if os.name!='nt':raise ValueError('Only the reviewed Windows x64 profile is available')
    target=root/pin['current_local_path']
    if not target.resolve().is_relative_to(root/'work/scans/tools'):raise ValueError('Invalid tool destination')
    if target.exists():
        if digest(target.read_bytes())!=pin['windows_executable_sha256']:raise ValueError('Existing scanner differs; never overwrite it')
        print(json.dumps({'status':'VERIFIED_EXISTING','sha256':pin['windows_executable_sha256']}));return
    version=pin['version'];base='https://github.com/gitleaks/gitleaks/releases/download/v'+version+'/'
    def fetch(name):
        request=urllib.request.Request(base+name,headers={'User-Agent':'LalaPay-pinned-scanner-install'})
        with urllib.request.urlopen(request,timeout=60) as response:return response.read()
    checks=fetch('gitleaks_'+version+'_checksums.txt')
    if digest(checks)!=pin['checksums_sha256']:raise ValueError('Checksum file differs')
    name='gitleaks_'+version+'_windows_x64.zip';archive=fetch(name)
    entries={line.split()[1].lstrip('*'):line.split()[0] for line in checks.decode().splitlines()}
    if digest(archive)!=pin['windows_archive_sha256'] or entries.get(name)!=digest(archive):raise ValueError('Archive differs')
    with zipfile.ZipFile(io.BytesIO(archive)) as zipped:executable=zipped.read('gitleaks.exe')
    if digest(executable)!=pin['windows_executable_sha256']:raise ValueError('Executable differs')
    target.parent.mkdir(parents=True,exist_ok=True)
    # Exclusive creation prevents replacing an existing local tool or evidence object.
    with target.open('xb') as handle:handle.write(executable)
    print(json.dumps({'status':'INSTALLED_PINNED','sha256':digest(executable),
                     'limit':'Same official release checksum verification; no independent signature attestation.'}))
if __name__=='__main__':main()
