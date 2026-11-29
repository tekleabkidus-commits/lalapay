"""Build the committed four-app frontend using only pinned, offline inputs."""
import base64
import hashlib
import io
import os
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import tarfile

from scan_policy import InvalidReport

APPS = ('agent-portal', 'backoffice', 'saas-admin', 'iframe-checkout')
NODE_ARCHIVE = 'node-v24.14.1-linux-x64.tar.xz'
CACHE_ROOT = Path('_cacache/content-v2/sha512')


def digest(path, algorithm='sha256'):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, algorithm).hexdigest()


def stage_source(workspace, dest, command):
    git = ['git', '--no-replace-objects']
    revision = command('revision', [*git, 'rev-parse', '--verify', 'HEAD^{commit}']).strip().decode('ascii')
    tree = command('tree', [*git, 'rev-parse', '--verify', revision + ':frontend']).strip().decode('ascii')
    if not all(re.fullmatch('[0-9a-f]{40}', oid) for oid in (revision, tree)):
        raise InvalidReport('Invalid frontend Git identity')
    listing = command('listing', [*git, 'ls-tree', '-rz', tree])
    entries = []
    for row in listing.rstrip(b'\0').split(b'\0'):
        meta, raw_name = row.split(b'\t', 1)
        mode, kind, oid = meta.split()
        name = raw_name.decode('utf-8')
        path = PurePosixPath(name)
        if (kind != b'blob' or mode not in (b'100644', b'100755') or not re.fullmatch(b'[0-9a-f]{40}', oid)
                or path.is_absolute() or '\\' in name or str(path) != name or '..' in path.parts
                or set(path.parts).intersection(('dist', 'node_modules', '.git', 'npm-shrinkwrap.json'))):
            raise InvalidReport('Unsafe or prebuilt candidate source in Git')
        entries.append((name, mode, oid))
    batch = io.BytesIO(command('blobs', [*git, 'cat-file', '--batch'], b''.join(e[2] + b'\n' for e in entries)))
    for name, mode, oid in entries:
        actual, kind, size = batch.readline().split()
        if actual != oid or kind != b'blob':
            raise InvalidReport('Unexpected Git frontend object')
        blob = batch.read(int(size))
        if (len(blob) != int(size) or batch.read(1) != b'\n'
                or hashlib.sha1(b'blob ' + size + b'\0' + blob).hexdigest().encode() != oid):
            raise InvalidReport('Frontend blob identity mismatch')
        current = workspace/'frontend'/name
        if current.resolve() != current or not current.is_file() or current.read_bytes() != blob:
            raise InvalidReport('Tracked frontend source differs from candidate commit')
        target = dest/name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(blob)
        target.chmod(0o755 if mode == b'100755' else 0o644)
    if batch.read(1):
        raise InvalidReport('Unexpected extra Git frontend blob')
    return {'revision': revision, 'frontend_tree': tree, 'tracked_files': len(entries)}


def stage_cache(source, dest, packages):
    """Seed an empty npm cache by digest. No caller-provided index, config or install tree."""
    if source.resolve() != source or not source.is_dir():
        raise InvalidReport('Invalid npm content cache')
    dest.mkdir()
    supplied = set()
    for name, package in packages.items():
        if 'node_modules/' not in name or package.get('link') is True:
            continue
        integrity = package.get('integrity', '')
        if (not re.fullmatch(r'sha512-[A-Za-z0-9+/]{86}==', integrity)
                or not package.get('resolved', '').startswith('https://registry.npmjs.org/')):
            raise InvalidReport('Expected integrity-pinned registry distribution')
        value = base64.b64decode(integrity[7:], validate=True)
        hex_value = value.hex()
        path = CACHE_ROOT/hex_value[:2]/hex_value[2:4]/hex_value[4:]
        cached = source/path
        if cached.resolve() != cached:
            raise InvalidReport('Linked npm distribution')
        if not cached.exists() and package.get('optional') is True:
            continue
        if not cached.is_file() or digest(cached, 'sha512') != hex_value:
            raise InvalidReport('Missing or inconsistent locked npm distribution')
        if hex_value not in supplied:
            target = dest/path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(cached, target)
            if digest(target, 'sha512') != hex_value:
                raise InvalidReport('Copied npm distribution changed')
            supplied.add(hex_value)
    if not supplied:
        raise InvalidReport('Empty offline npm population')
    return sorted(supplied)


# Build commands run inside the pinned image. The build sees only its working tree,
# a new content-only npm cache and an authenticated read-only Node distribution.
# Each child has a private log; only its label, exit code and log digest leave the container.
BUILD = r'''
set -eu
mkdir /tmp/home
export PATH=/node/bin:/usr/bin:/bin HOME=/tmp/home CI=true RAYON_NUM_THREADS=2 UV_THREADPOOL_SIZE=2
record() {
    label=$1; shift
    rc=0
    "$@" > /tmp/step.log 2>&1 || rc=$?
    printf '%s %s ' "$label" "$rc"
    sha256sum /tmp/step.log | cut -d' ' -f1
    test "$rc" = 0
}
test "$(node --version)" = "$1"
test "$(npm --version)" = "$2"
shift 2
record npm-ci npm ci --offline --cache=/npm-cache --ignore-scripts=true --include=dev --include=optional --include=peer --audit=false --fund=false
for app do
    record "$app" npm run --offline --ignore-scripts=true --workspace="@lalapay/$app" build
done
'''


def build(workspace, work, tools, pins, command, verify_layout):
    frontend = work/'frontend'
    identity = stage_source(workspace, frontend, command)
    archive = tools/NODE_ARCHIVE
    if archive.resolve() != archive or not archive.is_file():
        raise InvalidReport('Invalid Node distribution input')
    node_archive = archive.read_bytes()
    node_hash = hashlib.sha256(node_archive).hexdigest()
    if node_hash != pins['frontend_candidate']['node_archive_sha256']:
        raise InvalidReport('Pinned Node distribution differs')
    with tarfile.open(fileobj=io.BytesIO(node_archive), mode='r:xz') as distribution:
        distribution.extractall(work/'runtime', filter='data')
    node = work/'runtime'/NODE_ARCHIVE.removesuffix('.tar.xz')
    package_manifests = ['frontend/' + p.relative_to(frontend).as_posix() for p in frontend.rglob('package.json')]
    verify_layout(frontend, package_manifests)
    if ((frontend/'.npmrc').read_text().splitlines() != ['ignore-scripts=true', 'save-exact=true']
            or any(p != frontend/'.npmrc' for p in frontend.rglob('.npmrc'))
            or sorted(p.name for p in (frontend/'apps').iterdir()) != sorted(APPS)):
        raise InvalidReport('Unexpected npm policy or application layout')
    lock = frontend/'package-lock.json'
    lock_hash = digest(lock)
    packages = json.loads(lock.read_bytes())['packages']
    cache = work/'npm-cache'
    supplied = stage_cache(tools/'npm-cache', cache, packages)
    profile = pins['frontend_candidate']
    docker = ['docker', '--host=unix:///var/run/docker.sock']
    platform = command('runtime-image', [*docker, 'image', 'inspect', '--format', '{{.Id}} {{.Os}}/{{.Architecture}}',
                                         profile['image']]).strip().decode('ascii')
    if platform != profile['image'] + ' linux/amd64':
        raise InvalidReport('Pinned frontend runtime image differs')
    writable = ['node_modules', *(f'apps/{app}/dist' for app in APPS)]
    mounts = []
    for name in writable:
        target = frontend/name
        target.mkdir()
        mounts.extend(['--mount', f'type=bind,src={target},dst=/frontend/{name}'])
    argv = [*docker, 'run', '--rm', '--pull=never', '--network=none', '--read-only', '--cap-drop=ALL',
            '--security-opt=no-new-privileges', '--pids-limit=128', '--user', f'{os.getuid()}:{os.getgid()}',
            '--tmpfs', '/tmp:rw,noexec,nosuid,nodev,mode=1777,size=96m',
            '--mount', f'type=bind,src={node},dst=/node,readonly',
            '--mount', f'type=bind,src={frontend},dst=/frontend,readonly', *mounts, '--mount', f'type=bind,src={cache},dst=/npm-cache',
            '--workdir=/frontend', '--entrypoint=/usr/bin/env', profile['image'], '-i', '/bin/sh', '-ec',
            BUILD, 'frontend-build', pins['node_version'], pins['npm_version'], *APPS]
    report = command('offline-build', argv)
    rows = [line.split() for line in report.decode('ascii').splitlines()]
    if (len(rows) != 5 or any(len(row) != 3 or row[0] != label or row[1] != '0'
            or not re.fullmatch('[0-9a-f]{64}', row[2]) for row, label in zip(rows, ('npm-ci', *APPS)))):
        raise InvalidReport('Incomplete offline build receipts')
    if digest(lock) != lock_hash:
        raise InvalidReport('Package lock changed during build')
    identity.update(image=profile['image'], node=pins['node_version'], npm=pins['npm_version'],
                    node_archive_sha256=node_hash, lock_sha256=lock_hash, npm_content_sha512=supplied,
                    steps=[{'name': name, 'exit_code': int(code), 'log_sha256': log} for name, code, log in rows],
                    provenance='LOCAL_UNSIGNED')
    return frontend, identity


class EntryResources(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = set()
        self.styles = set()
        self.preloads = set()

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == 'script' and 'src' in fields:
            self.scripts.add((fields.get('src') or '').removeprefix('/'))
        if tag == 'link':
            rel = (fields.get('rel') or '').lower().split()
            if 'stylesheet' in rel:
                self.styles.add((fields.get('href') or '').removeprefix('/'))
            if 'modulepreload' in rel:
                self.preloads.add((fields.get('href') or '').removeprefix('/'))


def artifact_files(dist):
    if dist.resolve() != dist or not dist.is_dir():
        raise InvalidReport('Absent or linked frontend dist')
    files = []
    for path in sorted(dist.rglob('*')):
        if path.is_symlink() or not (path.is_dir() or path.is_file()) or path.name in ('.git', '.gitleaksignore'):
            raise InvalidReport('Unscannable frontend artifact entry')
        if path.is_file():
            files.append({'path': path.relative_to(dist).as_posix(), 'bytes': path.stat().st_size, 'sha256': digest(path)})
    paths = {row['path'] for row in files if row['bytes'] > 0}
    if not {'.vite/manifest.json', 'index.html'}.issubset(paths):
        raise InvalidReport('Missing production entry files')
    manifest = json.loads((dist/'.vite/manifest.json').read_bytes())
    if not isinstance(manifest, dict) or not isinstance(manifest.get('index.html'), dict):
        raise InvalidReport('Missing Vite entry')
    entry = manifest['index.html']
    resources = EntryResources()
    resources.feed((dist/'index.html').read_text(encoding='utf-8'))
    resources.close()
    required_files = {'index.html', '.vite/manifest.json'} | resources.scripts | resources.styles | resources.preloads
    for chunk in manifest.values():
        if not isinstance(chunk, dict) or not isinstance(chunk.get('file'), str):
            raise InvalidReport('Invalid Vite output file')
        for field in ('css', 'assets', 'imports', 'dynamicImports'):
            if (not isinstance(chunk.get(field, []), list)
                    or any(not isinstance(member, str) for member in chunk.get(field, []))):
                raise InvalidReport('Invalid Vite manifest member list')
        required_files.update([chunk['file'], *chunk.get('css', []), *chunk.get('assets', [])])
        if not set(chunk.get('imports', []) + chunk.get('dynamicImports', [])).issubset(manifest):
            raise InvalidReport('Incomplete Vite chunk graph')
    if (entry.get('isEntry') is not True or not entry['file'].startswith('assets/') or not entry['file'].endswith('.js')
            or entry['file'] not in resources.scripts or not set(entry.get('css', [])).issubset(resources.styles)
            or not required_files.issubset(paths)):
        raise InvalidReport('Incomplete production bundle')
    return files
