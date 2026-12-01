CREATE TABLE public.platform_feature_boundaries (tenant_id INTEGER, key TEXT);
CREATE TABLE public.tenant_features (tenant_id INTEGER, key TEXT, enabled BOOLEAN);
CREATE TABLE public.agent_feature_allowances (tenant_id INTEGER, agent_id INTEGER, key TEXT, enabled BOOLEAN);
INSERT INTO public.platform_feature_boundaries VALUES (1,'player_withdrawal_cancel');
INSERT INTO public.tenant_features VALUES (1,'player_withdrawal_cancel',1),(2,'player_withdrawal_cancel',1);
