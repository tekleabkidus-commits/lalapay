"""Install only the pinned platform scanner into workspace-local tooling; no latest-version resolution."""
from pathlib import Path
import argparse,hashlib,io,json,platform,tarfile,urllib.request,zipfile

def digest(data):return hashlib.sha256(data).hexdigest()
def scanner_profile(pin):
    system, machine = platform.system(), platform.machine().lower()
    if machine in ('amd64', 'x86_64'):
        if system == 'Windows':
            return ('windows_x64.zip', pin['current_local_path'], pin['windows_archive_sha256'],
                    pin['windows_executable_sha256'])
        if system == 'Linux':
            return ('linux_x64.tar.gz', 'work/scans/tools/gitleaks', pin['linux_x64_archive_sha256'],
                    pin['linux_x64_executable_sha256'])
    raise ValueError('No pinned Gitleaks artifact for this platform')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace-root',type=Path,required=True)
    args=parser.parse_args();root=args.workspace_root.resolve(strict=True)
    pin=json.loads(Path(__file__).with_name('toolchain.json').read_bytes())['gitleaks']
    suffix, path, archive_hash, executable_hash = scanner_profile(pin)
    target=root/path
    if not target.resolve().is_relative_to(root/'work/scans/tools'):raise ValueError('Invalid tool destination')
    if target.exists():
        if digest(target.read_bytes())!=executable_hash:raise ValueError('Existing scanner differs; never overwrite it')
        print(json.dumps({'status':'VERIFIED_EXISTING','sha256':executable_hash}));return
    version=pin['version'];base='https://github.com/gitleaks/gitleaks/releases/download/v'+version+'/'
    def fetch(name):
        request=urllib.request.Request(base+name,headers={'User-Agent':'LalaPay-pinned-scanner-install'})
        with urllib.request.urlopen(request,timeout=60) as response:return response.read()
    checks=fetch('gitleaks_'+version+'_checksums.txt')
    if digest(checks)!=pin['checksums_sha256']:raise ValueError('Checksum file differs')
    name=f'gitleaks_{version}_{suffix}';archive=fetch(name)
    entries={line.split()[1].lstrip('*'):line.split()[0] for line in checks.decode().splitlines()}
    if digest(archive)!=archive_hash or entries.get(name)!=digest(archive):raise ValueError('Archive differs')
    if suffix.endswith('.zip'):
        with zipfile.ZipFile(io.BytesIO(archive)) as zipped:
            executable=zipped.read(target.name)
    else:
        with tarfile.open(fileobj=io.BytesIO(archive), mode='r:gz') as tar:
            member=tar.getmember(target.name)
            if not member.isfile():raise ValueError('Scanner archive entry must be a regular file')
            executable=tar.extractfile(member).read()
    if digest(executable)!=executable_hash:raise ValueError('Executable differs')
    target.parent.mkdir(parents=True,exist_ok=True)
    # Exclusive creation prevents replacing an existing local tool or evidence object.
    with target.open('xb') as handle:handle.write(executable)
    if suffix.endswith('.tar.gz'):target.chmod(0o755)
    print(json.dumps({'status':'INSTALLED_PINNED','sha256':digest(executable),
                     'limit':'Same official release checksum verification; no independent signature attestation.'}))
if __name__=='__main__':main()
