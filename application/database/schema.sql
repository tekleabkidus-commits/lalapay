-- Authored expected PostgreSQL schema; NOT a pg_dump or executed-state attestation.

-- 2026_09_09_203701_expand_catalog_and_tenants
CREATE TABLE IF NOT EXISTS public.currencies (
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
REVOKE ALL ON TABLE public.currencies FROM PUBLIC, app_rw, app_ro;
GRANT SELECT ON TABLE public.currencies TO app_ro;
GRANT SELECT ON TABLE public.currencies TO app_rw;
REVOKE ALL ON TABLE public.tenants FROM PUBLIC, app_rw, app_ro;
GRANT SELECT ON TABLE public.tenants TO app_ro;
GRANT SELECT ON TABLE public.tenants TO app_rw;

-- 2026_09_09_203702_expand_audit_storage
CREATE TABLE IF NOT EXISTS public.audit_events (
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
CREATE FUNCTION public.forbid_foundation_mutation_v1() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog AS '
BEGIN
    RAISE EXCEPTION ''Immutable foundation fact'';
END;
';
REVOKE ALL ON FUNCTION public.forbid_foundation_mutation_v1() FROM PUBLIC;
CREATE TRIGGER audit_events_fact_guard BEFORE UPDATE OR DELETE ON public.audit_events FOR EACH ROW EXECUTE FUNCTION public.forbid_foundation_mutation_v1();
REVOKE ALL ON TABLE public.audit_events FROM PUBLIC, app_rw, app_ro;
GRANT SELECT ON TABLE public.audit_events TO app_ro;
GRANT SELECT, INSERT ON TABLE public.audit_events TO app_rw;
REVOKE ALL ON SEQUENCE public.audit_events_id_seq FROM PUBLIC, app_rw, app_ro;
GRANT USAGE ON SEQUENCE public.audit_events_id_seq TO app_rw;

-- 2026_09_09_203703_expand_state_event_storage
CREATE TABLE IF NOT EXISTS public.transaction_state_events (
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
CREATE TRIGGER transaction_state_events_fact_guard BEFORE UPDATE OR DELETE ON public.transaction_state_events FOR EACH ROW EXECUTE FUNCTION public.forbid_foundation_mutation_v1();
REVOKE ALL ON TABLE public.transaction_state_events FROM PUBLIC, app_rw, app_ro;
GRANT SELECT ON TABLE public.transaction_state_events TO app_ro;
GRANT SELECT, INSERT ON TABLE public.transaction_state_events TO app_rw;
REVOKE ALL ON SEQUENCE public.transaction_state_events_id_seq FROM PUBLIC, app_rw, app_ro;
GRANT USAGE ON SEQUENCE public.transaction_state_events_id_seq TO app_rw;

-- 2026_09_09_203704_expand_outbox_storage
CREATE TABLE IF NOT EXISTS public.outbox_messages (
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
CREATE FUNCTION public.guard_outbox_fact_v1() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog AS '
BEGIN
    IF TG_OP = ''DELETE'' THEN
        IF OLD.status = ''PUBLISHED'' THEN RETURN OLD; END IF;
        RAISE EXCEPTION ''Only published outbox rows are eligible for controlled retention'';
    END IF;
    IF ROW(NEW.id, NEW.tenant_id, NEW.event_id, NEW.event_type, NEW.schema_version,
           NEW.resource_type, NEW.resource_id, NEW.resource_version, NEW.payload, NEW.created_at)
       IS DISTINCT FROM
       ROW(OLD.id, OLD.tenant_id, OLD.event_id, OLD.event_type, OLD.schema_version,
           OLD.resource_type, OLD.resource_id, OLD.resource_version, OLD.payload, OLD.created_at) THEN
        RAISE EXCEPTION ''Immutable outbox identity and payload'';
    END IF;
    RETURN NEW;
END;
';
REVOKE ALL ON FUNCTION public.guard_outbox_fact_v1() FROM PUBLIC;
CREATE TRIGGER outbox_messages_fact_guard BEFORE UPDATE OR DELETE ON public.outbox_messages FOR EACH ROW EXECUTE FUNCTION public.guard_outbox_fact_v1();
REVOKE ALL ON TABLE public.outbox_messages FROM PUBLIC, app_rw, app_ro;
GRANT SELECT ON TABLE public.outbox_messages TO app_ro;
GRANT SELECT, INSERT ON TABLE public.outbox_messages TO app_rw;
REVOKE ALL ON SEQUENCE public.outbox_messages_id_seq FROM PUBLIC, app_rw, app_ro;
GRANT USAGE ON SEQUENCE public.outbox_messages_id_seq TO app_rw;
