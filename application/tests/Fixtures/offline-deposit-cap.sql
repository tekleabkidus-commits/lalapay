ALTER TABLE public.deposit_requests ADD COLUMN customization_type TEXT;
UPDATE public.deposit_requests SET customization_type='NONE';
ALTER TABLE public.deposit_assignments ADD COLUMN cap_day TEXT;
ALTER TABLE public.deposit_assignments ADD COLUMN cap_event_at TEXT;
ALTER TABLE public.deposit_assignments ADD COLUMN cap_settings_history_id INTEGER;
ALTER TABLE public.deposit_assignments ADD COLUMN cap_window_from TEXT;
ALTER TABLE public.deposit_assignments ADD COLUMN cap_window_to TEXT;
UPDATE public.deposit_assignments SET cap_day='2026-11-30',cap_event_at='2026-11-30T09:30:00Z',cap_settings_history_id=1,
    cap_window_from='2026-11-29T21:00:00Z',cap_window_to='2026-11-30T21:00:00Z' WHERE tenant_id=1;
INSERT INTO public.deposit_requests VALUES(2,1,'DP-OTHER','33.33',NULL,'ETB','AWAITING_PAYMENT','NONE');
-- West points at a settings history identity that does not belong to that tenant.
INSERT INTO public.deposit_assignments VALUES(2,1,4,'2026-11-30','2026-11-30T09:30:00Z',1,'2026-11-30T00:00:00Z','2026-12-01T00:00:00Z');
CREATE TABLE public.deposit_customization_metadata (tenant_id INTEGER, agent_id INTEGER, deposit_id INTEGER,
    customization_type TEXT, delta_cap_day TEXT, delta_cap_event_at TEXT, delta_cap_settings_history_id INTEGER,
    delta_cap_window_from TEXT, delta_cap_window_to TEXT, requested_amount TEXT, confirmed_amount TEXT);
CREATE TABLE public.statement_day_windows (tenant_id INTEGER, day TEXT, timezone TEXT, settings_history_id INTEGER,
    window_from TEXT, window_to TEXT);
INSERT INTO public.statement_day_windows VALUES
    (1,'2026-11-30','Africa/Addis_Ababa',1,'2026-11-29T21:00:00Z','2026-11-30T21:00:00Z'),
    (2,'2026-11-30','UTC',2,'2026-11-30T00:00:00Z','2026-12-01T00:00:00Z');
