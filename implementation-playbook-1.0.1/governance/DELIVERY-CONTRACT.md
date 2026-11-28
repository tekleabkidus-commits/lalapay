# Delivery roles, readiness and definition of done

## Role ownership

| Role | Accountable contribution | Required evidence |
| --- | --- | --- |
| Product/business owner | Scope, policy and contractual decisions; business launch gates | Versioned decision, authorized consent, effective date and affected configurations |
| Engineering/architecture lead | Module boundaries, dependencies, exact contracts and technical design | Design/contract record, implementation review and architecture checks |
| Backend implementer | Commands, queries, workers, invariants and failure handling | Code, migrations, unit/integration/race evidence and source mapping |
| Database owner | Schema/constraints/grants, lock/admission protocol and migration safety | Real PostgreSQL migration/concurrency/role evidence and schema parity |
| Frontend/UX lead | Four-app screen behavior, typed integration, accessibility and browser operation | Screen contracts, components, state matrix, browser/a11y evidence |
| Security reviewer | Trust boundaries, authorization, secrets/PII and dangerous actions | Threat/control mapping, negative tests, independent assessment and retests |
| QA owner | Reproducible scenarios, source coverage and result integrity | Executable test inventory, seeds, commands, result artifacts and unresolved failures |
| SRE/operations owner | Environment, workers, monitors, recovery, capacity and cutover | Config manifests, measurements, rehearsals, runbooks and staffed response |
| Provider integration owner | Confirmed capabilities and adapter certification | Written provider evidence and actual sandbox scenario results |

These are roles, not fabricated staff assignments. One person may perform several ordinary roles where appropriate, but source separation-of-duties and distinct-approver constraints still apply. Independent/security/business approvals cannot be simulated by a role label in a document.

## Definition of ready for a substage

The implementer has read the description, dedicated prompt, source owner documents and all relevant source sections/units. Preconditions and existing repository constraints are understood. Exact API, database, state, permission, event and error contracts are either ratified or explicitly marked incomplete. The migration/compatibility approach, tests, observability and UI handoff are specified. Necessary predecessor behavior is available. Required policy/provider answers are present for the affected work; otherwise only the permitted stub or disabled mechanism proceeds.

Complete the [contract worksheet](../templates/CONTRACT-WORKSHEET.md), name the implementer and reviewers, and link source units before substantial coding. Routine technical selections are recorded with rationale and verified support; they are not new business policy.

## Implementation sequence inside every work package

1. Inspect existing code, source owners and predecessor evidence; identify exact gaps and current behavior.
2. Fix the contract: input/output schema, guards, versions, errors, state transitions, ownership and applicability of policy gates.
3. Add compatible schema/constraints/indexes/roles and factories before dependent writes.
4. Implement domain/application behavior through owner APIs and shared machinery, with audit and transactional outbox where required.
5. Add typed API and UI integration from the approved contract; implement every meaningful action state and recoverable failure.
6. Run applicable unit/integration/constraint/state/invariant/race/tenant/contract/browser/security/fault checks and record results.
7. Add metrics, detectors, runbook changes, source conformance records and reviewer handoff.
8. Accept only with evidence; leave activation gates separate and explicitly pending where applicable.

## Artifact-specific completion floor

The authoritative [implementation/05](../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) is the full definition of done. This table is a navigation aid and does not replace any source checklist line.

| Artifact | Additional completion requirements |
| --- | --- |
| Backend feature | Owner module boundaries; FormRequest/Policy; tenant query tests; real failure behavior; redacted correlated logs |
| Financial feature | All twelve Spec §43 obligations; numbered flow or source-defined obligation-only transaction; exact arithmetic; one permanent effect; invariant/race/crash/recovery evidence; detector/report classification |
| Migration | EXPAND/TOLERATE/ENABLE/CONTRACT; real upgrade/rollback/lock evidence; grants/immutability; committed schema parity |
| API endpoint | Exact auth, authorization, validation, request/response, versions, idempotency, codes, bounds, examples and typed consumer; tenant/permission/replay tests |
| Worker | Tenant binding; duplicate/restart safety; retry/backoff/dead-letter; no silent loss; queue isolation and metrics |
| Realtime event | Owner envelope; commit-coupled outbox; channel authorization; duplicate/out-of-order/reconnect convergence |
| Report | Immutable source map; basis/currency/window labels; view/export rights; exact totals; source history; capture/revision/notice contracts where applicable |
| Fraud rule | Complete signal definition and source; threshold/false-positive fixtures; permitted consequences only; case/health linkage |
| UI | Source-owned screen/actions/states; typed API; permission/MFA/approval/conflict/recovery behavior; responsive/a11y/browser evidence; no client financial authority |
| Provider adapter | Full source §44 and sandbox certification; evidenced capability semantics; restrictive combinations; secret/log/scale fidelity |
| Infrastructure/operations | Verified platform support; isolated config/secrets/data; measured capacity; monitored recovery; restore and operator drill evidence |

## Review and acceptance

Use the source code-review checklist for applicable artifact types. A source-mapping check supplements, rather than replaces, code review. The reviewer verifies tests exercise behavior and failure cases rather than mirror implementation. An execution log must identify actual command, commit, configuration, environment, data shape and output. Financial/concurrency/load claims require appropriate runtime evidence. Unrun tests remain NOT_RUN.

Full epic acceptance requires paired engineering/UI integration and the applicable source exit criteria. A backend-ready handoff can unblock frontend work without falsely closing the epic. Source-defined policy/provider/capacity enablement remains an independent decision after implementation verification. A pending disabled feature is tracked as pending, not removed from scope or silently accepted.

## Evidence record

Use [WORK-PACKAGE-EVIDENCE.md](../templates/WORK-PACKAGE-EVIDENCE.md). Record source units, changed files, tests, screenshots where relevant, security/race results, migration/rollback, runbooks, deviations and reviewer decisions. Never fabricate a successful review, human approver, provider certification or real-money result.
