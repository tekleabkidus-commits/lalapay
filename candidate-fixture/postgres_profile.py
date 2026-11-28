"""Public configuration inputs for the disabled PostgreSQL 17.12 fixture design."""
from dataclasses import dataclass
from pathlib import PurePosixPath

from native_metadata import NativePlan
from protocol import SOCKET_GRANTS

# Names describe login identities. No role, membership or table grant is issued here.
LOGIN_SUFFIX = {
    'db.provision': 'admin',
    'db.migrate': 'migrate',
    'db.runtime': 'rw',
    'db.readonly': 'ro',
}
LOOPBACK = '127.0.0.1'


@dataclass(frozen=True)
class PostgresProfile:
    server_config: str
    hba_config: str
    public_client_parameters: tuple[tuple[str, str], ...]


def prepare_postgres_profile(plan, *, consumer, phase, maintenance=False):
    """Render in memory for one admitted connection shape. No file, socket or process I/O.

    The launcher still has to attest the namespace, files, binaries, clocks and peer.
    These public parameters carry no resolver result or permission to retrieve one.
    """
    if type(plan) is not NativePlan:
        raise ValueError('INVALID_NATIVE_PLAN')
    plan.validate()
    if (type(consumer) is not str or type(phase) is not str or type(maintenance) is not bool
            or consumer not in LOGIN_SUFFIX
            or not any(item == 'password' and client == consumer and allowed_phase == phase
                       for _, item, client, allowed_phase in SOCKET_GRANTS)):
        raise ValueError('CONNECTION_PROFILE_DENIED')
    if maintenance and consumer != 'db.provision':
        raise ValueError('MAINTENANCE_DATABASE_DENIED')

    prefix = f'lp_{plan.run_id}'
    database = prefix
    roles = {client: f'{prefix}_{suffix}' for client, suffix in LOGIN_SUFFIX.items()}
    public_trust = PurePosixPath(next(r.path for r in plan.resources if r.kind == 'trust-context'))
    tls_key = next(launch.lease.path for launch in plan.launches if launch.consumer == 'tls.server')
    run_root = public_trust.parent
    # All callers and PostgreSQL share one dedicated, isolated network namespace.
    # Physical replication has a distinct HBA database class even in a reject-all rule.
    hba = [
        'local replication all reject',
        'local all all reject',
        'host replication all 0.0.0.0/0 reject',
        'host replication all ::/0 reject',
        'hostnossl all all 0.0.0.0/0 reject',
        'hostnossl all all ::/0 reject',
    ]
    hba.append(f"hostssl postgres {roles['db.provision']} {LOOPBACK}/32 scram-sha-256")
    for role in roles.values():
        hba.append(f'hostssl {database} {role} {LOOPBACK}/32 scram-sha-256')
    hba.extend(('host all all 0.0.0.0/0 reject', 'host all all ::/0 reject'))

    settings = {
        'listen_addresses': LOOPBACK, 'port': '5432', 'unix_socket_directories': '',
        'hba_file': str(run_root / 'pg_hba.conf'), 'max_wal_senders': '0',
        'ssl': 'on', 'ssl_min_protocol_version': 'TLSv1.2',
        'ssl_key_file': tls_key, 'ssl_cert_file': str(public_trust / 'server.crt'),
        'password_encryption': 'scram-sha-256',
        'timezone': 'UTC', 'default_transaction_isolation': 'read committed',
        'max_prepared_transactions': '0', 'lock_timeout': '3s', 'statement_timeout': '10s',
        'idle_in_transaction_session_timeout': '15s',
        'log_statement': 'none', 'log_min_duration_statement': '-1',
        'log_min_duration_sample': '-1', 'log_duration': 'off',
        'log_transaction_sample_rate': '0', 'log_parameter_max_length': '0',
        'log_parameter_max_length_on_error': '0', 'log_min_error_statement': 'panic',
    }
    # Identifiers, endpoint, algorithms and paths come only from constants or the validated native plan.
    # Effective transaction settings, role attributes, auditing and SQL/error privacy require live qualification.
    server = ''.join(f"{name} = '{value}'\n" for name, value in settings.items())
    parameters = {
        'host': f'pg-{plan.run_id}.fixture.invalid', 'hostaddr': LOOPBACK, 'port': '5432',
        'dbname': 'postgres' if maintenance else database, 'user': roles[consumer],
        'sslmode': 'verify-full', 'sslrootcert': str(public_trust / 'ca.crt'),
        'ssl_min_protocol_version': 'TLSv1.2', 'gssencmode': 'disable',
        'sslcertmode': 'disable', 'require_auth': 'scram-sha-256', 'passfile': '/dev/null',
    }
    return PostgresProfile(server, '\n'.join(hba) + '\n', tuple(parameters.items()))
