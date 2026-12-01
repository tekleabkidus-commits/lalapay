ALTER TABLE public.deposit_assignments ADD COLUMN assigned_at TEXT;
ALTER TABLE public.deposit_requests ADD COLUMN created_at TEXT;
ALTER TABLE public.deposit_requests ADD COLUMN updated_at TEXT;
UPDATE public.deposit_assignments SET assigned_at='2026-11-30T09:30:00Z' WHERE tenant_id=1 AND agent_id=4;
UPDATE public.deposit_requests SET reference='DP-01M2QJ2WP00000000000000001',created_at='2026-11-30T09:25:00Z',
    updated_at='2026-11-30T09:30:00Z' WHERE tenant_id=1 AND id=1;
INSERT INTO public.deposit_requests (tenant_id,id,reference,requested_amount,currency,status,created_at,updated_at)
VALUES(1,37,'DP-01M2QJ2WP00000000000000002','987.50','ETB','PAYMENT_SUBMITTED','2026-11-30T09:15:00Z','2026-11-30T09:25:00Z');
INSERT INTO public.deposit_assignments (tenant_id,deposit_id,agent_id,assigned_at)
VALUES(1,37,6,'2026-11-30T09:20:00Z');
ALTER TABLE public.deposit_requests ADD COLUMN expiry_at TEXT;
CREATE TABLE public.deposit_payment_submissions (tenant_id INTEGER,deposit_id INTEGER,submitted_at TEXT,external_ref_id INTEGER);
UPDATE public.deposit_requests SET status='PAYMENT_SUBMITTED',updated_at='2026-11-30T09:35:00Z',expiry_at='2026-11-30T09:41:00Z'
    WHERE tenant_id=1 AND id=1;
UPDATE public.deposit_requests SET expiry_at='2026-11-30T09:31:00Z' WHERE tenant_id=1 AND id=37;
INSERT INTO public.deposit_payment_submissions VALUES(1,1,'2026-11-30T09:35:00Z',10),(1,37,'2026-11-30T09:25:00Z',11);
