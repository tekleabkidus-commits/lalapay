"""Author-only generator; writes literal reviewed SQL, never opens a database."""
from pathlib import Path
import hashlib, json, sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'application/tooling/migrations'))
from migration_lint import php_wrapper
from foundation_sql import IMMUTABLE, OUTBOX, grants, trigger
MIG = ROOT/'application/database/migrations'
catalog = """CREATE TABLE IF NOT EXISTS public.currencies (
    code CHAR(3) PRIMARY KEY,
    minor_units SMALLINT NOT NULL CHECK (minor_units BETWEEN 0 AND 4),
    enabled BOOLEAN NOT NULL DEFAULT FALSE,
    display_name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS public.tenants (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    public_ref TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE','SUSPENDED','OFFBOARDING','TERMINATED')),
    operating_currency CHAR(3) NOT NULL REFERENCES public.currencies(code),
    timezone TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
"""
audit = """CREATE TABLE IF NOT EXISTS public.audit_events (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tenant_id BIGINT NULL REFERENCES public.tenants(id),
    actor_type TEXT NOT NULL CHECK (actor_type IN ('SAAS_USER','TENANT_USER','AGENT','SYSTEM','PROVIDER')),
    actor_id BIGINT NULL,
    action TEXT NOT NULL,
    entity_type TEXT NOT NULL,
    entity_id BIGINT NULL,
    before_value JSONB NULL,
    after_value JSONB NULL,
    reason TEXT NULL,
    ip INET NULL,
    device_session TEXT NULL,
    correlation_id TEXT NOT NULL,
    occurred_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_audit_tenant_time ON public.audit_events (tenant_id, occurred_at);
CREATE INDEX IF NOT EXISTS ix_audit_entity ON public.audit_events (entity_type, entity_id, occurred_at);
"""
state = """CREATE TABLE IF NOT EXISTS public.transaction_state_events (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tenant_id BIGINT NOT NULL REFERENCES public.tenants(id),
    resource_type TEXT NOT NULL CHECK (resource_type IN ('DEPOSIT','MANUAL_DEPOSIT','WITHDRAWAL')),
    resource_id BIGINT NOT NULL,
    from_status TEXT NULL,
    to_status TEXT NOT NULL,
    assignment_version INTEGER NULL,
    cause TEXT NOT NULL,
    actor_id BIGINT NULL,
    correlation_id TEXT NOT NULL,
    occurred_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_tse_resource ON public.transaction_state_events (resource_type, resource_id, id);
"""
outbox = """CREATE TABLE IF NOT EXISTS public.outbox_messages (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tenant_id BIGINT NOT NULL REFERENCES public.tenants(id),
    event_id UUID NOT NULL DEFAULT gen_random_uuid() UNIQUE,
    event_type TEXT NOT NULL,
    schema_version INTEGER NOT NULL DEFAULT 1,
    resource_type TEXT NOT NULL,
    resource_id BIGINT NOT NULL,
    resource_version BIGINT NULL,
    payload JSONB NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING','PUBLISHED','FAILED','DEAD')),
    attempt_count INTEGER NOT NULL DEFAULT 0,
    available_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    published_at TIMESTAMPTZ NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_outbox_pending ON public.outbox_messages (available_at) WHERE status IN ('PENDING','FAILED');
"""
chunks = [
 ('203701_expand_catalog_and_tenants', catalog, ['currencies','tenants'], {}),
 ('203702_expand_audit_storage', audit+IMMUTABLE+'\nREVOKE ALL ON FUNCTION public.forbid_foundation_mutation_v1() FROM PUBLIC;\n'+trigger('audit_events')+'\n', ['audit_events'], {'ix_audit_tenant_time':'Tenant audit timeline by occurred_at', 'ix_audit_entity':'Polymorphic entity audit timeline with explicit tenant predicate'}),
 ('203703_expand_state_event_storage', state+trigger('transaction_state_events')+'\n', ['transaction_state_events'], {'ix_tse_resource':'Source financial resource transition timeline with explicit tenant predicate'}),
 ('203704_expand_outbox_storage', outbox+OUTBOX+'\nREVOKE ALL ON FUNCTION public.guard_outbox_fact_v1() FROM PUBLIC;\n'+trigger('outbox_messages')+'\n', ['outbox_messages'], {'ix_outbox_pending':'Future E5 controlled PENDING/FAILED availability polling; no publisher enabled'}),
]
snapshot = ['-- Authored expected PostgreSQL schema; NOT a pg_dump or executed-state attestation.\n']
for suffix, ddl, tables, indexes in chunks:
    stem = '2026_09_09_'+suffix
    sql = ddl+'\n'.join(s for t in tables for s in grants(t))+'\n'
    metadata = {'schema_version':1,'migration_id':stem,'phase':'EXPAND',
        'sql_sha256':hashlib.sha256(sql.encode()).hexdigest(),'logical_change':suffix.split('_expand_')[1],
        'transactional':True,
        'idempotency':{'retry_safe':True,'strategy':'One PostgreSQL transaction; failure rolls back DDL. Before initial/retry run, qualified executor verifies absent objects or exact schema plus migration-recorder state. IF NOT EXISTS is not shape verification. Ambiguous committed DDL/recorder split requires inspected reconciliation; do not blindly replay triggers/functions.'},
        'rollback':{'strategy':'forward_only','previous_binary_compatibility':'Additive unused tables; previous binary and locks still require selection and an actual database compatibility run. Do not down-migrate.'},
        'compatibility':{'queue_payloads':'UNCHANGED','old_reader_behavior':'No existing columns/routes/jobs changed; N-1 artifact and meaningful database path NOT_RUN.'},
        'tables':{'public.'+t:{'size':'new','size_evidence':'Authoring: no prior application migration creates this table; actual target absence must be verified before execution.'} for t in tables},
        'indexes':{name:{'table':'public.'+tables[0],'consumer_query':query} for name,query in indexes.items()}}
    for path, value in [(MIG/(stem+'.php'),php_wrapper(stem)),(MIG/'sql'/(stem+'.sql'),sql),(MIG/'metadata'/(stem+'.json'),json.dumps(metadata,indent=2)+'\n')]:
        path.parent.mkdir(parents=True,exist_ok=True)
        assert not path.exists(), f'Refuse overwrite: {path}'
        path.write_text(value,encoding='utf-8',newline='\n')
    snapshot.append('-- '+stem+'\n'+sql)
target = ROOT/'application/database/schema.sql'
assert not target.exists()
target.write_text('\n'.join(snapshot),encoding='utf-8',newline='\n')
print('Authored four migrations and expected snapshot; no SQL executed.')
