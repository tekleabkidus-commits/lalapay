"""Read public kernel controls inside a fixed, nonmaterial PostgreSQL-image inspection process."""
import hashlib
import os
import platform
import re
import uuid
from datetime import datetime, timezone
import shutil
import subprocess
from pathlib import Path

SELECTED_IMAGE = 'postgres@sha256:1eff563f6c868b9b433566e9f3cf6e5c79fbd3b95bf70ec7277d376cdbfc50d7'
SELECTED_ID = 'sha256:850a2f036953dbe09006295666ee46737e4a15f9ede370bf3bf5718ec0a9e087'
IMAGE_FORMAT = '{"Id":{{json .Id}},"RepoDigests":{{json .RepoDigests}},"Os":{{json .Os}},"Architecture":{{json .Architecture}}}'
MEMORY_BYTES = 256 * 1024 * 1024

# Use the same shell PID for all proc-derived observations. Emit only bounded
# control values; never enumerate the environment, swap devices or mount sources.
INSPECT_SCRIPT = r"""
printf 'uid=%s\ngid=%s\ngroups=%s\n' "$(id -u)" "$(id -g)" "$(id -G)"
awk '/^(Uid|Gid):/ {sub(/:$/, "", $1); print $1 "=" $2 ":" $3 ":" $4 ":" $5}' /proc/$$/status
awk '/^(NoNewPrivs|Seccomp|CapInh|CapPrm|CapEff|CapBnd|CapAmb):/ {sub(/:$/, "", $1); print $1 "=" $2}' /proc/$$/status
awk '/^Max core file size/ {print "core_limits=" $5 ":" $6 ":" $7}' /proc/$$/limits
printf 'net_ifaces=%s\n' "$(ls -1 /sys/class/net | paste -sd, -)"
printf 'cgroup=%s\n' "$(cat /proc/$$/cgroup)"
for field in memory.max memory.swap.max pids.max; do
    printf '%s=%s\n' "$field" "$(cat "/sys/fs/cgroup/$field")"
done
awk 'NR == 1 && $1 == "Filename" {header=1} END {if (header) print "visible_swap_entries=" NR-1}' /proc/swaps
awk '
    $5=="/" || $5=="/var/lib/postgresql/data" || $5=="/run/postgresql" {
        for (i=7; i<=NF; i++) if ($i=="-") {
            print $5 "=" $(i+1) ":" $6
            break
        }
    }' /proc/$$/mountinfo
printf 'data_owner=%s\nsocket_owner=%s\n' "$(stat -c '%u:%g:%a' /var/lib/postgresql/data)" "$(stat -c '%u:%g:%a' /run/postgresql)"
"""


PROBE_LABEL = "org.lalapay.pg-host-probe"


def command(client, token):
    tmpfs = 'rw,noexec,nosuid,nodev,mode=0700,uid=1102,gid=1102'
    return [*client, 'run', '--rm', '--name', 'lalapay-pg-probe-' + token,
            '--label', PROBE_LABEL + '=' + token, '--pull=never', '--network=none', '--read-only',
            '--cap-drop=ALL', '--security-opt=no-new-privileges', '--cgroupns=private',
            '--ipc=private', '--pids-limit=32', '--ulimit=core=0:0', '--memory=256m',
            '--memory-swap=256m', '--user=1102:1102', '--log-driver=none',
            '--tmpfs', '/var/lib/postgresql/data:' + tmpfs, '--tmpfs', '/run/postgresql:' + tmpfs,
            '--entrypoint=/usr/bin/timeout', SELECTED_ID, '--kill-after=1s', '8s', '/bin/sh', '-ec', INSPECT_SCRIPT]


def mount_matches(value, *, tmpfs):
    kind, sep, flags = value.partition(':')
    opts = set(flags.split(','))
    if not sep or not kind:
        return False
    if tmpfs:
        return kind == 'tmpfs' and {'rw','noexec','nodev','nosuid'} <= opts and opts.isdisjoint({'ro', 'exec', 'dev', 'suid'})
    return 'ro' in opts and 'rw' not in opts


def evaluate(raw):
    expected = {'uid':'1102', 'gid':'1102', 'groups':'1102', 'NoNewPrivs':'1', 'Seccomp':'2',
                'Uid':'1102:1102:1102:1102', 'Gid':'1102:1102:1102:1102',
                'core_limits':'0:0:bytes', 'net_ifaces':'lo', 'cgroup':'0::/',
                'memory.max':str(MEMORY_BYTES), 'memory.swap.max':'0', 'pids.max':'32',
                'visible_swap_entries':'0', 'data_owner':'1102:1102:700', 'socket_owner':'1102:1102:700'}
    for name in ('CapInh','CapPrm','CapEff','CapBnd','CapAmb'):
        expected[name] = '0000000000000000'
    mounts = ('/', '/var/lib/postgresql/data', '/run/postgresql')
    values = {}
    for line in raw.decode('ascii').splitlines():
        name, sep, value = line.partition('=')
        if not sep or name in values or name not in expected and name not in mounts:
            raise ValueError('Unexpected or duplicate probe field')
        values[name] = value

    checks = {}
    for name in (*expected, *mounts):
        value = values.get(name)
        if not value:
            state = 'UNAVAILABLE'
        elif name in ('memory.max','memory.swap.max','pids.max') and values.get('cgroup') != '0::/':
            state = 'UNAVAILABLE'
        else:
            matched = (mount_matches(value, tmpfs=name!='/') if name in mounts else value==expected[name])
            state = 'OBSERVED_MATCH' if matched else 'OBSERVED_MISMATCH'
        checks[name] = {'observed': value, 'status': state}
    return checks


def execute(destination, label, argv, env, timeout):
    record = {'argv': argv, 'exit_code': None, 'started_at_utc': datetime.now(timezone.utc).isoformat(),
              'environment': env, 'timeout_seconds': timeout}
    stdout = stderr = b''
    try:
        proc = subprocess.run(argv, capture_output=True, timeout=timeout, check=False, env=env)
        record['exit_code'] = proc.returncode
        stdout, stderr = proc.stdout, proc.stderr
    except subprocess.TimeoutExpired as error:
        stdout, stderr = error.stdout or b'', error.stderr or b''
        record['error'] = 'TIMEOUT'
    except OSError as error:
        record['error'] = type(error).__name__
    record['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
    for name, data in [('stdout', stdout), ('stderr', stderr)]:
        path = destination / (label + '.' + name)
        path.write_bytes(data)
        record[name] = {'file': path.name, 'sha256': hashlib.sha256(data).hexdigest()}
    return record, stdout


def cleanup(client, token, destination, env):
    name = 'lalapay-pg-probe-' + token
    listing = [*client, 'container', 'ls', '--all', '--no-trunc',
               '--filter', 'label=' + PROBE_LABEL + '=' + token, '--filter', 'name=' + name,
               '--format', '{{.ID}} {{.Names}} {{.Label "' + PROBE_LABEL + '"}}']
    result = {'status': 'UNKNOWN', 'commands': []}

    def run(label, argv):
        record, stdout = execute(destination, 'pg17-cleanup-' + label, argv, env, 20)
        result['commands'].append(record)
        return record['exit_code'], stdout

    rc, stdout = run('inspect', listing)
    if rc != 0:
        return result
    if stdout == b'':
        result['status'] = 'ABSENT_AT_CHECK'
        return result
    # Require one full ID, the exact random name AND run-specific ownership label.
    # Remove by immutable ID so concurrent name reuse cannot select another container.
    match = re.fullmatch(rb'([a-f0-9]{64}) ' + name.encode() + b' ' + token.encode() + rb'\n', stdout)
    if not match:
        return result
    run('remove', [*client, 'container', 'rm', '--force', '--volumes', match[1].decode()])
    rc, stdout = run('verify', listing)
    if rc == 0 and stdout == b'':
        result['status'] = 'ABSENT_AT_CHECK'
    return result


def collect(destination, inspect_command):
    result = {'status':'UNAVAILABLE', 'image':SELECTED_IMAGE, 'local_image_id':SELECTED_ID,
              'image_inspection':None, 'probe_command':None, 'controls':{},
              'scope':'Single inspection process. No host-wide swap, hibernation, crash dump, tracing, or namespace attestation.',
              'host_attestation':'NOT_VERIFIED', 'fixture_execution':'DISABLED'}
    executable = shutil.which('docker')
    if platform.system() != 'Linux' or executable is None:
        result['reason'] = 'Local Linux Docker endpoint required'
        return result
    config = destination / 'probe-client-config'
    config.mkdir(mode=0o700)
    # Ignore existing client profiles, credential helpers, default proxy injection and remote contexts.
    client = [str(Path(executable).resolve()), '--config', str(config), '--host=unix:///var/run/docker.sock']
    env = {'PATH':os.defpath, 'HOME':str(config), 'LANG':'C'}
    row = inspect_command('selected-pg17-image', [*client, 'image', 'inspect', SELECTED_IMAGE, '--format', IMAGE_FORMAT], destination, env=env)
    result['image_inspection'] = row
    meta = row.get('metadata') or {}
    digests = meta.get('RepoDigests')
    if (row['status'] != 'OBSERVED_METADATA' or meta.get('Id') != SELECTED_ID
            or meta.get('Os') != 'linux' or meta.get('Architecture') != 'amd64'
            or not isinstance(digests,list) or SELECTED_IMAGE not in digests):
        result['reason'] = 'Selected image unavailable or identity mismatch'
        return result
    token = uuid.uuid4().hex
    record, stdout = execute(destination, 'pg17-host-probe', command(client, token), env, 90)
    result['probe_command'] = record
    result['cleanup'] = cleanup(client, token, destination, env)
    if record['exit_code'] != 0 or result['cleanup']['status'] != 'ABSENT_AT_CHECK':
        return result
    try:
        result['controls'] = evaluate(stdout)
    except ValueError:
        result['reason'] = 'Malformed inspection output'
        return result
    statuses = {row['status'] for row in result['controls'].values()}
    result['status'] = 'OBSERVED_CONTROLS_MATCH' if statuses == {'OBSERVED_MATCH'} else 'CONTROLS_UNSATISFIED'
    return result
