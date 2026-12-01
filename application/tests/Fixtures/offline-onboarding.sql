CREATE TABLE public.report_closure_checkpoints (tenant_id INTEGER, safe_through TEXT, generation INTEGER, latest_capture_id TEXT);
CREATE TABLE public.report_captures (id TEXT, tenant_id INTEGER, checkpoint_generation INTEGER, horizon TEXT);
INSERT INTO public.report_closure_checkpoints VALUES (1,'-infinity',0,NULL);
CREATE TABLE public.tenant_withdrawal_reasons (tenant_id INTEGER, code TEXT, active BOOLEAN, version INTEGER,
    protected_by_saas BOOLEAN, category TEXT, action TEXT, performance_impact TEXT);
CREATE TABLE public.tenant_branding (tenant_id INTEGER, version INTEGER, settings TEXT);
