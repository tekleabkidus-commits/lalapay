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
