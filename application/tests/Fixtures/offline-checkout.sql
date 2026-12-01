ALTER TABLE public.deposit_requests ADD COLUMN checkout_session_id INTEGER;
ALTER TABLE public.deposit_requests ADD COLUMN integration_id INTEGER;
ALTER TABLE public.deposit_requests ADD COLUMN player_ref_id INTEGER;
ALTER TABLE public.deposit_requests ADD COLUMN created_at TEXT;
ALTER TABLE public.deposit_requests ADD COLUMN updated_at TEXT;
CREATE TABLE public.withdrawal_requests (id INTEGER,tenant_id INTEGER, checkout_session_id INTEGER, integration_id INTEGER,
    player_ref_id INTEGER, amount TEXT, currency TEXT, status TEXT, created_at TEXT, updated_at TEXT);
CREATE TABLE public.checkout_sessions (id INTEGER, tenant_id INTEGER, integration_id INTEGER, player_ref_id INTEGER,
    direction TEXT, status TEXT, currency TEXT, created_at TEXT, expires_at TEXT, session_token_hash TEXT);
INSERT INTO public.deposit_requests (tenant_id,id,reference,requested_amount,currency,status,checkout_session_id,
    integration_id,player_ref_id,created_at,updated_at) VALUES
    (1,70,'DP-EXAMPLE-A','132.84','ETB','RECOVERY_PENDING',101,3,5,'2026-11-30T23:47:20Z','2026-11-30T23:57:50Z'),
    (2,70,'DP-EXAMPLE-B','29.15','ETB','AWAITING_PAYMENT',201,4,5,'2026-11-30T23:47:20Z','2026-11-30T23:57:50Z');
INSERT INTO public.withdrawal_requests VALUES
    (71,1,102,3,5,'205.62','ETB','FROZEN_FOR_REVIEW','2026-11-30T23:47:20Z','2026-11-30T23:57:50Z'),
    (71,2,202,4,5,'16.03','ETB','HOLD_PENDING','2026-11-30T23:47:20Z','2026-11-30T23:57:50Z');
