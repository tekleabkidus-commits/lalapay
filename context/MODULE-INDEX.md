# Locate the relevant source and code

This is a navigation map, not a claim that modules are implemented. Search the canonical [documentation index](../documentation/docs-engineering/00-README-DOCUMENTATION-INDEX.md) for exact normative owner, then the [module ownership register](../implementation-playbook-1.0.1/registers/MODULE-OWNERSHIP.csv) and [source units](../implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv) for traceability. Use the stage playbook's source-reading list and acceptance IDs.

| Subject | Normative/engineering area (under documentation/docs-engineering/) | Code / work area |
| --- | --- | --- |
| Tenancy and identity | domains/01, backend tenant context, database, security | application/app/Modules/Tenancy, Identity, Authorization |
| Agents, hierarchy, payment accounts | domains/02–04 | application/app/Modules/Agents, AgentHierarchy, AgentPaymentAccounts |
| Float, transfer, funding | domains/05, 26, 29–31; financial ledger schema | application/app/Modules/FloatLedger, FloatControl, FloatTransfers, FundingRequests, AgentDebtWriteOffs |
| Deposits | domains/07–09 | application/app/Modules/Deposits, CustomizedDeposits, ManualDeposits |
| Withdrawals | domains/10–11, 25, 27 | application/app/Modules/Withdrawals, WithdrawalReasons, ProviderReversals |
| Provider and safety primitives | domains/19, 23–24, 28; API/security | application/app/Modules/ProviderIntegrations, Idempotency, EmergencyControls, FeatureToggles, Limits |
| Routing and risk | domains/12–15 | application/app/Modules/Routing, Presence, Ranking, Fraud |
| Reporting and operations | domains/20–21, operations | application/app/Modules/Reporting, Audit, Reconciliation, ReconciliationFeed, SystemHealth |
| Player/agent UI and notifications | domains/16–18, frontend, API | frontend/apps, frontend/packages; application/app/Modules/Iframe, Telegram, Realtime, Notifications, Files |

Backend: [application README](../application/README.md), [Composer scripts](../application/composer.json), application/tests and tooling. Frontend: [package scripts](../frontend/package.json), frontend/apps and frontend/packages. Only use actual discovered files and contracts.

For requirements/coverage use [acceptance scenarios](../implementation-playbook-1.0.1/registers/ACCEPTANCE-SCENARIOS.csv), [work packages](../implementation-playbook-1.0.1/registers/WORK-PACKAGES.csv), [screen inventory](../implementation-playbook-1.0.1/registers/SCREEN-INVENTORY.csv), and [dependency register](../implementation-playbook-1.0.1/registers/DEPENDENCIES.csv). Filter by ID rather than reading the whole CSV.

For historical reviews, use the relevant stage execution record's review index and exact finding/checkpoint IDs.
