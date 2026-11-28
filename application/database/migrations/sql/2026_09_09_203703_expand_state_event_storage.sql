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
