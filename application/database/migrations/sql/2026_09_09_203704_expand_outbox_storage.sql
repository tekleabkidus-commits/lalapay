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
