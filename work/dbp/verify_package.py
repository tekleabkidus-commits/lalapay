"""Read-only verification of frozen packet, ZIP and all preserved live prefixes."""
from pathlib import Path
import hashlib,json,os,sys,zipfile
def sha(data): return hashlib.sha256(data).hexdigest()
def read(path): return (Path('\\\\?\\'+str(path.resolve())) if os.name=='nt' else path).read_bytes()
if __name__=='__main__':
    frozen=Path(sys.argv[1]).resolve(); archive=Path(sys.argv[2]).resolve()
    manifest=json.loads(read(frozen/'files-manifest.json'))
    with zipfile.ZipFile(archive) as zipped:
        expected={row['path'] for row in manifest['files']}|{'files-manifest.json',manifest['request']+'.md'}
        assert set(zipped.namelist())==expected and len(zipped.namelist())==len(expected)
        for row in manifest['files']:
            content=read(frozen/row['path'])
            assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
            assert zipped.read(row['path'])==content,row['path']
        assert zipped.read('files-manifest.json')==read(frozen/'files-manifest.json')
        assert zipped.read(manifest['request']+'.md')==read(frozen.parent/(manifest['request']+'.md'))
    continuity=json.loads(read(frozen/'work/dbp/CONTINUITY.json'))
    body=read(frozen/'work/dbp/HANDOFF-APPEND.md'); assert sha(body)==continuity['append_sha256']
    for row in continuity['live']:
        content=read(frozen/row['path'])
        assert len(content)==row['after_bytes'] and sha(content)==row['after_sha256']
        assert sha(content[:row['before_bytes']])==row['before_sha256']
        assert content[row['before_bytes']:]==body and content.count(b'## E0-CHG-A59 ')==1
    print(json.dumps({'status':'PASS','request':manifest['request'],'frozen_members':len(manifest['files']),
        'zip_members':len(expected),'live_prefixes':len(continuity['live']),
        'manifest_sha256':sha(read(frozen/'files-manifest.json')),'zip_bytes':archive.stat().st_size,
        'zip_sha256':sha(read(archive))},indent=2))
