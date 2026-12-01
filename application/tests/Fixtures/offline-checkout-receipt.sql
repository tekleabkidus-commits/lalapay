ALTER TABLE public.deposit_requests ADD COLUMN payment_method_id INTEGER;
ALTER TABLE public.deposit_requests ADD COLUMN finalized_at TEXT;
ALTER TABLE public.deposit_requests ADD COLUMN provider_finality_ref TEXT;
ALTER TABLE public.deposit_requests ADD COLUMN customization_type TEXT;
ALTER TABLE public.deposit_requests ADD COLUMN provider_reversal_status TEXT;
ALTER TABLE public.provider_operations ADD COLUMN attempt_count INTEGER;
ALTER TABLE public.provider_operations ADD COLUMN last_attempt_at TEXT;
ALTER TABLE public.agent_float_ledger_entries ADD COLUMN created_at TEXT;
CREATE TABLE public.deposit_payment_account_snapshots (tenant_id INTEGER,deposit_id INTEGER,payment_method_id INTEGER,
    amount_displayed TEXT,snapshotted_at TEXT);
INSERT INTO public.deposit_payment_account_snapshots VALUES(1,70,17,'132.84','2026-11-30T23:48:00Z');
CREATE TABLE public.deposit_customization_metadata (tenant_id INTEGER, deposit_id INTEGER, agent_id INTEGER, customization_type TEXT,
    requested_amount TEXT, confirmed_amount TEXT);
UPDATE public.deposit_requests SET status='CONFIRMED',confirmed_amount='125.31',payment_method_id=17,
    finalized_at='2026-11-30T23:57:50Z',provider_finality_ref='receipt-final',customization_type='DOWNWARD',
    provider_reversal_status='NONE' WHERE tenant_id=1 AND id=70;
INSERT INTO public.deposit_assignments VALUES(1,70,4);
INSERT INTO public.deposit_customization_metadata VALUES(1,70,4,'DOWNWARD','132.84','125.31');
INSERT INTO public.provider_operations VALUES(22,1,3,'creditPlayer','DP-EXAMPLE-A','expected-receipt-key',
    'expected-receipt-payload','SUCCESS','receipt-final',1,'2026-11-30T23:56:00Z');
INSERT INTO public.float_holds VALUES(1,9,10,'DEPOSIT',70,'125.31','CONVERTED',25);
INSERT INTO public.agent_float_ledger_entries VALUES
    (1,24,10,3,'ADMIN_TOPUP','400.00','473.51','ETB',NULL,NULL,NULL,NULL,NULL,'2026-11-30T23:55:00Z'),
    (1,25,10,4,'DEPOSIT_DEBIT','-125.31','348.20','ETB','DP-EXAMPLE-A',NULL,NULL,22,NULL,'2026-11-30T23:57:50Z');
UPDATE public.agent_float_accounts SET ledger_balance='348.20',last_sequence=4 WHERE tenant_id=1 AND id=10;
