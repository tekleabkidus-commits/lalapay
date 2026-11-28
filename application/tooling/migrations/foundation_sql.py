"""Exact Foundation guard vocabulary. No general procedural SQL exemption."""
IMMUTABLE = """CREATE FUNCTION public.forbid_foundation_mutation_v1() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog AS '
BEGIN
    RAISE EXCEPTION ''Immutable foundation fact'';
END;
';"""
OUTBOX = """CREATE FUNCTION public.guard_outbox_fact_v1() RETURNS trigger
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
';"""
TABLES = ('currencies','tenants','audit_events','transaction_state_events','outbox_messages')
def grants(table):
    statements = [f'REVOKE ALL ON TABLE public.{table} FROM PUBLIC, app_rw, app_ro;',
                  f'GRANT SELECT ON TABLE public.{table} TO app_ro;']
    access = 'SELECT' if table in ('currencies','tenants') else 'SELECT, INSERT'
    statements.append(f'GRANT {access} ON TABLE public.{table} TO app_rw;')
    if table not in ('currencies','tenants'):
        statements += [f'REVOKE ALL ON SEQUENCE public.{table}_id_seq FROM PUBLIC, app_rw, app_ro;',
                       f'GRANT USAGE ON SEQUENCE public.{table}_id_seq TO app_rw;']
    return statements
def trigger(table):
    function = 'guard_outbox_fact_v1' if table == 'outbox_messages' else 'forbid_foundation_mutation_v1'
    return f'CREATE TRIGGER {table}_fact_guard BEFORE UPDATE OR DELETE ON public.{table} FOR EACH ROW EXECUTE FUNCTION public.{function}();'
def exact_statements():
    return [IMMUTABLE, OUTBOX,
        'REVOKE ALL ON FUNCTION public.forbid_foundation_mutation_v1() FROM PUBLIC;',
        'REVOKE ALL ON FUNCTION public.guard_outbox_fact_v1() FROM PUBLIC;',
        *[trigger(t) for t in TABLES[2:]], *[s for t in TABLES for s in grants(t)]]
