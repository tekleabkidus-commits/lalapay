"""Public official scanner discovery; preserve download identities without touching application locks."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,urllib.request,zipfile,io,subprocess
BASE=Path(__file__).resolve().parent; OUT=BASE/'tools'; OUT.mkdir(parents=True,exist_ok=True)
def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'LalaPay-local-foundation-tooling'}),timeout=60) as response:
        return response.read()
def sha(data): return hashlib.sha256(data).hexdigest()
def put(name,data):
    p=OUT/name; assert not p.exists(); p.write_bytes(data)
url='https://api.github.com/repos/gitleaks/gitleaks/releases/latest'
raw=fetch(url); put('release.json',raw); release=json.loads(raw)
assets={a['name']:a for a in release['assets']}
checksum=next(a for n,a in assets.items() if n.endswith('checksums.txt'))
checks=fetch(checksum['browser_download_url']);put('checksums.txt',checks)
entries={line.split()[1].lstrip('*'):line.split()[0] for line in checks.decode().splitlines()}
windows=next(a for n,a in assets.items() if n.endswith('windows_x64.zip'))
archive=fetch(windows['browser_download_url']);assert sha(archive)==entries[windows['name']]
put(windows['name'],archive)
with zipfile.ZipFile(io.BytesIO(archive)) as zipped:
    executable=zipped.read('gitleaks.exe');put('gitleaks.exe',executable)
version=subprocess.run([str(OUT/'gitleaks.exe'),'version'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=True).stdout
put('version.txt',version)
record={'at_utc':datetime.now(timezone.utc).isoformat(),'official_release_url':release['html_url'],
 'release_api':url,'release_json_sha256':sha(raw),'tag':release['tag_name'],
 'checksums_url':checksum['browser_download_url'],'checksums_sha256':sha(checks),
 'archive_url':windows['browser_download_url'],'archive_sha256':sha(archive),
 'executable_sha256':sha(executable),'observed_version':version.decode().strip(),
 'provenance_limit':'Matches checksum from same official release; no independent signing/attestation or qualified target-runtime claim.'}
put('PROVENANCE.json',(json.dumps(record,indent=2)+'\n').encode())
print(json.dumps(record))
