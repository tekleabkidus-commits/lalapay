"""Pure cleanup/recovery planning metadata. No owner wiring, resource action or verified completion."""
from dataclasses import asdict, dataclass
import hashlib
import json

from precheck import CONTRACT_SHA256, FixtureExecutionDisabled

OWNER_SHA256 = 'f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e'
SCOPE = 'INERT_CLEANUP_REQUIREMENTS_NOT_RESOURCE_OR_EXECUTION_AUTHORITY'
FAMILIES = (
    'broker-process', 'client-processes', 'native-process-families', 'private-leases',
    'database-sessions', 'broker-channels-and-fds', 'encrypted-object-map', 'root-custodian',
    'network-namespace', 'mount-namespace-and-tmpfs', 'pid-namespace', 'public-trust-contexts', 'host-residue',
)
ARTIFACTS = (
    'source-owner', 'fixture-contract', 'broker-code', 'crypto-library-provider', 'runner-image',
    'kernel-host-controls', 'postgres-initdb-binaries', 'libpq-client-binaries', 'broker-launch-profile',
    'four-client-profiles', 'three-native-profiles', 'lease-adapter', 'persistent-resource-registry',
    'independent-watchdog', 'next-start-reconciler', 'resource-absence-observer', 'audit-writer-recovery-contract',
)
COMMON_ACTIONS = (
    'verify-registered-ownership', 'revoke-all-access', 'terminate-clients-and-sessions',
    'terminate-native-families', 'remove-private-leases', 'remove-encrypted-object-map', 'destroy-accessible-root',
    'terminate-broker-and-pid-namespace', 'verify-network-tmpfs-fd-trust-absence', 'verify-host-residue',
    'retain-pending-recovery-status',
)
MODE_ACTIONS = {
    'ORDERLY': ('enter-admin-only-teardown', 'audited-admin-disable-logins-and-terminate-sessions'),
    'FAILURE': (),
    'RECOVERY': ('load-previous-exact-run-records',),
}
# Required partial order for this conservative candidate planning shape. This is
# not a total syscall schedule or a source-prescribed number of resource objects.
COMMON_EDGES = (
    ('verify-registered-ownership', 'terminate-clients-and-sessions'),
    ('verify-registered-ownership', 'terminate-native-families'),
    ('revoke-all-access', 'terminate-clients-and-sessions'),
    ('revoke-all-access', 'terminate-native-families'),
    ('terminate-clients-and-sessions', 'remove-private-leases'),
    ('terminate-native-families', 'remove-private-leases'),
    ('remove-private-leases', 'remove-encrypted-object-map'),
    ('remove-encrypted-object-map', 'destroy-accessible-root'),
    ('destroy-accessible-root', 'terminate-broker-and-pid-namespace'),
    ('terminate-broker-and-pid-namespace', 'verify-network-tmpfs-fd-trust-absence'),
    ('verify-network-tmpfs-fd-trust-absence', 'verify-host-residue'),
    ('verify-host-residue', 'retain-pending-recovery-status'),
)


class CleanupContractFailure(RuntimeError):
    pass


def _hex(value, size):
    return type(value) is str and len(value) == size and all(c in '0123456789abcdef' for c in value)


@dataclass(frozen=True)
class ResourceFamilyDeclaration:
    family: str
    registered_ids: tuple


@dataclass(frozen=True)
class ArtifactEvidence:
    role: str
    declared_sha256: str | None
    supplied_observed_sha256: str | None
    evidence_record_id: str | None


@dataclass(frozen=True)
class ResourceEvidence:
    family: str
    registered_id: str
    identity_evidence_id: str | None
    absence_evidence_id: str | None
    supplied_outcome: str


@dataclass(frozen=True)
class AuditIntent:
    after_action: str
    evidence_path: str


@dataclass(frozen=True)
class CleanupPlan:
    plane: str
    run_id: str
    contract_sha256: str
    owner_sha256: str
    mode: str
    broker_available_metadata: bool
    original_audit_failed_metadata: bool
    families: tuple
    artifacts: tuple
    resource_evidence: tuple
    actions: tuple
    audit_intents: tuple


@dataclass(frozen=True)
class PreparedCleanupContract:
    metadata: bytes
    metadata_sha256: str
    scope: str = SCOPE


def prepare_cleanup_contract(plan):
    try:
        if type(plan) is not CleanupPlan:
            raise ValueError('plan type')
        if (type(plan.plane) is not str or plan.plane not in ('local', 'ci') or not _hex(plan.run_id, 32)
                or type(plan.contract_sha256) is not str or plan.contract_sha256 != CONTRACT_SHA256
                or type(plan.owner_sha256) is not str or plan.owner_sha256 != OWNER_SHA256
                or type(plan.mode) is not str or plan.mode not in MODE_ACTIONS
                or type(plan.broker_available_metadata) is not bool or type(plan.original_audit_failed_metadata) is not bool):
            raise ValueError('context')
        if (type(plan.families) is not tuple or len(plan.families) != len(FAMILIES)
                or type(plan.artifacts) is not tuple or len(plan.artifacts) != len(ARTIFACTS)
                or type(plan.resource_evidence) is not tuple or len(plan.resource_evidence) > 256
                or type(plan.actions) is not tuple or len(plan.actions) != len(COMMON_ACTIONS) + len(MODE_ACTIONS[plan.mode])
                or type(plan.audit_intents) is not tuple or len(plan.audit_intents) > 32):
            raise ValueError('inventory shape')
        families = {}; registered = {}
        for row in plan.families:
            if (type(row) is not ResourceFamilyDeclaration or type(row.family) is not str or row.family not in FAMILIES
                    or row.family in families or type(row.registered_ids) is not tuple or len(row.registered_ids) > 64):
                raise ValueError('family')
            for rid in row.registered_ids:
                if not _hex(rid, 32) or rid in registered:
                    raise ValueError('resource registration')
                registered[rid] = row.family
            families[row.family] = row
        if len(registered) > 256:
            raise ValueError('resource bound')
        artifact_rows = {}; evidence_gaps = []
        for row in plan.artifacts:
            if (type(row) is not ArtifactEvidence or type(row.role) is not str or row.role not in ARTIFACTS or row.role in artifact_rows
                    or row.declared_sha256 is not None and not _hex(row.declared_sha256, 64)
                    or row.supplied_observed_sha256 is not None and not _hex(row.supplied_observed_sha256, 64)
                    or row.evidence_record_id is not None and not _hex(row.evidence_record_id, 32)
                    or (row.supplied_observed_sha256 is None) != (row.evidence_record_id is None)):
                raise ValueError('artifact')
            if row.role in ('source-owner', 'fixture-contract'):
                expected = OWNER_SHA256 if row.role == 'source-owner' else CONTRACT_SHA256
                if row.declared_sha256 != expected:
                    raise ValueError('source pin')
            artifact_rows[row.role] = row
            if row.declared_sha256 is None:
                status = 'DECLARATION_MISSING'
            elif row.supplied_observed_sha256 is None:
                status = 'DECLARED_PIN_ONLY'
            elif row.supplied_observed_sha256 != row.declared_sha256:
                status = 'SUPPLIED_IDENTITY_CONFLICT'
            else:
                status = 'MATCHING_SUPPLIED_OBSERVATION_NOT_VERIFIED'
            evidence_gaps.append({'artifact': row.role, 'status': status})
        seen_evidence = set(); absence_refs = set()
        for row in plan.resource_evidence:
            if (type(row) is not ResourceEvidence or type(row.family) is not str or row.family not in FAMILIES
                    or not _hex(row.registered_id, 32) or registered.get(row.registered_id) != row.family or row.registered_id in seen_evidence
                    or row.identity_evidence_id is not None and not _hex(row.identity_evidence_id, 32)
                    or row.absence_evidence_id is not None and not _hex(row.absence_evidence_id, 32)
                    or type(row.supplied_outcome) is not str or row.supplied_outcome not in ('UNKNOWN', 'IDENTITY_MISMATCH', 'ABSENCE_REPORTED_UNVERIFIED')):
                raise ValueError('resource evidence')
            if row.supplied_outcome == 'ABSENCE_REPORTED_UNVERIFIED':
                if row.identity_evidence_id is None or row.absence_evidence_id is None:
                    raise ValueError('absence lacks identity and evidence')
                absence_refs.add(row.registered_id)
            elif row.absence_evidence_id is not None:
                raise ValueError('nonabsence outcome with absence reference')
            if row.supplied_outcome == 'IDENTITY_MISMATCH' and row.identity_evidence_id is None:
                raise ValueError('mismatch lacks identity evidence')
            seen_evidence.add(row.registered_id)
        if any(type(action) is not str for action in plan.actions):
            raise ValueError('action types')
        required = set(COMMON_ACTIONS) | set(MODE_ACTIONS[plan.mode])
        if len(set(plan.actions)) != len(plan.actions) or set(plan.actions) != required:
            raise ValueError('closed actions')
        positions = {action: i for i, action in enumerate(plan.actions)}
        edges = list(COMMON_EDGES)
        if plan.mode == 'ORDERLY':
            if not plan.broker_available_metadata or plan.original_audit_failed_metadata:
                raise ValueError('orderly path needs live audited administration')
            edges += [('enter-admin-only-teardown', 'audited-admin-disable-logins-and-terminate-sessions'),
                      ('audited-admin-disable-logins-and-terminate-sessions', 'revoke-all-access')]
        elif plan.mode == 'RECOVERY':
            edges += [('load-previous-exact-run-records', 'verify-registered-ownership'),
                      ('load-previous-exact-run-records', 'revoke-all-access')]
        if plan.mode != 'ORDERLY':
            edges += [('revoke-all-access', 'verify-registered-ownership')]
        if any(positions[a] >= positions[b] for a, b in edges):
            raise ValueError('cleanup order')
        for row in plan.audit_intents:
            if (type(row) is not AuditIntent or type(row.after_action) is not str or row.after_action not in positions
                    or type(row.evidence_path) is not str or row.evidence_path not in ('ORIGINAL_BROKER_JOURNAL', 'RECOVERY_EVIDENCE_PATH_UNIMPLEMENTED')):
                raise ValueError('audit intent')
            if row.evidence_path == 'ORIGINAL_BROKER_JOURNAL' and (not plan.broker_available_metadata
                    or plan.original_audit_failed_metadata or positions[row.after_action] >= positions['terminate-broker-and-pid-namespace']):
                raise ValueError('dead or failed original writer')
        data = {'schema_version': 1, 'scope': SCOPE, 'plan': asdict(plan),
                'metadata_validation': 'VALID_INERT_PLAN', 'source_status': 'NOT_ADOPTED',
                'runtime_state': 'UNAVAILABLE_NOT_CREATED', 'cleanup_state': 'CLEANUP_PENDING',
                'complete_resource_coverage': 'NOT_ESTABLISHED_BY_FAMILY_OR_ID_COUNTS',
                'evidence_state': 'SUPPLIED_REFERENCES_NOT_OPENED_OR_VERIFIED',
                'artifact_evidence': sorted(evidence_gaps, key=lambda x: x['artifact']),
                'missing_registered_family_ids': sorted(name for name, row in families.items() if not row.registered_ids),
                'resource_ids_without_supplied_absence': sorted(set(registered) - absence_refs),
                'mandatory_open_gates': ['EXACT_SOURCE_AND_QUALIFIED_RUN_AUTHORITY', 'ACTUAL_ARTIFACT_VERIFICATION',
                    'COMPLETE_RUNTIME_RESOURCE_REGISTRATION', 'REAL_IDENTITY_AND_ABSENCE_VERIFICATION',
                    'AUDIT_WRITER_AND_RECOVERY_EVIDENCE_CONTRACT', 'PERSISTENT_RECONCILIATION', 'INDEPENDENT_WATCHDOG',
                    'ACTUAL_QUALIFIED_FULL_CLEANUP']}
        data['plan']['families'] = sorted(data['plan']['families'], key=lambda x: x['family'])
        data['plan']['artifacts'] = sorted(data['plan']['artifacts'], key=lambda x: x['role'])
        data['plan']['resource_evidence'] = sorted(data['plan']['resource_evidence'], key=lambda x: x['registered_id'])
        encoded = json.dumps(data, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False).encode('ascii')
        if len(encoded) > 131072:
            raise ValueError('metadata bound')
        return PreparedCleanupContract(encoded, hashlib.sha256(encoded).hexdigest())
    except Exception:
        raise CleanupContractFailure('CLEANUP_PLAN_METADATA_INVALID') from None


class UnavailableCleanupExecutor:
    def execute(self, *args, **kwargs):
        raise FixtureExecutionDisabled('Cleanup metadata is not resource identity, run authority or verified destruction.')
