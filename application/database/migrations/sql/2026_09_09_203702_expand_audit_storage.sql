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
