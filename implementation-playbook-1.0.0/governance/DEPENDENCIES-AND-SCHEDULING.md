# Dependencies, parallel work and scheduling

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
