# Source gaps, decisions and implementation fences

## Why this register exists

Detailed planning cannot truthfully eliminate unknown source contracts, business policy or provider behavior. This register exposes them so implementers can continue independent work without bypassing the affected controls. It supplements the complete frozen [open decision register](../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md), [business readiness register](../reference/baseline-2.1.0/docs-external/business/96-BUSINESS-READINESS.md) and [source-unit review queue](../registers/SOURCE-UNITS.csv). All original rows remain in scope, not only the highlights below.

## Source discrepancies identified during planning

| Issue | Source tension | Controlling interpretation and work |
| --- | --- | --- |
| Expired checkout authority | frontend/05 §5 suggests lookup by public reference; domains/18 §2 forbids public-ref-only status polling after session end | Follow domains/18: fresh authorized session or tenant UI. U9/E9 must not create a public-reference bypass; reconcile UX wording through owner change control |
| Support notes | domains/22 describes lookup as read-only while also requiring a case-note affordance; compact api/05 lookup contract lacks a precise note endpoint | Keep financial lookup read-only. An append-only note action needs an explicit authorized case-note contract before integration; no invented endpoint or financial mutation |
| Internal route prefix | api/03 feature-boundary addendum is less explicit about /v1 than its general route convention | Ratify exact canonical route in the API owner and generated contract before binding UI or creating duplicate aliases |
| Shared Money placement | backend/02 initial layout and later addendum name different shared-kernel locations | Follow backend/11's owner placement and reconcile explanatory scaffolding; do not implement two money kernels |
| Compact staff API groups | api/03–05 contain endpoint/command catalogs whose every DTO/detail is not fully spelled out | Use CONTRACT_REQUIRED records, owner-reviewed schema and generated consumer types before live integration |
| Core versus later financial extensions | Original E3 precedes hierarchy but later transfer/write-off work needs later modules | Keep E3 core independent; E8 transfer and E13 debt orchestration invoke owner primitives after their own prerequisites. Preserve paired-transaction/obligation ownership |
| Funding lock-order wording | domains/29 §5 contains account-before-request wording, while backend/04 §5 and the later domains/29 addendum require request before account | Follow canonical backend/04 admission/advisory gates → funding request → account → subordinate approval order. Reconcile the earlier consumer wording and test concurrent execution |
| Deposit confirmation endpoint shape | domains/08 implementation note suggests a single confirmation endpoint; api/04 lists separate exact/custom routes | Preserve the owning public API catalog and ratify exact contracts; both routes may share the internal guarded confirmation service |
| Protected reason count | Older domains/11 prose says five, while its authoritative set plus later system-reason addenda contains eight | Seed and validate the complete owner set including all addenda. Do not use the stale prose count to omit protected system reasons |
| Linked manual recovery eligibility | domains/09 §5.5 names EXPIRED/PNF linkage while the later domains/07 addition routes FAILED_PROVIDER to linked manual recovery under supersede policy | Reconcile the domain/registry owners before enabling that branch. Do not silently widen eligibility or create an unlinked workaround; preserve the documented failure/recovery case and its decision evidence |

These are concrete findings, not an assertion that no other source conflict exists. Each source unit remains subject to qualified review. The library's summaries follow the identified owner where authority is clear; unresolved exact contracts remain explicit work.

## Source workflow distinctions that must not be flattened

Funding proof upload completion gates submission; the exact scan/clean-proof conditions gate review/execution as domains/29 specifies. Do not apply a generic all-files-must-be-clean-before-submission rule to every workflow. Mandatory evidence workflows fail closed at their documented gate; optional-proof payment behavior remains as specified during storage failure.

Checkout no-agent retry requires the owner-defined fresh session/new request. A consumed session is not recycled to create new intent. Session expiry and live transaction status lifetime are separate authorities. Generic approval states, independent case states and payment CANCELLED are not interchangeable vocabulary.

## Business and external fences

| Source item | Safe development posture | Required before affected activation |
| --- | --- | --- |
| D-50.10 / Paydrom confirmation | Generic interfaces, FakeProvider and evidence-questionnaire preparation | Written provider contracts, mapped semantics, implemented adapter and sandbox certification |
| DEC-025 write-off | Build the source-defined mechanism behind disabled effective policy | Independently approved loss-policy evidence and authorized party consent |
| DEC-025 later full external recovery | Separate disabled recovery policy; observations remain evidence | Approved full-recovery policy, actual full receipt, authorized recipient, sealed evidence and distinct approvals |
| Partial debt collection / disputed receipt replacement | Disabled; preserve observations/review evidence | Separately specified and approved policy/contract; no invented implementation |
| DEC-026 parent/direct-child transfers | Build only the documented controlled mechanism | Required hierarchy, exact limits/policy, permissions, FeatureGate, evidence and measured financial correctness |
| DEC-027 commercial metrics | Operational metrics independent; commercial NOT_CONFIGURED/null | Approved pricing, contract/billing/receipt sources and source completeness |
| DEC-024 and 2.1 capture qualification | Implement writer/capture protocol and measured qualification harness | Required per-tier row/byte policy, largest supported complete-scope measurements and watchdog/fairness evidence |
| DEC-013 and operational targets | Parameterize proposed envelopes; label interim values | Owner-confirmed inputs and actual performance/restore evidence |
| Source B-items | Draft requirements and assign accountable roles | Qualified business/contract/operational evidence for the specific onboarding, first-transaction and go-live gates |

A waiting provider or policy does not stop repository setup, tenant isolation, authentication, source conformance checks or other independent work. It also does not authorize the gated behavior. Every decision resolution needs source references, authorized owner, exact chosen behavior, effective policy/version and all affected code/UI/test/config/document updates.

## Platform verification

Carry every infrastructure/01 V-register item and later referenced V11/V12 additions into E0/E16/E18 readiness: worker commands/pools, deploy ordering, PostgreSQL/pooler/session/PITR/replica support, Redis policy, realtime hosting, secrets, internal networking, scheduler guarantees, observability and complete capture/cancellation runtime behavior. Verify exact current service/runtime support at implementation time from official evidence. A source statement marked VERIFY remains unverified here.

## UI author's detailed discrepancy notes


### UI-GAP-001

**Sources:** frontend/05; domains/18; api/06

**Discrepancy:** frontend/05 §5 suggests expired-session live-transaction status via public-ref lookup; domains/18 §2 explicitly requires fresh authorized session or tenant UI after session end and forbids public-ref-only polling.

**Controlling owner:** domains/18

**Safe plan:** Require fresh authorized status session or return to tenant UI. Amend consumer wording through change control before integration. Public references remain identifiers, never authorization.

**Affected stages:** U9; U17


### UI-GAP-002

**Sources:** domains/22; api/05

**Discrepancy:** domains/22 calls support lookup read-only/no mutations yet mandates append-only audited case notes. api/05 lookup catalog does not specify note mutation route, DTO or exact note permission.

**Controlling owner:** domains/22 for capability; api/05 and security/03/13 for ratified contract

**Safe plan:** Keep all financial actions outside lookup. Design append-only notes as a contract-pending capability; agree scoped route, permission, versions, audit and evidence rules before live integration.

**Affected stages:** U14


### UI-GAP-003

**Sources:** api/03; domains/28

**Discrepancy:** api/03 SaaS catalog declares /saas/v1 prefix, but feature-boundary addendum spells GET/PUT /saas/tenants/{ref}/feature-boundaries without /v1.

**Controlling owner:** api/03

**Safe plan:** Ratify one canonical path in API schema and generated client; do not infer/call either spelling from UI documentation.

**Affected stages:** U1


### UI-GAP-004

**Sources:** api/03; api/04; api/05; frontend/02; frontend/03; frontend/04

**Discrepancy:** Several API catalogs specify compact groups instead of exact routes, field schemas, pagination/errors and permission mappings (identity/security/configuration/report catalogs/ranking simulation/operational diagnostics among them).

**Controlling owner:** api/03–05 and security/03/13

**Safe plan:** Track each screen field/action against source owner and complete reviewed schema/OpenAPI before live client generation. Mock-contract design may proceed labeled provisional; no invented endpoint/permission is normative.

**Affected stages:** U0; U1; U2; U3; U4; U5; U6; U7; U8; U9; U10; U11; U12; U13; U14; U15; U16; U17; U18


### UI-GAP-005

**Sources:** frontend/02; domains/08; api/04; frontend/08

**Discrepancy:** Customization UI requires live consequence lines while frontend/08 prohibits client monetary arithmetic. api/04 lists confirm-custom but does not explicitly define a separate server preview DTO/route.

**Controlling owner:** domains/08 for consequence semantics; api/04 for exact projection

**Safe plan:** Ratify server-provided consequence projection or preview contract, including versions, before live rendering. Keep any design numbers synthetic and labeled; never compute authoritative financial preview locally.

**Affected stages:** U6


### UI-GAP-006

**Sources:** frontend/02; domains/31; api/04

**Discrepancy:** Transfer owner defines private signed preview/impact version binding, but compact transfer endpoint contract does not fully spell preview refresh shape after stale impact on an immutable draft.

**Controlling owner:** domains/31; api/04 exact DTO

**Safe plan:** Ratify draft/read/confirm preview refresh fields and token lifecycle; never invent an extra preview route or expose private obligation/account versions as product data. Changed consequences need explicit reconfirmation.

**Affected stages:** U8


### UI-GAP-007

**Sources:** frontend/02; api/04; api/02; domains/20; domains/26

**Discrepancy:** Own-agent daily statement UX adopts OPEN/CLOSING/FINAL semantics while api/02 owns provider credential-lineage statements and domains/26 excludes its all-agent control artifact from public provider API. Exact own-agent publication DTO/scope is compact in api/04.

**Controlling owner:** api/04 own-agent entitlement; domains/20 publication semantics

**Safe plan:** Define own-account statement publication contract explicitly; reuse proven publication semantics without treating a provider lineage or all-agent control report as the agent entitlement.

**Affected stages:** U3; U14


### UI-GAP-008

**Sources:** implementation/01; domains/14; 98

**Discrepancy:** Roadmap names ranking simulation and run-now default override-clearing behavior; domain/API catalogs are more compact for simulation and emphasize next scheduled-run expiry.

**Controlling owner:** domains/14 plus current 98 decision; api/05 exact contract

**Safe plan:** Record agreed run-now override policy and explicit simulation read-only contract before enabling those controls; simulations never mutate ranks and published history stays immutable.

**Affected stages:** U12


### UI-GAP-009

**Sources:** domains/05; security/03; api/05; spec/agent_payment_platform_authoritative_v4_4_Final

**Discrepancy:** Spec §24/domains/05 require manual externally calculated typed commission credit and security/03 registers commission.view/post; compact frontend/api catalogs omit a full commission screen and explicit request/period/batch contract.

**Controlling owner:** domains/05 §6.6 and Spec §24; api/05 exact command contract

**Safe plan:** Add a bounded manual commission review/history/report UI task and ratify exact command/period identity before integration. No automatic commission calculation engine or invented route.

**Affected stages:** U3; U14



## Resolution record

Use [DECISION-RECORD.md](../templates/DECISION-RECORD.md). Record whether the decision is a source clarification, technical contract, business policy, provider confirmation or enablement approval; these have different owners. Keep affected tasks and UI actions pending as needed, and rerun source/link/dependency checks after the plan changes. Do not treat an empty response or elapsed time as approval.
