# API, schema, permission and event contract procedure

## Purpose

The source library contains full contracts in some areas and compact endpoint/command catalogs in others. The playbook must expose those differences. A dedicated work-package prompt is not permission to invent missing fields, endpoints or policy. Use the [contract worksheet](../templates/CONTRACT-WORKSHEET.md) for every new/changed API, schema group, event or screen action.

## Contract dimensions

| Dimension | Required decisions and evidence | Source owners |
| --- | --- | --- |
| HTTP/API | Method, canonical route/version/surface, auth derivation, request/response, examples, codes, limits and pagination | api/01–10; external OpenAPI for public contracts |
| Authority | Permission strings, boundaries/roles/overrides, deny precedence, dangerous action, MFA, distinct approvers and payload seal | security/03/13; domain refinements |
| State | Owner state names, allowed transitions, guard conditions, public projections and version/CAS semantics | affected domain and database owner |
| Money | Exact value object/scale, wire strings/currency, rounding point, amount/time basis and adapter fidelity | backend/11; api/01; affected flow/domain |
| Identity/replay | Tenant/lineage scope, response-cache identity, permanent intent/effect/case/receipt identity and mismatch behavior | api/08; backend/04; database sub-owner |
| Schema | Tables/columns/checks/FKs/unique indexes, append-only grants, historical snapshots, migrations and tolerant consumers | database/02–11 |
| Transaction | Admission/event time, canonical locks, pure closure writes, provider journal phases, recovery, audit/outbox | backend/04–07; domain owner |
| Events | Exact names, envelope/version, payload safety, outbox commit, authorization and subscriber convergence | domains/17/21; backend/05 |
| Files | Required metadata, object digest, completion/scan gate, consent, immutable evidence linkage, access and retention | backend/09; security/08; domain workflow |
| UI | Data/actions/states, error interpretation, conflict/retry, responsive/a11y/browser behavior | frontend/01–10; matching API/domain |
| Reports | Immutable source/basis/window, revisions/corrections, as-of/completeness, view/export and retention | domains/20/26; api/02 |
| Operations | Metrics, thresholds/config, detector, failure/incident runbook, owner and support evidence | infrastructure/08/12; operations owners |

## Procedure

1. Locate the precise source section/unit and its normative owner; note audit/errata changes and ambiguities.
2. Create the contract record with explicit proposed values only where the source leaves technical detail open. Label these PROPOSED_TECHNICAL_CONTRACT, not existing API.
3. Validate against source constraints, module ownership, wire-version compatibility, permission/error/event catalogs and migration rules.
4. Have the appropriate engineering/domain/security/database/frontend owners ratify the technical contract. Business liability, external provider behavior and enablement remain with their source-defined decision process.
5. Update the source owner through change control where required and publish machine-readable schema/types/examples to consumers.
6. Write positive/negative/replay/tenant/version/schema tests, then implement backend and UI from that same contract.
7. Link the contract revision and executed evidence to the source units and work package.

## Gaps versus defaults

Use existing safe interim defaults exactly where the decision register supplies them. A disabled capability is a valid implemented default but not completed activation. An unknown provider answer has no inferred default beyond the source's fence. An API route or DTO absent from a compact catalog remains CONTRACT_REQUIRED until ratified. Error/permission/event values already owned elsewhere are reused exactly; do not introduce synonyms.

## Migration and compatibility

Record every consumer of persisted or public values before change. Expand compatible structures, tolerate old/new data/events, enable only after prerequisites, and contract only after evidence that older readers/writers are gone. API wire version remains reconciliation v2 and checkout/callback v1 unless the actual source change process approves a different contract. The playbook's 1.0.0 version is unrelated to API wire version.
