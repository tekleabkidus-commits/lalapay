DELETE FROM public.deposit_payment_submissions WHERE tenant_id=1 AND deposit_id=70;
DELETE FROM public.external_transaction_refs WHERE tenant_id=1 AND source_id=70;
UPDATE public.deposit_requests SET status='EXPIRED',finalized_at=expiry_at,updated_at=expiry_at WHERE tenant_id=1 AND id=70;
UPDATE public.transaction_state_events SET to_status='EXPIRED',occurred_at='2026-11-30T23:59:00Z',cause='SYSTEM',actor_id=NULL WHERE tenant_id=1 AND id=4;
UPDATE public.routing_exposures SET status='RELEASED',released_amount=amount WHERE tenant_id=1 AND deposit_id=70;
