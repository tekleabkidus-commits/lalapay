# LalaPay implementation playbook 1.0.1

**Derived from documentation release 2.1.0 · 8 September 2026 · PLANNED / NOT IMPLEMENTED**

This is the separate implementation and UI delivery library requested for LalaPay. It contains **19 engineering stages, 125 engineering substages, 19 matching UI stages and 102 UI substages**. Every stage and substage has its own description and dedicated development prompt. The UI track includes **318 screen contracts**; the combined plan includes **1244 acceptance scenarios**.

The sole product baseline is the user-supplied 2.1.0 documentation package. The rejected prototype was not used as a source for any screen, workflow, field, policy or prompt. Original source bytes are retained under [reference/baseline-2.1.0](reference/baseline-2.1.0/START-HERE.md); their manifest and version remain unchanged. This playbook has its own version and does not claim to be a new normative product release.

## Start here

1. Read the [master roadmap](MASTER-ROADMAP.md) and [dependency and scheduling guide](governance/DEPENDENCIES-AND-SCHEDULING.md).
2. Read the [delivery contract](governance/DELIVERY-CONTRACT.md), [financial implementation contract](governance/FINANCIAL-CONTRACT.md) and [UI implementation contract](governance/UI-CONTRACT.md).
3. Review [source conflicts and open contracts](governance/SOURCE-GAPS-AND-DECISIONS.md). Use explicit interim defaults and hold only the affected behavior; do not fill missing business/provider answers by assumption.
4. Start [E0 engineering](engineering/E00/README.md) and [U0 UI foundation](ui/U00/README.md). Open the first ready substage description, complete its contract worksheet, then use its dedicated PROMPT.md.
5. Track implementation in [WORK-PACKAGES.csv](registers/WORK-PACKAGES.csv), source review in [SOURCE-UNITS.csv](registers/SOURCE-UNITS.csv), and executed evidence in [ACCEPTANCE-SCENARIOS.csv](registers/ACCEPTANCE-SCENARIOS.csv).

## Complete stage directory

| Original epic | Engineering description | UI description | Engineering / UI substages |
| --- | --- | --- | --- |
| E0 | [Foundation, documentation baseline and delivery pipeline](engineering/E00/README.md) | [UI foundations and four application architecture](ui/U00/README.md) | 6 / 4 |
| E1 | [Tenancy, historical settings and feature-gate infrastructure](engineering/E01/README.md) | [Tenant context, branding and settings](ui/U01/README.md) | 6 / 5 |
| E2 | [Identity, permissions, approvals and secure evidence](engineering/E02/README.md) | [Authentication, authorization and approvals](ui/U02/README.md) | 7 / 5 |
| E3 | [Exact Money, immutable float ledger and financial safety primitives](engineering/E03/README.md) | [Float, ledger and obligations](ui/U03/README.md) | 9 / 5 |
| E4 | [Agents, hierarchy and versioned payment accounts](engineering/E04/README.md) | [Agents, hierarchy and payment accounts](ui/U04/README.md) | 6 / 5 |
| E5 | [Provider abstraction, FakeProvider, idempotency and durable messaging](engineering/E05/README.md) | [Provider configuration and integration diagnostics](ui/U05/README.md) | 7 / 4 |
| E6 | [Routed deposits, customization, recovery and staff resolution](engineering/E06/README.md) | [Deposits and customization](ui/U06/README.md) | 8 / 5 |
| E7 | [Withdrawals, reason engine, payout protection and exceptions](engineering/E07/README.md) | [Withdrawals, reasons, frozen review and cancellation](ui/U07/README.md) | 10 / 6 |
| E8 | [Manual deposits, funding requests and direct-child float transfers](engineering/E08/README.md) | [Manual deposits, funding and parent transfers](ui/U08/README.md) | 9 / 7 |
| E9 | [Secure checkout sessions, iframe APIs and player journeys](engineering/E09/README.md) | [Complete embedded checkout journeys](ui/U09/README.md) | 6 / 7 |
| E10 | [Live routing, presence and operational eligibility](engineering/E10/README.md) | [Routing, presence and operational availability](ui/U10/README.md) | 6 / 3 |
| E11 | [Realtime synchronization, notifications and tenant Telegram](engineering/E11/README.md) | [Realtime, Manual Refresh, notifications and Telegram](ui/U11/README.md) | 7 / 5 |
| E12 | [Ranking, confidence, overrides and routing weight](engineering/E12/README.md) | [Ranking and performance UI](ui/U12/README.md) | 6 / 4 |
| E13 | [Fraud, risk and governed debt resolution](engineering/E13/README.md) | [Fraud, provider reversal and debt-resolution workspaces](ui/U13/README.md) | 5 / 6 |
| E14 | [Reports, statements, closing and support](engineering/E14/README.md) | [Reporting, statements, support and SaaS business performance](ui/U14/README.md) | 7 / 13 |
| E15 | [Reconciliation, health and operational control](engineering/E15/README.md) | [Health, reconciliation and emergency controls](ui/U15/README.md) | 5 / 5 |
| E16 | [Security, concurrency, resilience and capacity qualification](engineering/E16/README.md) | [UI hardening and full-surface acceptance](ui/U16/README.md) | 6 / 5 |
| E17 | [Evidence-based provider integration and certification](engineering/E17/README.md) | [Provider certification and integration UX](ui/U17/README.md) | 4 / 3 |
| E18 | [Production readiness, cutover and operating handover](engineering/E18/README.md) | [Onboarding, training and production UI readiness](ui/U18/README.md) | 5 / 5 |

## Project controls and inventories

- [Scope, authority and change control](governance/SCOPE-AND-AUTHORITY.md)
- [Delivery roles, readiness and definition of done](governance/DELIVERY-CONTRACT.md)
- [Dependencies, parallel work and scheduling](governance/DEPENDENCIES-AND-SCHEDULING.md)
- [Financial controls and lifecycle extensions](governance/FINANCIAL-CONTRACT.md)
- [Complete UI delivery contract](governance/UI-CONTRACT.md)
- [API, schema, permission and event contract procedure](governance/CONTRACT-REGISTER.md)
- [Source gaps and business/provider decisions](governance/SOURCE-GAPS-AND-DECISIONS.md)
- [Testing and evidence requirements](governance/EVIDENCE-AND-TESTING.md)
- [Security, operations and release readiness](governance/SECURITY-OPERATIONS-RELEASE.md)
- [Maintaining and validating this library](governance/MAINTENANCE.md)
- [Source documents](registers/SOURCE-DOCUMENTS.csv), [source sections](registers/SOURCE-SECTIONS.csv), [source units](registers/SOURCE-UNITS.csv)
- [Screen inventory](registers/SCREEN-INVENTORY.csv), [module ownership](registers/MODULE-OWNERSHIP.csv), [25 financial flows](registers/FINANCIAL-FLOWS.csv), [named races](registers/NAMED-RACES.csv)
- [Validation report](VALIDATION-REPORT.md) and [machine-readable validation](VALIDATION-RESULTS.json)

## Reuse and separately recorded evidence

There are **1244 scenario instances** and **1042 exact distinct scenario texts**. Two shared UI acceptance floors occur on all 102 UI substages (**204 instances**). Each instance retains its own stable test ID and needs evidence for the specific substage and its listed screen contracts. Reusing text never transfers a PASS between screens or substages.

## What the completeness checks establish

The package preserves and allocates **all 160 live baseline documents/fixtures**, indexes **2700 source sections** and **12418 source-text units**, and checks stage/substage/prompt inventories and authored navigation. Counts describe retained text and document artifacts, not completed semantic mappings. Reviewed section mappings and per-document fallback counts appear in `registers/MAPPING-DIAGNOSTICS.json`. Full source retention prevents the planning summaries from becoming the only available requirements.

Section-level allocation is a reviewed navigation queue; document-level fallback is explicitly unreviewed. Neither is requirement-to-code/test traceability or owner acceptance. It does **not** prove every sentence is correctly interpreted or implemented. New source units begin SOURCE_REVIEW_REQUIRED, new work begins PLANNED, and new scenarios begin NOT_RUN. Regeneration preserves existing execution statuses/evidence by stable ID and records definition changes requiring reconciliation. Exact requirement-to-code/test mapping, qualified owner review, actual runtime/browser/load/security results, provider certification and business approval remain future work. Do not treat the library's mechanical validation as software readiness.

## Files and portability

Markdown documents and relative links work after extracting the complete ZIP. CSV registers are UTF-8 and can be imported into a tracker or spreadsheet; empty assignee/estimate/evidence fields are intentionally unfilled, not approved defaults. [templates](templates/README.md) contains reusable evidence, contract and decision records. [authoring](authoring/README.md) contains the structured catalogs, deterministic renderers and verification tools.
