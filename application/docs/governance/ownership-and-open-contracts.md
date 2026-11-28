# Foundation ownership and unresolved contracts

Backend/01 §4 and backend/02's CHG-0005 addendum yield 36 modules. The old “30” prose excludes the six additions. SupportLookup appears only in the graph and is not silently added to the canonical inventory. Its required capability is retained for E14; exact module placement remains unresolved (independent S1B-SRC-002). Money remains only at Kernel/Shared/Money (backend/11 §4).

The strict graph in implementation/02 §3 applies. ProviderReversals' stated Deposits/Withdrawals and Fraud dependencies conflict with that graph; those disputed edges are denied and absent pending engineering-owner reconciliation. Skeleton presence grants no capability. Financial state stays with its owner; FloatLedger alone may append ledger rows. FeatureToggles will own FeatureGate in E1; no working feature evaluation is supplied by a stub.

Independent S1B-SRC-001 confirms backend/05 §4 owns the six canonical queues: financial-recovery, fanout, notifications, telegram, reports, maintenance. Infrastructure/06 explicitly defers naming to it, so Telegram remains separate. No workers or publishers are started; exact workload/reserved-headroom mapping remains a contract gate before E5 activation. All hosting VERIFY items (including later V11–V15 additions) and the secrets adapter remain pending actual environment evidence. Local verification is distinct from hosting qualification.

S1B-SRC-002 also confirms the disputed direct ProviderReversals imports remain denied at E0. Future integration must preserve Flow21's same-transaction deposit disposition, ledger and dual-approval effects; an event boundary must not split that financial commit. Purity checks reject network/Redis/queue effects, not source-required pure database Limits/eligibility/approval guards inside the deciding transaction. Full source answers live under ../../../../supervision/reviews/S1B/.

Required reviewer roles, not fabricated account handles:

| Paths/change | Required review |
| --- | --- |
| Kernel/Financial, Modules/FloatLedger and every financial command | financial correctness and architecture owners; security for dependency changes |
| Kernel/Tenancy, Authorization, Identity, secrets and privileged/cross-tenant access | security and tenant-isolation owners |
| database/migrations, roles, schema and deployment sequencing | database/migration owner and release owner |
| module inventory/graph, shared kernel and cross-module contracts | architecture owner |
| public API/schema/error contracts | API owner plus affected UI owner |

Actual CODEOWNERS account/team handles and branch-protection settings are NOT_SUPPLIED. This local unborn repository has no remote; no enforced remote review/checks are claimed. Add valid handles and required checks when the authorized repository is selected. Security and financial rules cannot be waived by an agent's self-review.
