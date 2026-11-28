-- TEST ONLY. Execute only as the qualified schema installer on a verified disposable database.
-- Ordinary migrations never load this file. Existing schema/object = stop and reconcile.
CREATE SCHEMA e0_test;
REVOKE ALL ON SCHEMA e0_test FROM PUBLIC;
CREATE TABLE e0_test.probe_records (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tenant_id BIGINT NOT NULL REFERENCES public.tenants(id),
    probe_ref UUID NOT NULL UNIQUE,
    correlation_id TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (tenant_id, id)
);
CREATE TRIGGER probe_records_fact_guard BEFORE UPDATE OR DELETE ON e0_test.probe_records
    FOR EACH ROW EXECUTE FUNCTION public.forbid_foundation_mutation_v1();
REVOKE ALL ON TABLE e0_test.probe_records FROM PUBLIC, app_rw, app_ro;
REVOKE ALL ON SEQUENCE e0_test.probe_records_id_seq FROM PUBLIC, app_rw, app_ro;
GRANT USAGE ON SCHEMA e0_test TO app_rw, app_ro;
GRANT SELECT, INSERT ON TABLE e0_test.probe_records TO app_rw;
GRANT SELECT ON TABLE e0_test.probe_records TO app_ro;
GRANT USAGE ON SEQUENCE e0_test.probe_records_id_seq TO app_rw;
