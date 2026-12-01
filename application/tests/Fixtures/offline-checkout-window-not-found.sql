UPDATE public.external_transaction_refs SET outcome='TERMINAL_FAILED' WHERE tenant_id=1 AND source_id=70;
UPDATE public.deposit_requests SET status='PAYMENT_NOT_FOUND',finalized_at='2026-11-30T23:58:00Z',updated_at='2026-11-30T23:58:00Z' WHERE tenant_id=1 AND id=70;
INSERT INTO public.transaction_state_events VALUES(5,1,'DEPOSIT',70,'PAYMENT_SUBMITTED','PAYMENT_NOT_FOUND',NULL,'2026-11-30T23:58:00Z','AGENT_ACTION',4);
UPDATE public.routing_exposures SET status='RELEASED',released_amount=amount WHERE tenant_id=1 AND deposit_id=70;
