ALTER TABLE public.deposit_requests ADD COLUMN payment_method_id INTEGER;
ALTER TABLE public.deposit_requests ADD COLUMN finalized_at TEXT;
ALTER TABLE public.deposit_requests ADD COLUMN provider_finality_ref TEXT;
ALTER TABLE public.deposit_requests ADD COLUMN expiry_at TEXT;
ALTER TABLE public.deposit_assignments ADD COLUMN assigned_at TEXT;
CREATE TABLE public.deposit_payment_account_snapshots (tenant_id INTEGER,deposit_id INTEGER,payment_method_id INTEGER,amount_displayed TEXT,snapshotted_at TEXT);
CREATE TABLE public.deposit_payment_submissions (tenant_id INTEGER,deposit_id INTEGER,submitted_at TEXT,external_ref_id INTEGER);
CREATE TABLE public.external_transaction_refs (id INTEGER,tenant_id INTEGER,usage_type TEXT,source_id INTEGER,outcome TEXT);
CREATE TABLE public.transaction_state_events (id INTEGER,tenant_id INTEGER,resource_type TEXT,resource_id INTEGER,from_status TEXT,
    to_status TEXT,assignment_version INTEGER,occurred_at TEXT,cause TEXT,actor_id INTEGER);
UPDATE public.deposit_requests SET reference='DP-01M2QJ2WP00000000000000009',payment_method_id=17,status='PAYMENT_SUBMITTED',
    expiry_at='2026-11-30T23:59:00Z',updated_at='2026-11-30T23:55:00Z' WHERE tenant_id=1 AND id=70;
INSERT INTO public.deposit_assignments VALUES(1,70,4,'2026-11-30T23:48:00Z');
INSERT INTO public.deposit_payment_account_snapshots VALUES(1,70,17,'132.84','2026-11-30T23:48:00Z');
INSERT INTO public.deposit_payment_submissions VALUES(1,70,'2026-11-30T23:55:00Z',21);
INSERT INTO public.external_transaction_refs VALUES(21,1,'DEPOSIT_SUBMISSION',70,'ACTIVE');
INSERT INTO public.transaction_state_events VALUES
    (1,1,'DEPOSIT',70,NULL,'CREATED',NULL,'2026-11-30T23:47:20Z','PLAYER',5),
    (2,1,'DEPOSIT',70,'CREATED','AGENT_ASSIGNED',NULL,'2026-11-30T23:48:00Z','SYSTEM',NULL),
    (3,1,'DEPOSIT',70,'AGENT_ASSIGNED','AWAITING_PAYMENT',NULL,'2026-11-30T23:48:00Z','SYSTEM',NULL),
    (4,1,'DEPOSIT',70,'AWAITING_PAYMENT','PAYMENT_SUBMITTED',NULL,'2026-11-30T23:55:00Z','PLAYER',5);
INSERT INTO public.routing_exposures VALUES (1,4,10,70,'132.84','0.00','ACTIVE');
