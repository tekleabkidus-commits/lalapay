CREATE TABLE public.agent_float_accounts(tenant_id INTEGER,id INTEGER,agent_id INTEGER,currency TEXT,ledger_balance TEXT,last_sequence INTEGER);
CREATE TABLE public.agent_float_ledger_entries(tenant_id INTEGER,id INTEGER,float_account_id INTEGER,sequence INTEGER,
    entry_type TEXT,amount TEXT,balance_after TEXT,currency TEXT,transaction_reference TEXT,transfer_id INTEGER,
    operation_reference TEXT,provider_operation_id INTEGER,reversal_of INTEGER,created_at TEXT);
CREATE TABLE public.routing_exposures(tenant_id INTEGER,id INTEGER,float_account_id INTEGER,deposit_id INTEGER,
    amount TEXT,released_amount TEXT,status TEXT);
CREATE TABLE public.float_holds(tenant_id INTEGER,id INTEGER,float_account_id INTEGER,source_type TEXT,source_id INTEGER,
    amount TEXT,status TEXT,converted_ledger_entry_id INTEGER);
CREATE TABLE public.deposit_requests(tenant_id INTEGER,id INTEGER,reference TEXT,requested_amount TEXT,confirmed_amount TEXT,currency TEXT,status TEXT);
CREATE TABLE public.deposit_assignments(tenant_id INTEGER,deposit_id INTEGER,agent_id INTEGER);
CREATE TABLE public.manual_deposits(tenant_id INTEGER,id INTEGER,agent_id INTEGER,reference TEXT,amount TEXT,currency TEXT,status TEXT);
CREATE TABLE public.float_transfers(tenant_id INTEGER,id INTEGER,reference TEXT,kind TEXT,status TEXT,source_agent_id INTEGER,
    source_account_id INTEGER,destination_agent_id INTEGER,destination_account_id INTEGER,amount TEXT,currency TEXT,
    out_entry_id INTEGER,in_entry_id INTEGER,confirmed_at TEXT,completed_at TEXT,correction_of_transfer_id INTEGER,
    dual_approval_request_id INTEGER,payload_hash TEXT,created_by_actor_type TEXT,actor_agent_id INTEGER,
    actor_staff_id INTEGER,reason TEXT,evidence_refs TEXT);
CREATE TABLE public.provider_operations(id INTEGER,tenant_id INTEGER,integration_id INTEGER,operation_type TEXT,
    transaction_ref TEXT,idempotency_key TEXT,payload_hash TEXT,status TEXT,provider_ref TEXT);
INSERT INTO public.agent_float_accounts VALUES (1,10,4,'ETB','73.51',2),(1,20,6,'ETB','1.49',1),(2,10,4,'ETB','2.00',0);
INSERT INTO public.agent_float_ledger_entries VALUES
    (1,10,10,1,'ADMIN_TOPUP','75.00','75.00','ETB',NULL,NULL,NULL,NULL,NULL,'2026-11-01T00:00:00Z'),
    (1,11,10,2,'TRANSFER_OUT','-1.49','73.51','ETB',NULL,1,'FT-01M2QJ2WP00000000000000001-OUT',NULL,NULL,'2026-11-01T10:15:00Z'),
    (1,12,20,1,'TRANSFER_IN','1.49','1.49','ETB',NULL,1,'FT-01M2QJ2WP00000000000000001-IN',NULL,NULL,'2026-11-01T10:15:00Z');
INSERT INTO public.float_transfers VALUES
    (1,1,'FT-01M2QJ2WP00000000000000001','PARENT_TO_CHILD','POSTED',4,10,6,20,'1.49','ETB',11,12,
    '2026-11-01T10:15:00Z','2026-11-01T10:15:00Z',NULL,NULL,'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
    'AGENT',4,NULL,NULL,'[]');
INSERT INTO public.deposit_requests VALUES (1,1,'DP-1','10.00',NULL,'ETB','AWAITING_PAYMENT');
INSERT INTO public.deposit_assignments VALUES (1,1,4);
INSERT INTO public.routing_exposures VALUES (1,1,10,1,'10.00','0.00','ACTIVE');
INSERT INTO public.manual_deposits VALUES (1,9,4,'MD-9','2.50','ETB','HARD_HOLD_CREATED');
INSERT INTO public.float_holds VALUES (1,3,10,'MANUAL_DEPOSIT',9,'2.50','ACTIVE',NULL);
INSERT INTO public.provider_operations VALUES
    (1,1,3,'creditPlayer','offline-reference','offline-key','offline-hash','AMBIGUOUS',NULL),
    (1,2,3,'creditPlayer','offline-reference','offline-key','offline-hash','FAILED',NULL);
