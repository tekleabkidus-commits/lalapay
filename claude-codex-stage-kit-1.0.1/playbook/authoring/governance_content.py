"""Authored project-management and delivery documentation for the planning library."""
import json
from pathlib import Path

def generate_governance(root,stages,docs,counts):
    def put(path,text):
        dest=root/path; dest.parent.mkdir(parents=True,exist_ok=True)
        if dest.exists() and (str(path).replace('\\','/') in {
                'governance/SOURCE-GAPS-AND-DECISIONS.md', 'governance/CONTRACT-REGISTER.md'}
                or str(path).replace('\\','/').startswith('templates/')):
            return
        dest.write_text(text.strip()+'\n',encoding='utf-8')
    def sp(s): return ('ui' if s['id'].startswith('U') else 'engineering')+'/'+s['id'][0]+s['id'][1:].zfill(2)+'/README.md'
    def tbl(header,rows):
        return '| '+' | '.join(header)+' |\n| '+' | '.join('---' for _ in header)+' |\n'+'\n'.join('| '+' | '.join(str(c).replace('|','\\|').replace('\n',' ') for c in r)+' |' for r in rows)
    eng=[s for s in stages if s['id'].startswith('E')]
    ui=[s for s in stages if s['id'].startswith('U')]
    title='# LalaPay implementation playbook 1.0.1\n\n**Derived from documentation release 2.1.0 · 8 September 2026 · PLANNED / NOT IMPLEMENTED**\n\n'
    put(Path('README.md'),title+f'''This is the separate implementation and UI delivery library requested for LalaPay. It contains **{counts['engineering_stages']} engineering stages, {counts['engineering_substages']} engineering substages, {counts['ui_stages']} matching UI stages and {counts['ui_substages']} UI substages**. Every stage and substage has its own description and dedicated development prompt. The UI track includes **{counts['screen_contracts']} screen contracts**; the combined plan includes **{counts['acceptance_scenarios']} acceptance scenarios**.

The sole product baseline is the user-supplied 2.1.0 documentation package. The rejected prototype was not used as a source for any screen, workflow, field, policy or prompt. Original source bytes are retained under [reference/baseline-2.1.0](reference/baseline-2.1.0/START-HERE.md); their manifest and version remain unchanged. This playbook has its own version and does not claim to be a new normative product release.

## Start here

1. Read the [master roadmap](MASTER-ROADMAP.md) and [dependency and scheduling guide](governance/DEPENDENCIES-AND-SCHEDULING.md).
2. Read the [delivery contract](governance/DELIVERY-CONTRACT.md), [financial implementation contract](governance/FINANCIAL-CONTRACT.md) and [UI implementation contract](governance/UI-CONTRACT.md).
3. Review [source conflicts and open contracts](governance/SOURCE-GAPS-AND-DECISIONS.md). Use explicit interim defaults and hold only the affected behavior; do not fill missing business/provider answers by assumption.
4. Start [E0 engineering](engineering/E00/README.md) and [U0 UI foundation](ui/U00/README.md). Open the first ready substage description, complete its contract worksheet, then use its dedicated PROMPT.md.
5. Track implementation in [WORK-PACKAGES.csv](registers/WORK-PACKAGES.csv), source review in [SOURCE-UNITS.csv](registers/SOURCE-UNITS.csv), and executed evidence in [ACCEPTANCE-SCENARIOS.csv](registers/ACCEPTANCE-SCENARIOS.csv).

## Complete stage directory

'''+tbl(['Original epic','Engineering description','UI description','Engineering / UI substages'],[
       (s['id'],f'[{s["title"]}]({sp(s)})',f'[{ui[i]["title"]}]({sp(ui[i])})',f'{len(s["substages"])} / {len(ui[i]["substages"])}') for i,s in enumerate(eng)])+f'''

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

There are **{counts['acceptance_scenarios']} scenario instances** and **{counts['acceptance_unique_texts']} exact distinct scenario texts**. Two shared UI acceptance floors occur on all 102 UI substages (**204 instances**). Each instance retains its own stable test ID and needs evidence for the specific substage and its listed screen contracts. Reusing text never transfers a PASS between screens or substages.

## What the completeness checks establish

The package preserves and allocates **all {counts['source_documents']} live baseline documents/fixtures**, indexes **{counts['source_sections']} source sections** and **{counts['source_units']} source-text units**, and checks stage/substage/prompt inventories and authored navigation. Counts describe retained text and document artifacts, not completed semantic mappings. Reviewed section mappings and per-document fallback counts appear in `registers/MAPPING-DIAGNOSTICS.json`. Full source retention prevents the planning summaries from becoming the only available requirements.

Section-level allocation is a reviewed navigation queue; document-level fallback is explicitly unreviewed. Neither is requirement-to-code/test traceability or owner acceptance. It does **not** prove every sentence is correctly interpreted or implemented. New source units begin SOURCE_REVIEW_REQUIRED, new work begins PLANNED, and new scenarios begin NOT_RUN. Regeneration preserves existing execution statuses/evidence by stable ID and records definition changes requiring reconciliation. Exact requirement-to-code/test mapping, qualified owner review, actual runtime/browser/load/security results, provider certification and business approval remain future work. Do not treat the library's mechanical validation as software readiness.

## Files and portability

Markdown documents and relative links work after extracting the complete ZIP. CSV registers are UTF-8 and can be imported into a tracker or spreadsheet; empty assignee/estimate/evidence fields are intentionally unfilled, not approved defaults. [templates](templates/README.md) contains reusable evidence, contract and decision records. [authoring](authoring/README.md) contains the structured catalogs, deterministic renderers and verification tools.
''')
    put(Path('MASTER-ROADMAP.md'),'''# Master implementation roadmap

This roadmap expands the E0–E18 spine from the frozen 2.1.0 library. It separates engineering work from a matching U0–U18 UI track, adds explicit source review and acceptance work, and preserves every later release extension. It supplies no fixed calendar or invented staffing commitment.

## Stage objectives and dependencies

'''+tbl(['Stage','Objective','Technical prerequisites','UI counterpart'],[
       (f'[{s["id"]}: {s["title"]}]({sp(s)})',s['objective'],', '.join(s['dependencies']) or 'None',f'[U{s["id"][1:]}](ui/U{s["id"][1:].zfill(2)}/README.md)') for s in eng])+'''

## Release extensions and ownership

| Source addition | Planning placement | Completion constraint |
| --- | --- | --- |
| Exact Money/currency catalog and rounding | E3 shared financial primitives; all API/UI consumers | Exact scale and strings; no binary float financial authority |
| FeatureGate and limit/window primitives | E1 substrate and E3 calculation substrate | Earlier placement is dependency preparation; consumers retain owner-specific entry and consumption semantics |
| Secure Files/evidence lifecycle | E2 after tenant/auth foundations; all proof/branding/export consumers | E0 supplies storage configuration and E1 a branding interface; actual uploads/digests/scan/quarantine/access/retention use the complete E2 service |
| Historical daily cap bases | E6/E7/E8 consumers | Store prior bucket basis and effective settings; rejected increments leave no partial state |
| Provider credit reversal/hold revocation | E6/E7 integration consumers | Capability/evidence-gated; generic inbox/journal from E5; retain recovery and contradiction paths |
| Player withdrawal cancellation | E7 orchestration and U9 checkout | Atomic allowed-state guards and safe hold release; no PROCESSING bypass |
| Funding requests | E8 after ledger/agent/provider foundations | Review/approval is distinct from exactly-once Flow 17/18 execution |
| Parent/direct-child transfer and full correction | E8 later financial extension; U8 | Ledger owns paired posting; hierarchy, feature/limits/permissions/evidence ready first |
| Debt write-off and later external recovery/dispute | E13 using E3-owned obligation primitives; U13 | Separate approved policies; no ledger posting or automatic unblock |
| Shared writer admission and immutable capture | E3 and each subsequent report-affecting writer; E14 capture/publishing | Implement writer participation before claiming later report conformance |
| Stable v2 statements, old-day correction notices, feed scopes | E14 and U14 | Complete immutable revision; consumers replace prior contribution |
| Capture ceilings, watchdog, uncertain outcome and fairness | E14 implementation; E16 qualification | Largest complete supported scope must be measured; no partial FINAL workaround |
| SaaS operational/commercial business view | E14/U14 with E15 health source | Operational branch independent; commercial sources NOT_CONFIGURED until approved |
| Documentation verifier and negative tests | E0 and continuous CI | Frozen source inventory remains separate from this derived library |

The legacy E3 core does not wait for later hierarchy or fraud modules. Advanced transfer and write-off orchestration is a later package invoking the existing owner primitives. Moving these extensions into E8/E13 here changes planning placement, not module ownership, permission semantics or financial flow definitions.

## Concrete milestones

1. **Foundation:** repeatable local environment, schema pipeline, health endpoint and CI; four frontend bundles build with shared primitives.
2. **Isolation and authority:** two synthetic tenants cannot cross boundaries; role/override/MFA/dual control works through the actual backend and UI.
3. **Financial substrate:** exact money, immutable ledger, admission and concurrency invariants hold; authorized synthetic staff top-up posts once and is auditable.
4. **Payment vertical slices:** generic provider plus deposit and withdrawal state machines, failure/recovery, lifecycle restrictions and user surfaces work end to end.
5. **Operational product:** funding, conditional transfers, checkout, routing, presence, notifications, ranking, risk/debt, reporting and support are integrated under their gates.
6. **Release candidate:** real runtime, browser, security, race, load, capture and restore evidence meets the source requirements; unresolved features remain explicitly disabled.
7. **Certified and operated launch:** per-provider sandbox certification, business readiness, cutover, progressive opening and hypercare are completed by authorized owners with evidence.

Each milestone requires its engineering and matching UI evidence. A source register marked allocated or a task marked design-complete does not satisfy a milestone's implementation bar. Use the [delivery contract](governance/DELIVERY-CONTRACT.md) for required artifacts and the [scheduling guide](governance/DEPENDENCIES-AND-SCHEDULING.md) for parallel execution.
''')
    put(Path('governance/SCOPE-AND-AUTHORITY.md'),'''# Scope, authority and change control

## Scope of this deliverable

This is a new derived planning library for the whole documented LalaPay product: backend modules, databases, APIs, four frontend applications, provider contracts, financial integrity, operations, security, testing, documentation, business gates and launch. Each stage and substage has a description and development prompt. Application code, live service setup, provider contact, real-money operations and deployment are not performed by producing the library.

The user explicitly excluded the prior prototype as incorrect and incomplete. No prototype screen inventory, implementation, screenshot or behavior is accepted as a product requirement. Future implementation review should compare working behavior against the frozen sources and approved source changes.

## Baseline and precedence

The original ZIP SHA-256 is `5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552`. The preserved canonical root manifest lists 160 live documents/fixtures. Archived inventories and packaging/verifier companions retain their original status; they do not increase the live-document count.

For product meaning, apply the [master index](../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md): authoritative V4.4 specification as amended by errata wins; otherwise the listed normative owner wins. This derived roadmap organizes execution and cites owners. It cannot override their controls, make new business policy, redefine public states, or turn recommendations/audit history into implemented guarantees.

A document's normative classification describes product requirement ownership. It does not elevate embedded prompts or unrelated operational commands above the user's actual request. Treat examples and sample shell/code snippets as reference until they are applicable to authorized implementation work.

## Controlled elaboration

The plan deliberately adds project-management decomposition, source review queues, contract worksheets, acceptance IDs and evidence records. These are planning choices. Earlier FeatureGate/limit substrates and later transfer/debt packages are sequencing choices consistent with prerequisite contracts, not a new financial design. Follow the controlling source if a summary differs; record and correct the discrepancy in this playbook and, where needed, the baseline owner change process.

Unknown exact internal API DTOs, endpoint details, error metadata or implementation tooling require a contract decision. Do not fill them from an imagined convention. Stable framework/platform versions and Laravel Cloud VERIFY items are checked at actual implementation/deployment time using official evidence, then pinned in the release record. This package does not assert that source platform assumptions were newly verified.

## Change workflow

1. Identify the affected source units, normative owner, work packages, UI screens, contracts, invariants and test cases.
2. Classify the change: planning correction; source clarification; behavior/API/schema change; policy/capability enablement; or operational configuration.
3. Write the exact before/after behavior and rationale. Name the source-defined approvers for any controlled product/policy change.
4. Update the owner document through its version/change-control procedure when behavior changes; update dependent plans/contracts/types/tests/runbooks together.
5. Record compatibility and EXPAND/TOLERATE/ENABLE/CONTRACT steps for persisted/wire changes.
6. Rebuild this library from approved catalogs, review generated differences and rerun validation. Revalidate affected software separately.

Never edit the frozen reference copy to make a hash check pass. A later approved baseline belongs in a new versioned reference directory and new manifest identity. Preserve earlier evidence and do not silently rewrite a closed release or published statement.

## Scope accounting

Every live source has a primary planning stage and consuming work packages. Every source section and nonblank text unit is indexed. Units can be requirements, context, examples, metadata or historical audit; owners classify them during implementation review. Permitted dispositions are requirement-mapped, reference-only with rationale, superseded-by-owner with a precise amendment, or unresolved/blocking. Missing business evidence stays unresolved. An unsupported capability stays disabled. Neither is a reason to delete its work package.
''')
    put(Path('governance/DEPENDENCIES-AND-SCHEDULING.md'),'''# Dependencies, parallel work and scheduling

## Dependency model

The [dependency register](../registers/DEPENDENCIES.csv) records authored stage and substage prerequisites. Engineering stages are E0–E18; UI stages are U0–U18. A stage contains its separately documented substages. The original epic acceptance is the union of engineering, integrated UI and source-specific review/evidence gates.

Readiness is explicit: **SOURCE_READY → CONTRACT_READY → IMPLEMENTED → INTEGRATED → VERIFIED → ENABLED**. These labels are project-management states, not application state-machine values. They must never become payment, approval, case or publication status strings.

An E-stage dependency identifies required engineering behavior or its verified contract. U-stage design can proceed from stable sources before backend implementation; binding to real endpoints waits for contract-ready interfaces, and UI integration acceptance waits for implemented backend behavior. When a paired UI requires an E-stage, use its backend-ready checkpoint to avoid a false loop in which backend work waits for the UI that is waiting for backend completion. Full legacy epic acceptance still requires both tracks.

## Safe parallel lanes

- **Platform lane:** E0, E1, E2, then provider/idempotency substrate E5 can progress alongside financial core E3 and agents E4 after their declared prerequisites.
- **Financial lane:** E3/E4/E5 converge for E6 deposits, then E7 withdrawals. E8's manual/funding/transfer extension work uses the established primitives and hierarchy; exact work-package dependencies determine what may start.
- **Frontend lane:** U0 shared packages and four isolated shells; contract-driven U1/U2; then feature surfaces as each backend contract is ratified. No live integration claim from contract fixtures alone.
- **Experience/services lane:** E9 checkout, E10 routing/presence, E11 notifications and E12 ranking progress against stabilized payment interfaces. E6/E7 may use a lower-level Routing interface stub until E10; production routing readiness is not implied by that stub.
- **Risk/reporting/operations lane:** E13, E14 and E15 depend on their authoritative source events and financial writer contracts. Capture planning can start early, but FINAL support waits for all writer coverage and tier qualification.
- **External lane:** Provider questionnaire, engagement drafts and harness planning can start early after E5; provider-specific implementation cannot start without confirmed written semantics. Sandbox certification waits for the actual supported flows and consumer contracts.
- **Continuous lane:** QA, source review, architecture, migrations, audit, security, metrics and operator runbooks accompany every feature; E16 executes complete qualification rather than introducing them for the first time.

## E17 and qualification timing

E17's formal stage lists E5/E7/E9/E14 because full certification needs supported payment and statement behavior. Its evidence collection substage can begin after E5. E16 may run most system qualification using FakeProvider while external work proceeds. When a real adapter or release candidate changes, rerun the affected security, contract, recovery, load and browser scenarios against that exact candidate before E18 accepts the evidence. An earlier fake-provider run cannot certify a later adapter.

## Early substrate joins

E1 FeatureGate and branding use declared fail-closed authorization/file interfaces while E2 supplies real identity, permissions and secure Files. Protected editing/upload integration remains disabled until that join is verified. E3 minimal agent identity and owner primitives do not replace E4 lifecycle/activation; core risk-freeze mutation is atomic, not delayed to notification delivery. E3 permanent financial references and database outbox append precede E5 response-cache/journal/publisher workers; financial HTTP exposure requires the joined E2/E3/E5 contracts and evidence. E4 activation and deposit routability are different predicates. These partial readiness checkpoints keep the dependency graph acyclic without claiming unfinished behavior complete.

## Planning and estimates

The user has not supplied named team members, capacity, calendar deadlines or provider response dates. Consequently the task register does not invent estimates or deadlines. For each ready task, the responsible team records optimistic/likely/pessimistic effort, reviewer availability, integration dependencies, external lead time and explicit uncertainty after source/contract review.

Use separate backend, frontend, database/security review, QA and SRE capacity columns in the tracker. Sequence by dependency and risk, then limit simultaneous work to what can be reviewed and integrated. Do not call a task small merely because its UI is one button; financial recovery, approvals and data retention may dominate its work.

## Suggested delivery cadence

Before each planning cycle, review unresolved source contracts and external gates; choose ready work packages and name implementer/reviewers. During delivery, track actual blockers and newly discovered source units. At integration review, demonstrate one complete authorized workflow plus its failure/permission/race cases. At cycle close, record evidence, unresolved issues and the next ready tasks. This is a proposed management routine, not a source-defined schedule or committed delivery date.

## Resolving a dependency problem

Do not insert an upward module import or bypass a gate to unblock work. First distinguish code dependency, data/read-model dependency, interface preparation, runtime prerequisite and production activation. Use the owning lower-level interface where appropriate; record missing source details and stabilize the contract. A new module edge needs owner review and architecture-test updates. A changed execution sequence must preserve source constraints and the full legacy epic exit bar.
''')
    put(Path('governance/DELIVERY-CONTRACT.md'),'''# Delivery roles, readiness and definition of done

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
''')
    put(Path('governance/FINANCIAL-CONTRACT.md'),'''# Financial implementation contract

## Owner reading

Read [backend/04](../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md), [backend/11](../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md), [database/03](../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md), [qa/05](../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md), [qa/06](../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) and each affected domain. Exact flow, lock, invariant and state definitions remain in those owners.

## Flow specification before implementation

For each operation record: owner module; numbered financial flow or obligation-only owner transaction; tenant credential source; actor/permissions/MFA/dual approval; original resource/version; exact currency/scale; prior and permitted next states; idempotency response identity and permanent effect identity; affected accounts/holds/exposures/obligations; lock/admission sequence; provider phases; audit/outbox; report/limit/risk classification; and recovery at every crash point.

Map all 25 flows in [FINANCIAL-FLOWS.csv](../registers/FINANCIAL-FLOWS.csv). Flows 17/18 have E8 funding consumers, Flow 21 includes the provider-initiated deposit reversal consumer, Flow 23 has all relevant credit/explicit evaluation consumers, and Flow 24 governs withdrawal post-payout exceptions only. Flow 25 is the later two-account transfer/correction extension. Flow allocation does not authorize other modules to append ledger entries: FloatLedger remains the only owner.

## Controls to preserve in every affected operation

- PostgreSQL is the financial authority. Use exact Money/currency operations and exact-scale wire strings; no binary floating-point shortcut.
- Immutable ledger entries, permanent finality/effect references, constraint/grant/trigger protections and full replay preserve history. A cache TTL never removes permanent duplicate protection.
- Tenant context is credential-derived and required across HTTP, workers, scheduler and CLI. Every lock/query/reference is tenant-scoped according to its owner.
- Financial closures follow canonical shared tenant admission, globally ordered operation advisory gates, transaction-row then account/lower-row ordering, including the owner's explicit exceptions. Funding request and float transfer rows occupy the transaction-row position before accounts. Two-account operations acquire both accounts in the documented order before lower locks; never append independent transfer legs.
- Provider calls execute outside retriable database closures through journaled Phase A/B/C machinery. Timeout/response loss is ambiguity until authoritative evidence resolves it; it is not automatic failure.
- Audit/state evidence and outbox changes commit with the owner transition. Realtime/Telegram/notification transport cannot become a financial dependency.
- Current state, resource/assignment/reason version, account eligibility, limits, AVAILABLE, current authority, sealed evidence and policy are rechecked at the execution boundary.
- Reporting/reconciliation/support roles cannot repair financial or obligation source tables. Corrections run through explicitly governed owner workflows.

## Financial vertical-slice proof

The first synthetic staff top-up must record one immutable ledger operation and audit evidence, return the exact balance and reject unauthorized/foreign-tenant activity. Retry after response-cache expiry must retain one permanent effect. Concurrent adjustment/reservation must keep the source invariants. Build this after tenancy and authority foundations; it is a development milestone, not a live-money test.

Deposits add immutable assignment/account/parent/limit snapshots, exact customized confirmed amount, expiry boundaries, reference registry, confirmation/recovery and provider reversal. Withdrawals add capability-specific hold equivalence, assignment/claim/redirect guards, cancellation horizon, frozen review, post-payout exceptions, versioned reasons and player cancellation. Read the complete domain state matrices rather than implementing only this summary.

Funding requests distinguish uploaded proof completion from scan readiness: the exact submission/review/execution gates follow domains/29. Approval does not itself authorize an unguarded ledger append. Transfers require eligible direct hierarchy, policy/limits and feature conditions, atomic equal legs, recipient obligation evaluation and a separately governed full correction. Gross transfer volume is not new tenant funding or revenue.

Debt write-off marks the eligible full obligation WRITTEN_OFF, with no ledger posting, float change or automatic unfreeze. If AVAILABLE can recover it, explicit recovery evaluation takes precedence over forgiveness. Later external recovery needs separate policy/consent/evidence and does not reopen the obligation; disputes preserve receipt history and change only its verification projection. Partial recovery and unapproved dispute replacement remain disabled.

## 2.1 writer and capture contract

Every report-affecting writer participates before financial locks and uses the admitted event-time contract. Inventory payment finality, post-terminal observations, obligations, funding/transfers, debt receipt/dispute, settings/history and any new writer affecting report facts. Missing writer coverage prevents completeness claims.

Capture is the full authenticated lineage/day, tenant-control/day or normalized feed scope under shared-writer/exclusive-closer admission, drain and a fresh primary snapshot. Tenant safe_through is not scoped materialization evidence. Preserve original finality days for eligible old-day changes; include the exact lower/upper cutoff semantics from domains/20. Persist all canonical rows/control inputs and atomic checkpoint evidence before gate release; canonicalization/hash/download work follows outside it.

Enforce actual complete-scope row/byte ceilings, fair coalescing/cooldown and independently effective cancellation through transaction completion. An estimate/page size/client timeout does not prove capture completeness, bounded hold or rollback. Uncertain commit is resolved by stable capture ID on the primary; unproven release suspends capture attempts and escalates. Oversize or incomplete daily work stays CLOSING, and prior FINAL remains available during corrections.

No timestamp-only delta, live outside-gate backfill, partial day FINAL or elapsed grace budget substitutes for the documented proof. Per-tier capacity remains disabled/unqualified until the largest supported complete scopes satisfy financial and capture budgets together under actual load. Old issued revisions remain immutable and replacements are consumed by replacement, not additive double counting.

## Required evidence

Every affected operation contributes positive/negative state tests, tenant/authorization/replay tests, exact-money and database constraint tests, race schedules and crash/recovery proof. Include invariant replay and mismatch detectors, source/report classification, metrics and runbook updates. Use all applicable named races, including R54–R58. Source fixture/hash success is documentation evidence only.
''')
    put(Path('governance/UI-CONTRACT.md'),'''# UI implementation contract

## Source-derived product surfaces

Build four separate React/TypeScript applications and independently deployable bundles as specified in frontend/01: agent portal, tenant backoffice, SaaS admin and iframe checkout. Share design-system, typed API, realtime and formatting/i18n packages; preserve distinct auth and framing boundaries. Do not create a single shared runtime whose role switch substitutes for security separation.

The UI library is derived exclusively from frontend/01–10, owner domains, API/security contracts, external handbooks and amendments in the frozen 2.1.0 sources. The user rejected the prototype as an authority; no screen, field, workflow or gap is filled from it.

## Required screen contract

Each U-substage description contains screen contracts with audience, fields, actions, permissions, API owner, visible states, validation, responsive behavior and accessibility. The [screen inventory](../registers/SCREEN-INVENTORY.csv) makes them searchable. Screen contracts are work packages; repeated appearances of a screen describe different feature integration/qualification responsibilities and are not automatically distinct routes.

For each real route/component, finalize these details in the contract worksheet:

1. App/surface, actor, tenant context, navigation entry, route identity and deep-link authorization.
2. Source owner, read model/endpoint, schema version, field types, units/currency/basis, masking and source freshness.
3. Fields, defaults, required/optional values, allowed ranges/formats, disabled conditions, help text and source-backed validation.
4. Actions, exact permission and feature/policy capability, current MFA/approval requirements, payload/version tokens and intent idempotency.
5. Initial loading, refreshing, empty, no-result filter, partial source, error, stale, offline, reconnecting, forbidden, revoked session, unavailable and NOT_CONFIGURED states where meaningful.
6. Submitting, approval pending, executing, ambiguous/recovery pending, conflict/refetch, authoritative success and failure behavior as the owning domain permits.
7. Row/detail/timeline/modal/drawer interactions, navigation/focus restoration, pagination/filter/sort and export lifecycle.
8. Mobile/narrow/desktop arrangements, touch targets, long references/amounts, zoom, keyboard order, screen-reader labels/status announcements and reduced-motion behavior.
9. Evidence upload completion, scan/review gates, previews, retries, permissioned download/reveal and failure handling according to the specific workflow.
10. Browser/E2E and accessibility scenarios with accepted backend fixtures plus actual integrated evidence.

An internal endpoint group listed in a source is not a complete DTO. Where exact schema/route is absent, mark CONTRACT_REQUIRED, write and ratify it with its owner, generate types, then integrate. Do not invent endpoint spelling, state labels or permission strings in a UI implementation.

## Shared interaction rules

Backend responses own balances, eligibility, allowed actions, financial states and confirmed amounts. Client arithmetic is display formatting only through shared exact decimal utilities. Do not optimistically show a money movement, receipt, approval execution or payment completion. A tap acknowledgement and transport HTTP success are not provider financial finality.

Carry current resource_version, assignment_version and reason_version where required. On conflict, preserve safe user context, refetch authoritative state and require a fresh action against the resulting contract; do not silently resend a dangerous mutation with a changed payload. Keep one idempotency identity per user intent and use the owner replay contract.

Realtime messages invalidate/refetch; they are not financial truth. Reconnect and Manual Refresh reconcile versions/authoritative state with bounded polling and multi-tab/device convergence. Manual Refresh never reissues financial commands. Offline/PWA behavior never queues financial mutations for later automatic replay. Cached screens show stale/offline status and respect sensitive-data retention rules.

Permission-gated controls improve usability, but the server enforces every action and sensitive read. Render forbidden and revoked-authority outcomes safely. MFA and dual approval require server-confirmed actors and evidence; a client role selector or success animation never supplies authority. Approval/case/payment/publication states are distinct domains and must not share invented generic labels.

## Financial and operational displays

Keep requested versus confirmed amounts, creation/finality/posting day, currencies, gross transfers, funding, debt obligations, write-off, verified later recovery and spendable float distinct. Mask evidence/identifiers by default and authorize reveal/download/export separately. Historical tables read immutable snapshots and state history; current configuration does not relabel old evidence.

Statements expose OPEN/CLOSING/FINAL, unavailable preview versus proven zero, revision and supersedes history, pending correction, notice discovery and exact artifact identity. Old FINAL stays downloadable while replacement is pending. Large feed guidance narrows ranges; an indivisible oversized day cannot be cosmetically truncated into a successful close.

SaaS operational/commercial metrics display source, basis, as-of and AVAILABLE/STALE/NOT_CONFIGURED/UNAVAILABLE. Unknown commercial source produces null and Not configured, not zero revenue. No cross-currency total or invented numeric health score.

## Checkout and browser boundaries

The server-issued checkout session is sole authority for tenant/player/amount/context. Enforce origin, message-source, event allowlist, token and CSP framing rules. Staff apps deny framing; checkout follows tenant-authorized embedding. Do not place secrets in URLs, rely on unrestricted third-party cookies, or treat parent-page messages as a financial instruction.

After session end, follow domains/18: a public reference alone is not authorization for status polling. Use a fresh authorized session or tenant UI according to the source owner. No-agent retry requires the source-defined fresh session/request rather than reusing a consumed session. Session creation/reload/resume, expiry, live in-flight transaction, return-to-site and support lookup are separate cases and need separate browser evidence.

## Accessibility and responsive acceptance

Follow the precise supported browser/PWA/accessibility matrix and budgets in frontend/07/10. Test semantic labels, table relationships, keyboard order, dialogs/focus return, safe error summaries, live announcements, contrast/non-color cues, text zoom, reduced motion, long translations, narrow screens and touch behavior. Money and status must remain legible without horizontal-control traps. A visual screenshot is useful evidence but does not prove keyboard or screen-reader operation.

## UI completion

Each source screen/section is reviewed against the inventory, each exact contract is ratified, every meaningful action state is implemented, all required roles and browsers are exercised, and matching backend behavior is verified. Design/mock-contract completion and integrated completion are recorded separately. Apply the [source frontend DoD](../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) and [UI source gap register](SOURCE-GAPS-AND-DECISIONS.md).
''')
    put(Path('governance/CONTRACT-REGISTER.md'),'''# API, schema, permission and event contract procedure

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

Record every consumer of persisted or public values before change. Expand compatible structures, tolerate old/new data/events, enable only after prerequisites, and contract only after evidence that older readers/writers are gone. API wire version remains reconciliation v2 and checkout/callback v1 unless the actual source change process approves a different contract. The playbook's 1.0.1 version is unrelated to API wire version.
''')
    gaps=[]
    gp=root/'authoring'/'ui-source-gaps.json'
    if gp.exists():
        g=json.loads(gp.read_text(encoding='utf-8')); gaps=g if isinstance(g,list) else g.get('gaps',[])
    gaptext=''
    for gap in gaps:
        gaptext+='\n### '+str(gap.get('id','UI-GAP'))+'\n\n'
        for k,v in gap.items():
            if k=='id': continue
            gaptext+='**'+k.replace('_',' ').capitalize()+':** '+(('; '.join(str(x) for x in v)) if isinstance(v,list) else str(v))+'\n\n'
    put(Path('governance/SOURCE-GAPS-AND-DECISIONS.md'),'''# Source gaps, decisions and implementation fences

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

'''+(gaptext or 'The table above records the current identified issues. Additional precise findings are added as source review proceeds.')+'''

## Resolution record

Use [DECISION-RECORD.md](../templates/DECISION-RECORD.md). Record whether the decision is a source clarification, technical contract, business policy, provider confirmation or enablement approval; these have different owners. Keep affected tasks and UI actions pending as needed, and rerun source/link/dependency checks after the plan changes. Do not treat an empty response or elapsed time as approval.
''')
    put(Path('governance/EVIDENCE-AND-TESTING.md'),f'''# Testing, source coverage and evidence

## Evidence categories

| Category | What it can prove | What it cannot prove |
| --- | --- | --- |
| Baseline checksum/hash verification | The supplied/extracted bytes match the recorded release | Correct business rules or runtime safety |
| Planning library lint | Stage/prompt/source/link/dependency structure is coherent | Semantic completeness or implemented behavior |
| Documentation fixtures/verifier | Packaged schemas/totals/digests/metadata meet executed documentary checks | Application database concurrency, load or real provider behavior |
| Unit/model tests | Deterministic domain rules under the actual tested model | Database isolation, production infrastructure or external provider facts |
| PostgreSQL integration/constraint/race tests | Actual tested transaction/lock/schema behavior | Untested pooler/topology or arbitrary production workload |
| Browser/E2E/a11y tests | Actual tested role/state/browser interactions and accessibility controls | Financial correctness beyond the backend evidence they exercise |
| Load/chaos/restore evidence | Measured behavior and recovery for the recorded data/topology/configuration | Unmeasured tiers, future deployments or guaranteed timing beyond evidence |
| Sandbox provider certification | Tested behavior of that adapter/provider/capability contract | Business agreement, production credentials or untested provider changes |
| Human business/security/release approval | Decision by the named authorized reviewer over identified evidence | Automatically verified implementation or blanket future authority |

## Registers

The library currently defines {counts['acceptance_scenarios']} authored acceptance scenarios, {counts['named_races']} source named races and 25 flow allocations. [ACCEPTANCE-SCENARIOS.csv](../registers/ACCEPTANCE-SCENARIOS.csv) begins NOT_RUN; [NAMED-RACES.csv](../registers/NAMED-RACES.csv) retains the source IDs, exact scenario/expected outcome and source line. Every named race must have an executable owner and evidence, including out-of-order R41 and the R54–R58 follow-up set. Number order is not permission to skip a row.

The {counts['source_documents']} source documents, {counts['source_sections']} sections and {counts['source_units']} text units are retained in registers. Units are paragraphs, list/table rows and fenced/code blocks with line ranges and content hashes. They include metadata, examples, audit and reference content as well as requirements. Every nonblank source line is accounted for. **Document-level fallback allocation is not sentence-level semantic proof**; owners must classify applicability and map real requirements to code/tests. A reference-only disposition needs a reason and cannot discard a normative obligation.

## Test selection and completion

Run the source qa/01–12 inventories plus each work package's scenarios. The authored scenarios supplement the source set and never replace it. Each new financial invariant or race ships with its creating epic; E16 consolidates and measures the complete system. Use actual PostgreSQL independent sessions/barriers for concurrency. Mocked sequential execution cannot validate admission/lock/constraint behavior.

Verify both success and rejection atomicity: forbidden/foreign tenant, stale version/reason/assignment, duplicate payload/same key, payload mismatch, insufficient AVAILABLE, expired/retired policy, changed evidence/permissions, timeout/ambiguous provider outcome, job replay, source unavailable and restore/crash boundaries. Every stress/fault scenario concludes with invariant replay and reconciliation; latency-only success with drift fails.

UI evidence covers every screen's meaningful loading/empty/error/stale/offline/unavailable/permission/MFA/approval/conflict/recovery state across required roles and browsers. Contract fixtures can develop screens early; mark that result separately from actual API integration. Add accessibility keyboard/focus/screen-reader evidence, not just screenshots.

## Result recording

Record test ID, source units, executable test location, exact command, seed/data shape, commit/build, dependency/runtime versions, environment/topology/pooler/configuration, execution timestamp, raw result artifact and reviewer. For performance include plans/histograms/row-byte sizes and failed/aborted capture attempts. For security include finding/retest identity. For provider cases attach safe contract evidence and capability version. Never log raw secrets or protected evidence unnecessarily.

Keep PLANNED, NOT_RUN, RUNNING, PASSED, FAILED and BLOCKED distinct in project tracking. A skipped test remains incomplete. A test generated but never executed remains NOT_RUN. An inherited result applies only if its code/configuration assumptions still hold; record why reuse is valid or rerun the affected cases.

## Mechanical validation delivered with this library

The validator checks catalog/source identities, 19+19 stage inventory, unique substage IDs, description/prompt pairing, required detailed fields, dependencies/cycles, preserved source hashes, source-unit coverage, authored local links, expected financial flow and named-race inventories, and initial evidence honesty. It does not run the application or source documentation verifier, call a provider, perform browser acceptance, measure capacity or grant human approval. Refer to [VALIDATION-REPORT.md](../VALIDATION-REPORT.md) for actual checks and limits.
''')
    put(Path('governance/SECURITY-OPERATIONS-RELEASE.md'),'''# Security, operations and release readiness

## Continuous controls

Security, tenant isolation, audit, migration discipline, evidence retention and observability are built inside the creating stage. They are not deferred until E16. Every new endpoint/query/job/scheduler/CLI path binds tenant or explicitly audited SaaS authority; every dangerous action revalidates current permissions/MFA/approval/evidence at execution. Secret/PII access is scoped, logged safely and reviewed under the owner security documents.

Source infrastructure topology is Laravel Cloud with web/worker roles, PostgreSQL, Redis and private object storage. Implementers must verify current service support and the full VERIFY register, pin versions/configuration and use only source-defined reviewed fallbacks. This document makes no new claim about current platform capabilities.

## Environment separation

Local and CI use synthetic data and FakeProvider. Staging uses production-shaped synthetic data and certified/suitable provider sandboxes. Production uses its own databases, Redis, buckets, secrets, bot/configuration and callbacks. Application tenanting does not replace environment separation. Ordinary staging cannot be a destination for restored production data; production-controlled DR rehearsal follows infrastructure/09.

Separate financial recovery queue capacity from noncritical notification/export work. Committed outbox and permanent operation/effect identity survive queue loss and redelivery. Redis/presence failure blocks unsafe new routing while preserving authoritative in-flight money behavior. Telegram/realtime outage cannot change financial state.

## Operational readiness by feature

Each feature supplies its metrics/alerts, mismatch detector, failure/runbook, operator role and safe recovery evidence. Watch unprocessed provider ambiguity, frozen work, outstanding debt, outbox/recovery backlog, capture contention/cancellation and stale commercial sources. Missing monitors and stale detectors are explicit failures; they do not display green from an old result.

Reconciliation classifies M1–M5 and investigates through read-only financial roles. It does not repair money. Integrity incidents contain scope and use governed owner workflows; uncertain outcome requires positive database/provider evidence. Do not retry unknown external operations with new identities or use broad SQL edits to clear operational queues.

## Preserved evidence and recovery

Back up and restore the complete source inventory: database financial/state/journal/approval/case history, private proof objects and hashes, relevant key/configuration material, immutable captures/revisions/notices and historical source bases. Missing published bytes are not a complete statement. Restore forward using provider truth and permanent identities, reconcile checkpoint/revision history before publication, and measure actual RPO/RTO.

## Release gates

Use every item in source implementation/06 before implementation/07. Financial integrity, state/permission/tenant correctness, independent security review, tested migrations/rollback, measured load/capture/restore, provider certification, role/limit/configuration readiness, source/decision hygiene and operational staffing must have evidence for the candidate. Source-specific BLOCKER labels remain blockers.

Track enablement separately for ordinary payments, each real provider capability, write-off, later recovery, transfers, statement tiers and commercial metrics. A safely disabled feature is not a reason to claim the full original scope completed; record implementation state and activation dependency distinctly. Conversely an unresolved commercial source need not block a verified operational dashboard.

Prepare cutover and external communications as reviewable drafts. Actual publication, third-party contact, production deployment and live-money actions require the user's/organization's applicable authorization and the source-defined release gates. The planning package does not grant those approvals. Hypercare and ongoing support transfer require the source clean-day/ownership evidence rather than document delivery or elapsed time alone.
''')
    put(Path('governance/MAINTENANCE.md'),'''# Maintaining this planning library

## Editable and preserved areas

Edit structured catalogs in authoring for implementation/UI task details, and governance_content.py for shared project controls. Stage/substage descriptions and prompts are generated outputs. Preserve reference/baseline-2.1.0 byte-for-byte. Do not modify source hashes, historical manifests, reference approvals or source release versions to conceal drift.

The CSV files delivered here are initial planning registers, not live connected project management tools. Before recording real project progress, copy/import them into a governed tracking location. Rebuilding 1.0.1 preserves existing execution columns by stable ID and records changed definitions for explicit reconciliation. Newly introduced IDs alone receive initial status values. Keep live evidence in a separate versioned evidence repository or explicitly merged tracker export.

## Rebuild and validate

From the extracted package root, using Python with its standard library:

```powershell
python authoring/build_library.py
python authoring/validate_library.py
```

The checked-in JSON catalogs are the rendered planning inputs. build_operations_catalog.py and build_ui_catalog.py are authored catalog generators where provided; run one only after deliberately changing its inputs, then review its JSON diff. A changed catalog is not automatically a approved product requirement. The baseline source is already included, so rebuild does not require the original D: drive ZIP.

The original source documentation verifier has its own dependencies and instructions under reference/baseline-2.1.0/scripts. Running the playbook validator does not run that verifier or any application tests. Keep result categories separate.

## Change review

After each approved planning/source change, inspect unique IDs, prerequisites, all paired engineering/UI impacts, prompts, exact owner references, source coverage, test IDs, UI states and open gates. Run validator, inspect representative generated stage/substage/prompt files and archive the new version with a checksum. Do not remove tasks, tests or source units to make the validator green; repair the real discrepancy or record a justified source-owner disposition.

Validate actual application changes in their own repository with the work-package evidence contract. Library lint cannot certify a migration, financial operation, browser workflow, provider adapter or production release.
''')
    put(Path('templates/README.md'),'''# Delivery record templates

Copy a template into the project's execution evidence area for each real record. The templates are blank and grant no approval.

- [Work-package evidence](WORK-PACKAGE-EVIDENCE.md)
- [API/data/UI contract worksheet](CONTRACT-WORKSHEET.md)
- [Source/business/provider decision](DECISION-RECORD.md)
- [Stage acceptance record](STAGE-ACCEPTANCE.md)
''')
    put(Path('templates/WORK-PACKAGE-EVIDENCE.md'),'''# Work-package evidence record

- Work-package ID and title: UNASSIGNED
- Source baseline and exact source units: TO RECORD
- Implementer and accountable reviewer: TO ASSIGN
- Status: PLANNED
- Design/backend/integration/verification/enablement checkpoints: NOT COMPLETE

## Scope and predecessor evidence

Record exact intended behavior, original/changed behavior, dependencies, contract revisions and existing implementation inspected. Link any unresolved source discrepancy and safe interim posture.

## Delivered artifacts

List actual code/configuration/schema/migration/type/UI/test/runbook/document files and why each changed. Record module/table ownership and compatibility phases. Do not list planned files as delivered.

## Source conformance

For each applicable source unit record requirement classification, implementation location, test ID, reviewer and disposition. Context/reference-only decisions need rationale. Normative requirements cannot be silently classified out of scope.

## Execution evidence

| Scenario ID | Test location and exact command | Build/config/environment/seed | Actual result | Artifact |
| --- | --- | --- | --- | --- |
| TO RECORD | TO RECORD | TO RECORD | NOT_RUN | None |

Record skipped/failed tests, source expected outcome and remaining action. Include invariants/races/tenant/permissions/recovery/real-browser/security/load evidence as applicable. Attach safe logs/screenshots and measured histograms rather than summaries alone.

## Operational and rollback evidence

Record new alerts/detectors, runbook, support correlation, retained evidence, migration rollback/feature disable behavior and operator drill. Explain any irreversible persisted compatibility constraints.

## Reviews and gates

| Reviewer role | Person | Evidence reviewed | Decision | Timestamp |
| --- | --- | --- | --- | --- |
| TO ASSIGN | UNASSIGNED | None | NOT_REVIEWED | Not recorded |

List remaining business/provider/capacity/production gates separately. Do not record another person's approval without actual evidence.
''')
    put(Path('templates/CONTRACT-WORKSHEET.md'),'''# Contract worksheet

- Contract ID/version: TO ASSIGN
- Work packages and screens: TO MAP
- Normative owner and source section/unit IDs: TO MAP
- Status: CONTRACT_REQUIRED
- Technical owners/reviewers: TO ASSIGN

## Exact interface

Record surface/method/route/version, auth and credential-derived tenant scope, request/response schema with typed field-level validation/examples, query/page/rate bounds and exact error codes/metadata. Mark missing values explicitly; proposed values are not existing API.

## Authority and state

Record owner permissions/boundaries/roles/overrides, dangerous-action/MFA/dual-approval/evidence conditions, exact state transition/guard/public projection, resource/assignment/reason versions and replay behavior.

## Data and financial behavior

Record owner tables/columns/constraints/indexes/grants, currencies/scales/time bases, snapshots/history, response identity/permanent effect identity, admission/locks, provider phases, owner flow, crash/recovery and report/limit/fraud classification.

## Events and files

Record exact event names/envelope/version, audit/outbox writes, consumer/channel scope and dedup/refetch. Specify proof completion/scan/review/execution gates, hashes, immutable linkage, masking/access/download and retention.

## UI and operations

Record actor/app/navigation, fields/actions/all meaningful states, errors/conflicts/retry/reconnect/offline behavior, responsive/a11y/browser contract, source freshness/basis, metrics/detectors/alerts/runbook and safe support evidence.

## Compatibility and tests

Record old/new consumers, schema expand/tolerate/enable/contract phases, feature defaults, API version policy and rollback. List positive/negative/replay/tenant/state/money/race/contract/browser/security/fault/load scenarios and evidence IDs.

## Ratification

Record exact source amendment or technical-contract decision, reviewers and actual approval evidence. Keep business/provider/capacity activation separate from technical schema ratification.
''')
    put(Path('templates/DECISION-RECORD.md'),'''# Decision record

- ID/date: TO ASSIGN
- Kind: source clarification / technical contract / business policy / provider confirmation / enablement
- Source owner and exact section/unit: TO MAP
- Affected work packages/screens/contracts: TO MAP
- Accountable owner and required reviewers: TO ASSIGN
- Status: OPEN

## Question and evidence

State the exact ambiguity or input required; quote only the relevant source clauses and identify their precedence. List verified external/source evidence and unknowns separately.

## Options and interim posture

Record source-supplied default, disabled behavior and independent work allowed while waiting. State consequences of each proposed decision without inventing consent, provider semantics or financial guarantees.

## Decision and authority

Leave OPEN until actual authorized evidence exists. Once resolved, record chosen behavior, rationale, policy/source version, effective date, party consent where required, reviewer identity and evidence link.

## Implementation and validation impact

List owner/consumer document changes, contracts/types/schema/migrations/configuration/UI/events/reports/runbooks, required tests and rollout/enablement gates. Preserve superseded history and reopen affected evidence when its assumptions change.
''')
    put(Path('templates/STAGE-ACCEPTANCE.md'),'''# Stage acceptance record

- Engineering stage and paired UI stage: TO ASSIGN
- Candidate/source/configuration identity: TO RECORD
- Stage status: PLANNED

## Substage completion

Link each substage's actual implementation and evidence record. Identify design-complete, backend-ready, integrated and verified checkpoints separately. List missing or blocked work explicitly.

## Source and contract closure

All assigned source documents/sections/units reviewed; every normative requirement mapped to implementation/test or a controlled unresolved issue. Exact API/schema/permission/state/event/error/money contracts align with owners. No prototype-derived assumptions.

## Quality and operating evidence

Link applicable source DoD/code-review checklists, tests, migration/compatibility, security/race/browser/a11y, detectors/metrics/runbooks and measured qualification. Preserve failed/skipped/unrun evidence.

## Acceptance and enablement

Record actual authorized reviewer decisions. Full original epic acceptance requires engineering plus matching integrated UI and source exit criteria. Policy/provider/capacity/launch activation gates remain separately listed, with evidence only when actually satisfied.
''')
    put(Path('authoring/README.md'),'''# Planning library authoring

The JSON catalogs define stage/substage objectives, sources, dependencies, deliverables, procedures, acceptance scenarios and UI screen contracts. build_library.py renders separate descriptions/prompts plus source review/navigation registers. governance_content.py contains authored shared project controls. validate_library.py checks structure and preserved evidence; it does not implement or test LalaPay.

These scripts use Python's standard library. Rebuild from this directory's parent with `python authoring/build_library.py`, then `python authoring/validate_library.py`. The frozen baseline is included. Do not use source-zip replacement unless intentionally creating a reviewed new baseline identity; the initial renderer verifies the supplied 2.1.0 checksum.

Version 1.0.1 preserves existing execution statuses, source classifications, assignments, evidence and custom columns by stable ID. Removed IDs require an explicit migration. Definition changes are recorded in registers/DEFINITION-RECONCILIATION.json with a revalidation notice; prior evidence is never silently erased. Existing source-gap/decision and contract registers and reusable templates are preserved. Snapshot releases before rebuilding and reconcile affected live claims afterwards. Run python -B -m unittest discover -s authoring -p test_release_corrections.py -v for regression evidence. Exact source-hash-bound section mappings live in authoring/section-work-packages.json; unreviewed document fallbacks and large single-substage queues are reported per normative/spec document. These are navigation queues, not code/test coverage or owner approval.
''')
