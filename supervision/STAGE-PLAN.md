# LalaPay supervised stage plan

This plan contains **38 documented stages and 227 substages**: 19 engineering stages (125 substages) and 19 UI stages (102 substages). It derives from the accepted Playbook 1.0.1 catalog and dependency guide against source release 2.1.0. It is a planning inventory, not a record of work completed.

## Session pairs and labels

Each documented stage receives an implementation task **A** and an independent review/validation task **B**. The first pair **S1A/S1B maps to E0**. A/B identifies responsibility within one stage; it does not mean engineering versus UI. U0 is a separate stage. Later S-numbers are allocated when a ready stage is actually dispatched, so they are neither fixed to the 19 legacy phases nor reserved by the table below. Actual task IDs, allocations and evidence belong in the live supervision records.

## Evidence required to advance

The tracking progression is SOURCE_READY → CONTRACT_READY → IMPLEMENTED → INTEGRATED → VERIFIED → ENABLED. These labels are project-management states, never application payment/approval/publication states.

An engineering **backend-ready checkpoint** establishes the particular implemented contract/behavior that a dependent stage needs. It may still have an explicitly recorded later integration or enablement gate. Such a checkpoint is not full acceptance of the original epic. Full paired-epic acceptance requires the engineering behavior, integrated UI and every applicable source-defined evidence/review gate.

For example, E1 can supply tenancy/settings substrate before E2 exists, but protected editing remains fail-closed; U1 requires E2 authentication and Files as well as E1. E2 Files scan/cleanup closes only when E5 workers are integrated. E18 release preparation can unblock U18, while production opening remains blocked until the combined gates are satisfied. Do not create a cycle by demanding full paired UI acceptance before allowing its required engineering contract to be consumed.

If a required external or later integration gate is unresolved, preserve it as open with an owner, required evidence and affected disabled behavior. The supervisor may continue other dependency-ready work; it must not erase the gate or claim the entire project complete.

## Deterministic suggested order

The user subsequently authorized concurrent engineering and UI task pairs. [Parallel workstream rules](PARALLEL-WORKSTREAMS.md) now govern actual dispatch. The order below remains a reference topological order; it must not idle a source-authorized second stream or silently waive prerequisites. S2A/S2B is assigned to U0 preparation alongside S1A/S1B E0.

The conservative stage-level algorithm combines declared stage prerequisites with external substage prerequisites collapsed to their parent stages. It repeatedly selects the lowest-numbered ready UI stage; if none is ready, it selects the lowest-numbered ready engineering stage. Internal substage dependencies remain mandatory. This is a suggested order; actual dispatch may change with verified readiness and available evidence.

`E0 → U0 → E1 → E2 → U1 → U2 → E3 → U3 → E4 → U4 → E5 → U5 → E6 → U6 → E7 → U7 → E8 → U8 → E9 → U9 → E10 → U10 → E11 → U11 → E12 → U12 → E13 → U13 → E14 → U14 → E15 → U15 → E16 → U16 → E17 → U17 → E18 → U18`

| Suggested position | Stage | Substages | Effective prerequisite stages | Paired epic track |
|---:|---|---:|---|---|
| 1 | [E0 — Foundation, documentation baseline and delivery pipeline](../implementation-playbook-1.0.1/engineering/E00/README.md) | 6 | None | U0 |
| 2 | [U0 — UI foundations and four application architecture](../implementation-playbook-1.0.1/ui/U00/README.md) | 4 | E0 | E0 |
| 3 | [E1 — Tenancy, historical settings and feature-gate infrastructure](../implementation-playbook-1.0.1/engineering/E01/README.md) | 6 | E0 | U1 |
| 4 | [E2 — Identity, permissions, approvals and secure evidence](../implementation-playbook-1.0.1/engineering/E02/README.md) | 7 | E1 | U2 |
| 5 | [U1 — Tenant context, branding and settings](../implementation-playbook-1.0.1/ui/U01/README.md) | 5 | E1, E2, U0 | E1 |
| 6 | [U2 — Authentication, authorization and approvals](../implementation-playbook-1.0.1/ui/U02/README.md) | 5 | E2, U0 | E2 |
| 7 | [E3 — Exact Money, immutable float ledger and financial safety primitives](../implementation-playbook-1.0.1/engineering/E03/README.md) | 9 | E2 | U3 |
| 8 | [U3 — Float, ledger and obligations](../implementation-playbook-1.0.1/ui/U03/README.md) | 5 | E3, U0 | E3 |
| 9 | [E4 — Agents, hierarchy and versioned payment accounts](../implementation-playbook-1.0.1/engineering/E04/README.md) | 6 | E3 | U4 |
| 10 | [U4 — Agents, hierarchy and payment accounts](../implementation-playbook-1.0.1/ui/U04/README.md) | 5 | E4, U0 | E4 |
| 11 | [E5 — Provider abstraction, FakeProvider, idempotency and durable messaging](../implementation-playbook-1.0.1/engineering/E05/README.md) | 7 | E1 | U5 |
| 12 | [U5 — Provider configuration and integration diagnostics](../implementation-playbook-1.0.1/ui/U05/README.md) | 4 | E5, U0 | E5 |
| 13 | [E6 — Routed deposits, customization, recovery and staff resolution](../implementation-playbook-1.0.1/engineering/E06/README.md) | 8 | E4, E5, E2 | U6 |
| 14 | [U6 — Deposits and customization](../implementation-playbook-1.0.1/ui/U06/README.md) | 5 | E6, U0 | E6 |
| 15 | [E7 — Withdrawals, reason engine, payout protection and exceptions](../implementation-playbook-1.0.1/engineering/E07/README.md) | 10 | E6 | U7 |
| 16 | [U7 — Withdrawals, reasons, frozen review and cancellation](../implementation-playbook-1.0.1/ui/U07/README.md) | 6 | E7, U0 | E7 |
| 17 | [E8 — Manual deposits, funding requests and direct-child float transfers](../implementation-playbook-1.0.1/engineering/E08/README.md) | 9 | E6 | U8 |
| 18 | [U8 — Manual deposits, funding and parent transfers](../implementation-playbook-1.0.1/ui/U08/README.md) | 7 | E8, U0 | E8 |
| 19 | [E9 — Secure checkout sessions, iframe APIs and player journeys](../implementation-playbook-1.0.1/engineering/E09/README.md) | 6 | E7 | U9 |
| 20 | [U9 — Complete embedded checkout journeys](../implementation-playbook-1.0.1/ui/U09/README.md) | 7 | E9, U0 | E9 |
| 21 | [E10 — Live routing, presence and operational eligibility](../implementation-playbook-1.0.1/engineering/E10/README.md) | 6 | E7 | U10 |
| 22 | [U10 — Routing, presence and operational availability](../implementation-playbook-1.0.1/ui/U10/README.md) | 3 | E10, U0 | E10 |
| 23 | [E11 — Realtime synchronization, notifications and tenant Telegram](../implementation-playbook-1.0.1/engineering/E11/README.md) | 7 | E10 | U11 |
| 24 | [U11 — Realtime, Manual Refresh, notifications and Telegram](../implementation-playbook-1.0.1/ui/U11/README.md) | 5 | E11, U0 | E11 |
| 25 | [E12 — Ranking, confidence, overrides and routing weight](../implementation-playbook-1.0.1/engineering/E12/README.md) | 6 | E10 | U12 |
| 26 | [U12 — Ranking and performance UI](../implementation-playbook-1.0.1/ui/U12/README.md) | 4 | E12, U0 | E12 |
| 27 | [E13 — Fraud, risk and governed debt resolution](../implementation-playbook-1.0.1/engineering/E13/README.md) | 5 | E8, E12, E3 | U13 |
| 28 | [U13 — Fraud, provider reversal and debt-resolution workspaces](../implementation-playbook-1.0.1/ui/U13/README.md) | 6 | E13, U0 | E13 |
| 29 | [E14 — Reports, statements, closing and support](../implementation-playbook-1.0.1/engineering/E14/README.md) | 7 | E8, E11, E13, E3, E5 | U14 |
| 30 | [U14 — Reporting, statements, support and SaaS business performance](../implementation-playbook-1.0.1/ui/U14/README.md) | 13 | E14, U0 | E14 |
| 31 | [E15 — Reconciliation, health and operational control](../implementation-playbook-1.0.1/engineering/E15/README.md) | 5 | E14 | U15 |
| 32 | [U15 — Health, reconciliation and emergency controls](../implementation-playbook-1.0.1/ui/U15/README.md) | 5 | E15, U0 | E15 |
| 33 | [E16 — Security, concurrency, resilience and capacity qualification](../implementation-playbook-1.0.1/engineering/E16/README.md) | 6 | E15 | U16 |
| 34 | [U16 — UI hardening and full-surface acceptance](../implementation-playbook-1.0.1/ui/U16/README.md) | 5 | E16, U0 | E16 |
| 35 | [E17 — Evidence-based provider integration and certification](../implementation-playbook-1.0.1/engineering/E17/README.md) | 4 | E5, E7, E9, E14 | U17 |
| 36 | [U17 — Provider certification and integration UX](../implementation-playbook-1.0.1/ui/U17/README.md) | 3 | E17, U0 | E17 |
| 37 | [E18 — Production readiness, cutover and operating handover](../implementation-playbook-1.0.1/engineering/E18/README.md) | 5 | E16, E17 | U18 |
| 38 | [U18 — Onboarding, training and production UI readiness](../implementation-playbook-1.0.1/ui/U18/README.md) | 5 | E18, U0 | E18 |

The formal E17 stage follows E16 in this particular order. Source-authorized questionnaire/evidence/harness preparation for E17.01 can start after E5. Provider-specific implementation waits for written provider semantics, and full certification retains E5/E7/E9/E14 prerequisites. FakeProvider qualification is valid only for its tested candidate; affected checks must run again after a real adapter or release-candidate change.

## Per-stage dependencies and acceptance gates

The exact authored gate text below is preserved for visibility. It does not turn a deferred integration gate into permission to bypass it. Every substage and its explicit prerequisite list is retained in [STAGE-PLAN.json](STAGE-PLAN.json).

### E0 — Foundation, documentation baseline and delivery pipeline

**Substages:** 6. **Declared stage prerequisites:** None. **Effective prerequisites including substage edges:** None.

Checkpoint and integration treatment:

- Complete the executable health slice, negative guard fixtures, non-production deployment and rollback evidence required by the source. A documentary integrity check does not supply runtime evidence.

Source-derived stage gates:

- Root live documentation manifest is pinned to library 2.1.0 and package integrity is verified without modifying historical evidence.
- Module, migration, secret, dependency and documentation checks reject their intentional negative fixtures.
- A health vertical slice runs through build, deployment and rollback rehearsal in a non-production environment; runtime credentials cannot migrate schema.
- No tenant financial functionality is represented as complete by this stage.

[Stage description](../implementation-playbook-1.0.1/engineering/E00/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E00/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E00/SOURCE-READING-LIST.md)

### U0 — UI foundations and four application architecture

**Substages:** 4. **Declared stage prerequisites:** E0. **Effective prerequisites including substage edges:** E0.

Checkpoint and integration treatment:

- Specify/build four separate application shells from authoritative documentation. Provisional contracts and fixtures must be labeled; exclude the rejected demo as a design or requirements source.

Source-derived stage gates:

- Four separate app shells and deployment artifacts specified
- Every source screen and addendum traced to a UI task
- Contract gaps have an owner and an integration blocker

[Stage description](../implementation-playbook-1.0.1/ui/U00/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U00/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md)

### E1 — Tenancy, historical settings and feature-gate infrastructure

**Substages:** 6. **Declared stage prerequisites:** E0. **Effective prerequisites including substage edges:** E0.

Checkpoint and integration treatment:

- A backend-ready substrate checkpoint may precede E2. Protected mutations and live branding integrations remain fail-closed until E2 authority/Files joins are verified. U1 cannot finish merely because E1 substrate exists.

Source-derived stage gates:

- Every tenant model and entry point demonstrates context derivation, missing-context rejection, composite-FK consistency and uniform foreign-resource 404 behavior.
- Tenant creation is resumable/idempotent and seeded-artifact verification is available; activation remains checklist-gated.
- Settings history and contiguous historical day-window validation preserve old windows and prevent timezone allowance resets.
- The closed 11-key feature catalog matches the baseline, including explicit ON defaults and default-OFF money-adjacent keys.
- Protected mutations use an E2 authorization integration before deployment; E1 test adapters deny by default.

[Stage description](../implementation-playbook-1.0.1/engineering/E01/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E01/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E01/SOURCE-READING-LIST.md)

### E2 — Identity, permissions, approvals and secure evidence

**Substages:** 7. **Declared stage prerequisites:** E1. **Effective prerequisites including substage edges:** E1.

Checkpoint and integration treatment:

- E2.07 owns Files. The private upload/digest/authorization contract may be implemented here, but actual scan/cleanup integration requires E5. Keep the deferred E2/E5 join recorded and unverified until exercised.

Source-derived stage gates:

- Agent, tenant staff and SaaS guards, tables, sessions and permissions remain separate.
- Deny overrides and platform boundaries prevail on every protected endpoint; no undocumented permission string is seeded.
- Dangerous actions demand fresh session-bound MFA and mandatory-dual actions reject self-approval, stale payload and revoked authority.
- The shared approval state set is PENDING/APPROVED/REJECTED/EXPIRED/EXECUTED and execution consumes approval atomically.
- Core tenant activation checks require two eligible ACTIVE MFA-enrolled holders for every mandatory-dual core action and an emergency operator.
- E1 FeatureGate/SaaS adapters are replaced by real authorization before any protected administration is enabled.
- Files uploads remain private and entity-authorized; authoritative immutable-byte digests exist at completion, PENDING/quarantined files are never served, and required-evidence decisions wait for AVAILABLE status.
- Real file scan/cleanup completion requires E5 worker integration; missing retention/scanning-platform decisions do not permit evidence deletion or unsafe upload enablement.

[Stage description](../implementation-playbook-1.0.1/engineering/E02/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E02/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E02/SOURCE-READING-LIST.md)

### U1 — Tenant context, branding and settings

**Substages:** 5. **Declared stage prerequisites:** E1, E2. **Effective prerequisites including substage edges:** E1, E2, U0.

Checkpoint and integration treatment:

- Explicit E1 and E2 prerequisites apply, and all substages require U0. Real branding scan/read behavior additionally waits for the recorded E2/E5 Files join.

Source-derived stage gates:

- Tenant bootstrap integration passes isolation scenarios
- Historical windows and effective-feature contracts available
- SaaS-owned settings absent from tenant mutation forms
- Live bootstrap/configuration integration waits for E2 authentication/authorization; branding upload/preview/download additionally waits for the E2 Files package. Source-based design and explicitly provisional contract fixtures may proceed earlier.

[Stage description](../implementation-playbook-1.0.1/ui/U01/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U01/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U01/SOURCE-READING-LIST.md)

### U2 — Authentication, authorization and approvals

**Substages:** 5. **Declared stage prerequisites:** E2. **Effective prerequisites including substage edges:** E2, U0.

Checkpoint and integration treatment:

- Use real E2 authority/session/MFA contracts for integration evidence; fixture-only shell behavior is an earlier checkpoint.

Source-derived stage gates:

- E2 canonical role and dangerous-action catalogs ratified
- Three identity realms isolated
- Core dual-holder coverage and MFA scenarios pass

[Stage description](../implementation-playbook-1.0.1/ui/U02/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U02/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U02/SOURCE-READING-LIST.md)

### E3 — Exact Money, immutable float ledger and financial safety primitives

**Substages:** 9. **Declared stage prerequisites:** E2. **Effective prerequisites including substage edges:** E2.

Checkpoint and integration treatment:

- Permanent references, immutable writer semantics and database outbox precede E5 HTTP idempotency/publisher integration. Protected financial HTTP exposure requires E2/E3/E5 evidence. Minimal agent primitives do not replace E4 lifecycle.

Source-derived stage gates:

- One Money value object and one FloatLedger append API own arithmetic and posting; exact replay and non-negative balance/AVAILABLE properties pass on PostgreSQL.
- Financial closures are DB-only, acquire tenant admission then canonical gates/rows, and sample admitted event time after serialization.
- Every delivered staff primitive has permanent reference/payload binding; HTTP exposure additionally waits for E5 Kind-1 idempotency integration.
- PendingReversal creation/freeze and credit-first full-or-stop recovery are atomic; explicit release is never automatic.
- Limits tests cover resolution, per-key bases, historical day windows and serialized boundaries without Redis authority.
- Transfer/debt primitives and tolerant schema are ready for later E8/E13 orchestration; default policies/features remain non-executing.

[Stage description](../implementation-playbook-1.0.1/engineering/E03/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E03/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E03/SOURCE-READING-LIST.md)

### U3 — Float, ledger and obligations

**Substages:** 5. **Declared stage prerequisites:** E3. **Effective prerequisites including substage edges:** E3, U0.

Checkpoint and integration treatment:

- Complete every source-defined substage and gate with the actual integrated backend/UI contracts; provisional design evidence does not count as runtime acceptance.

Source-derived stage gates:

- Four-number source contract available
- Every ledger type and obligation outcome rendered
- Financial mutation and read permissions independently tested

[Stage description](../implementation-playbook-1.0.1/ui/U03/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U03/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U03/SOURCE-READING-LIST.md)

### E4 — Agents, hierarchy and versioned payment accounts

**Substages:** 6. **Declared stage prerequisites:** E3. **Effective prerequisites including substage edges:** E3.

Checkpoint and integration treatment:

- Activation is distinct from routability; payment-state integrations join E6/E7 and final candidate selection joins E10. Ordinary transfers remain default OFF until E8 policy/limits evidence.

Source-derived stage gates:

- Every capability×status cell is represented in one AgentCapabilityGate with tests; later payment stages add actual state-machine integrations.
- Activation and deposit-routing eligibility remain distinct, and pre-funding PENDING agents is allowed only through staff-ledger rules.
- Hierarchy changes serialize with the canonical hierarchy gate, reject cycles and preserve immutable assignment/transfer lineage snapshots.
- Payment accounts are vaulted, versioned, approved by a distinct eligible checker and ceiling-checked under a per-agent serialization lock.
- Blocking/freezing revokes actor access and emits required dispositions while already-started provider finality remains completable.
- Normal parent transfers remain default OFF until the later transfer package and approved policy are ready.

[Stage description](../implementation-playbook-1.0.1/engineering/E04/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E04/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E04/SOURCE-READING-LIST.md)

### U4 — Agents, hierarchy and payment accounts

**Substages:** 5. **Declared stage prerequisites:** E4. **Effective prerequisites including substage edges:** E4, U0.

Checkpoint and integration treatment:

- Complete every source-defined substage and gate with the actual integrated backend/UI contracts; provisional design evidence does not count as runtime acceptance.

Source-derived stage gates:

- Every lifecycle/action matrix is represented
- Account snapshot/version contract verified
- Hierarchy creates no implicit permissions

[Stage description](../implementation-playbook-1.0.1/ui/U04/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U04/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U04/SOURCE-READING-LIST.md)

### E5 — Provider abstraction, FakeProvider, idempotency and durable messaging

**Substages:** 7. **Declared stage prerequisites:** E1. **Effective prerequisites including substage edges:** E1.

Checkpoint and integration treatment:

- May progress after E1 using safe contract fixtures. Protected financial integrations still require E2/E3. Close the E2 Files scan/cleanup join here. FakeProvider success is not real-provider certification.

Source-derived stage gates:

- Every capability is explicitly declared/versioned and missing or uncertified semantics disable the affected integration behavior.
- ProviderOperation intent/key/payload is durable before Phase B, and ambiguous outcomes preserve recoverable journal state.
- Kind-1 claims and Kind-2 permanent guards survive races, cache expiry, response loss and credential rotation.
- Inbound transport validation, inbox dedup, content matching and acknowledgement semantics are proven independently.
- Outbox and job consumers are at-least-once safe, tenant-scoped and isolated by the documented queues.
- FakeProvider passes the full applicable contract battery; real adapters remain uncertified until E17 evidence.
- Parallel E5 development uses safe contract fixtures; real protected financial endpoints additionally require E2 authorization and E3 writer-admission/Money integration before E6/E7 join.

[Stage description](../implementation-playbook-1.0.1/engineering/E05/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E05/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E05/SOURCE-READING-LIST.md)

### U5 — Provider configuration and integration diagnostics

**Substages:** 4. **Declared stage prerequisites:** E5. **Effective prerequisites including substage edges:** E5, U0.

Checkpoint and integration treatment:

- Keep real-provider certification/enablement separate from FakeProvider diagnostic UX.

Source-derived stage gates:

- Capability declaration matches certification evidence
- FakeProvider fixtures cover all three withdrawal modes
- Paydrom enablement remains evidence-gated

[Stage description](../implementation-playbook-1.0.1/ui/U05/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U05/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U05/SOURCE-READING-LIST.md)

### E6 — Routed deposits, customization, recovery and staff resolution

**Substages:** 8. **Declared stage prerequisites:** E4, E5. **Effective prerequisites including substage edges:** E4, E5, E2.

Checkpoint and integration treatment:

- A deterministic Routing test binding may support feature implementation; production routing remains blocked until E10 replaces it and the integrated flow passes. Evidence uploads require E2.07 plus the E5 worker join.

Source-derived stage gates:

- All admitted Phase A/Phase C writers follow backend/04, retain immutable event time and enqueue source-version corrections for post-terminal canonical changes.
- FakeProvider full success, rejection, ambiguity and replay evidence is required; Paydrom-specific implementation remains fenced until E17 written evidence.
- No deposit redirect implementation exists, and all terminal/submission/expiry races have executable evidence.
- On-behalf policy values/defaults and supersede conditions are recorded against decision register 98 before affected production enablement.

[Stage description](../implementation-playbook-1.0.1/engineering/E06/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E06/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E06/SOURCE-READING-LIST.md)

### U6 — Deposits and customization

**Substages:** 5. **Declared stage prerequisites:** E6. **Effective prerequisites including substage edges:** E6, U0.

Checkpoint and integration treatment:

- Revalidate affected UI after the E10 production-routing join and E17 provider adapter changes.

Source-derived stage gates:

- All deposit states map to exact action set
- Exact/downward/upward/staff scenarios pass
- No assigned-deposit redirect affordance

[Stage description](../implementation-playbook-1.0.1/ui/U06/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U06/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U06/SOURCE-READING-LIST.md)

### E7 — Withdrawals, reason engine, payout protection and exceptions

**Substages:** 10. **Declared stage prerequisites:** E6. **Effective prerequisites including substage edges:** E6.

Checkpoint and integration treatment:

- Prove all applicable FakeProvider modes and exact cancellation/finality behavior. Later E10 routing and E17 real-provider qualification are additional integration gates.

Source-derived stage gates:

- All three FakeProvider withdrawal modes prove hold/confirm/release capability semantics before the relevant path can run.
- Full state-by-actor and state-by-revocation matrices, R30–R34 player-cancel races and freeze/exception approval tests pass.
- Every financial/state/finality writer enters the 2.1 report-admission protocol; no provider calls occur in its DB closures.
- Destination-source, handover visibility, unsafe refund-mode exceptions and post-payout loss ownership follow documented decision-register defaults/gates.

[Stage description](../implementation-playbook-1.0.1/engineering/E07/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E07/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E07/SOURCE-READING-LIST.md)

### U7 — Withdrawals, reasons, frozen review and cancellation

**Substages:** 6. **Declared stage prerequisites:** E7. **Effective prerequisites including substage edges:** E7, U0.

Checkpoint and integration treatment:

- Revalidate affected UI after the E10 production-routing join and E17 provider adapter changes.

Source-derived stage gates:

- Full withdrawal status/action matrix specified
- Three frozen exits and two post-payout outcomes governed
- Payout and release finality never guessed

[Stage description](../implementation-playbook-1.0.1/ui/U07/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U07/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U07/SOURCE-READING-LIST.md)

### E8 — Manual deposits, funding requests and direct-child float transfers

**Substages:** 9. **Declared stage prerequisites:** E6. **Effective prerequisites including substage edges:** E6.

Checkpoint and integration treatment:

- Do not enable transfers without versioned positive limits, explicit allowances, policy approval and tolerant consumers. E13 supplies the separate debt write-off lifecycle. Disabled optional behavior must still be implemented/tested as required, with enablement evidence separately recorded.

Source-derived stage gates:

- Rename original E8 Manual Deposits to include domains/29 funding and the later-dependent domains/31 transfer extension, preserving their separate entities and permissions.
- Normal transfers remain OFF until versioned positive limits, explicit allowances, policy approval and tolerance of all twelve ledger types are verified.
- Risk-frozen recipient exception remains false unless separately dual-approved; debt write-off lifecycle arrives in E13 and is not simulated as already available.
- Canonical backend/04 lock order and 2.1 report admission apply to manual/funding/transfer writes, including corrections and source-version report invalidation.
- E8 completion requires pure-DB atomic conservation, proof integrity, approval races and independent KPI exclusion evidence.

[Stage description](../implementation-playbook-1.0.1/engineering/E08/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E08/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E08/SOURCE-READING-LIST.md)

### U8 — Manual deposits, funding and parent transfers

**Substages:** 7. **Declared stage prerequisites:** E8. **Effective prerequisites including substage edges:** E8, U0.

Checkpoint and integration treatment:

- Render source-defined disabled/default-OFF states and requirements; UI completion never grants policy authority to enable money movement.

Source-derived stage gates:

- Manual allowance and provider lookup gates pass
- Funding evidence/SoD lifecycle complete
- Transfers remain OFF until explicit limits/policy and backend proof

[Stage description](../implementation-playbook-1.0.1/ui/U08/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U08/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U08/SOURCE-READING-LIST.md)

### E9 — Secure checkout sessions, iframe APIs and player journeys

**Substages:** 6. **Declared stage prerequisites:** E7. **Effective prerequisites including substage edges:** E7.

Checkpoint and integration treatment:

- Checkout backend readiness does not replace U9 browser evidence. Retain the expired-session authority resolution from the source.

Source-derived stage gates:

- Creation is credential-authenticated and all browser action context derives from its stored session and current bound transaction.
- Origin/CSP/postMessage/no-sensitive-storage and browser compatibility evidence is complete.
- Source tension over frontend/05 expired-session resume is reconciled to domains/18/api/06 secure owner; expired bearer remains invalid.
- Checkout feature/capability gates reuse E1 infrastructure; no duplicated FeatureGate implementation.

[Stage description](../implementation-playbook-1.0.1/engineering/E09/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E09/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E09/SOURCE-READING-LIST.md)

### U9 — Complete embedded checkout journeys

**Substages:** 7. **Declared stage prerequisites:** E9. **Effective prerequisites including substage edges:** E9, U0.

Checkpoint and integration treatment:

- Complete every source-defined substage and gate with the actual integrated backend/UI contracts; provisional design evidence does not count as runtime acceptance.

Source-derived stage gates:

- All deposit/withdrawal branches and resume states covered
- Exact-origin protocol and third-party-cookie independence verified
- Fresh authorized session required for new attempt or ended-session status access

[Stage description](../implementation-playbook-1.0.1/ui/U09/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U09/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U09/SOURCE-READING-LIST.md)

### E10 — Live routing, presence and operational eligibility

**Substages:** 6. **Declared stage prerequisites:** E7. **Effective prerequisites including substage edges:** E7.

Checkpoint and integration treatment:

- Replace provisional E6/E7 routing bindings and rerun affected integrated flows. E12 ranking inputs and E13 reviewed-fraud inputs join only through explicit contracts.

Source-derived stage gates:

- All hard gates are implemented once and exercised both in prefilter and in-lock commit paths.
- Redis loss rejects new routing while existing assignments and provider recovery remain unaffected.
- Production candidate selection replaces all E6/E7 deterministic test bindings.
- Routing weights/configuration are versioned and audited; no hardcoded invented rank weights or cash liquidity subsystem.

[Stage description](../implementation-playbook-1.0.1/engineering/E10/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E10/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E10/SOURCE-READING-LIST.md)

### U10 — Routing, presence and operational availability

**Substages:** 3. **Declared stage prerequisites:** E10. **Effective prerequisites including substage edges:** E10, U0.

Checkpoint and integration treatment:

- Complete every source-defined substage and gate with the actual integrated backend/UI contracts; provisional design evidence does not count as runtime acceptance.

Source-derived stage gates:

- Presence/source states and grace specified
- Routing configuration maps exact owner fields
- Redis loss blocks new routing while permitted flight remains usable

[Stage description](../implementation-playbook-1.0.1/ui/U10/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U10/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U10/SOURCE-READING-LIST.md)

### E11 — Realtime synchronization, notifications and tenant Telegram

**Substages:** 7. **Declared stage prerequisites:** E10. **Effective prerequisites including substage edges:** E10.

Checkpoint and integration treatment:

- Tolerating future transfer/debt/statement events is not evidence that their producers are implemented. Review later producer integrations when available.

Source-derived stage gates:

- Every event originates in committed outbox facts and has schema/version/audience contract coverage.
- Manual Refresh and reconnect call the same authoritative sync endpoint and never reissue commands.
- Critical in-app assignment notices remain non-disableable while optional channels fail independently.
- Canonical transfer/debt/statement wire names are tolerated before later producer enablement, with no fabricated future producer readiness.

[Stage description](../implementation-playbook-1.0.1/engineering/E11/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E11/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E11/SOURCE-READING-LIST.md)

### U11 — Realtime, Manual Refresh, notifications and Telegram

**Substages:** 5. **Declared stage prerequisites:** E11. **Effective prerequisites including substage edges:** E11, U0.

Checkpoint and integration treatment:

- Complete every source-defined substage and gate with the actual integrated backend/UI contracts; provisional design evidence does not count as runtime acceptance.

Source-derived stage gates:

- Refresh network audit proves pure reads
- Dropped/out-of-order events converge
- Telegram is notification/linking only

[Stage description](../implementation-playbook-1.0.1/ui/U11/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U11/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U11/SOURCE-READING-LIST.md)

### E12 — Ranking, confidence, overrides and routing weight

**Substages:** 6. **Declared stage prerequisites:** E10. **Effective prerequisites including substage edges:** E10.

Checkpoint and integration treatment:

- E13 reviewed-case inputs remain an explicit integration join. Do not treat provisional fixtures as fraud/ranking integration proof.

Source-derived stage gates:

- All ranking query sources have immutable source attribution and structural exclusion evidence.
- Period snapshots pin configuration and remain immutable under rerun, reason change, fraud review and overrides.
- Run-now policy uses decision-register default that overrides clear, while scheduled expiry is mandatory.
- E13 reviewed-case inputs integrate only through explicit contracts; raw signals never auto-penalize or rewrite published periods.

[Stage description](../implementation-playbook-1.0.1/engineering/E12/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E12/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E12/SOURCE-READING-LIST.md)

### U12 — Ranking and performance UI

**Substages:** 4. **Declared stage prerequisites:** E12. **Effective prerequisites including substage edges:** E12, U0.

Checkpoint and integration treatment:

- Revisit E13 reviewed-case/ranking integration with actual source attribution when available.

Source-derived stage gates:

- Rank/config provenance visible
- Every exclusion fixture passes
- Overrides and run concurrency handled

[Stage description](../implementation-playbook-1.0.1/ui/U12/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U12/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U12/SOURCE-READING-LIST.md)

### E13 — Fraud, risk and governed debt resolution

**Substages:** 5. **Declared stage prerequisites:** E8, E12. **Effective prerequisites including substage edges:** E8, E12, E3.

Checkpoint and integration treatment:

- Loss allocation and recovery consent are source-defined policy gates. Keep execution disabled where required while implementing and testing specified behavior. Disabled partial-collection/dispute replacement mechanics are not work to invent.

Source-derived stage gates:

- Fraud consequences use only the documented Agents API and allowed lifecycle outcomes.
- DEC-025 loss allocation and recovery consent remain open; both execution policies default disabled.
- Partial collection and dispute-resolution replacement mechanics remain disabled until separately specified.

[Stage description](../implementation-playbook-1.0.1/engineering/E13/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E13/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E13/SOURCE-READING-LIST.md)

### U13 — Fraud, provider reversal and debt-resolution workspaces

**Substages:** 6. **Declared stage prerequisites:** E13. **Effective prerequisites including substage edges:** E13, U0.

Checkpoint and integration treatment:

- Loss bearer/recovery consent and independent approvals must remain explicit; no UI-generated substitute for required policy.

Source-derived stage gates:

- All S1–S25 signal families mapped
- Debt policy/loss bearer approval gates explicit
- Independent approvals, recovery race and dispute scenarios complete

[Stage description](../implementation-playbook-1.0.1/ui/U13/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U13/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U13/SOURCE-READING-LIST.md)

### E14 — Reports, statements, closing and support

**Substages:** 7. **Declared stage prerequisites:** E8, E11, E13. **Effective prerequisites including substage edges:** E8, E11, E13, E3, E5.

Checkpoint and integration treatment:

- FINAL requires every applicable writer in the capture/admission protocol and measured supported-tier row/byte ceilings. Commercial metrics stay NOT_CONFIGURED without approved sources/pricing; operational reporting is independently qualified.

Source-derived stage gates:

- No FINAL publication until complete scope, historical basis and source-version evidence are verified.
- Required row/byte ceilings and measured per-tier capture qualification precede enablement.
- Commercial metrics remain NOT_CONFIGURED until approved sources and pricing exist.

[Stage description](../implementation-playbook-1.0.1/engineering/E14/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E14/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E14/SOURCE-READING-LIST.md)

### U14 — Reporting, statements, support and SaaS business performance

**Substages:** 13. **Declared stage prerequisites:** E14. **Effective prerequisites including substage edges:** E14, U0.

Checkpoint and integration treatment:

- Operational reporting can proceed independently of commercial-source activation. Every enabled report family still needs actual capture/publication and UI evidence.

Source-derived stage gates:

- Every report family and basis mapped to source
- OPEN/CLOSING/FINAL and durable corrections verified
- Commercial activation stays independently source/policy-gated

[Stage description](../implementation-playbook-1.0.1/ui/U14/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U14/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U14/SOURCE-READING-LIST.md)

### E15 — Reconciliation, health and operational control

**Substages:** 5. **Declared stage prerequisites:** E14. **Effective prerequisites including substage edges:** E14.

Checkpoint and integration treatment:

- Recovery uses owning commands and existing financial guards; emergency controls preserve exact source scopes and in-flight exceptions.

Source-derived stage gates:

- Detector completeness must map every relevant invariant to enforcement or a monitored suite.
- Recovery runs through owning application commands with the original guards.
- Emergency controls use exact scopes and frozen-work exemptions from domains/23.

[Stage description](../implementation-playbook-1.0.1/engineering/E15/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E15/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E15/SOURCE-READING-LIST.md)

### U15 — Health, reconciliation and emergency controls

**Substages:** 5. **Declared stage prerequisites:** E15. **Effective prerequisites including substage edges:** E15, U0.

Checkpoint and integration treatment:

- Complete every source-defined substage and gate with the actual integrated backend/UI contracts; provisional design evidence does not count as runtime acceptance.

Source-derived stage gates:

- All seven emergency dimensions represented
- Frozen/claimed/exception exclusions verified
- Reconciliation issues route to explicit runbooks

[Stage description](../implementation-playbook-1.0.1/ui/U15/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U15/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U15/SOURCE-READING-LIST.md)

### E16 — Security, concurrency, resilience and capacity qualification

**Substages:** 6. **Declared stage prerequisites:** E15. **Effective prerequisites including substage edges:** E15.

Checkpoint and integration treatment:

- FakeProvider qualification may precede E17, but new adapter/release-candidate changes invalidate affected results. Track and rerun affected security, contract, recovery, load and browser scenarios on the final candidate.

Source-derived stage gates:

- All mandatory named scenarios need executable evidence; skipped tests remain incomplete.
- No open critical/high security findings at the source release bar.
- Tier capture ceilings remain unqualified until measured with the largest supported indivisible scopes.

[Stage description](../implementation-playbook-1.0.1/engineering/E16/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E16/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E16/SOURCE-READING-LIST.md)

### U16 — UI hardening and full-surface acceptance

**Substages:** 5. **Declared stage prerequisites:** E16. **Effective prerequisites including substage edges:** E16, U0.

Checkpoint and integration treatment:

- Full-surface acceptance must cover the implemented screens/actions across all applicable roles/apps. Recheck affected browser/security evidence after real adapter or candidate changes.

Source-derived stage gates:

- Every screen/action test has executed evidence
- Zero critical/high security findings per release gate
- Full matrix includes release 2.0/2.1 additions and no waived financial invariant

[Stage description](../implementation-playbook-1.0.1/ui/U16/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U16/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U16/SOURCE-READING-LIST.md)

### E17 — Evidence-based provider integration and certification

**Substages:** 4. **Declared stage prerequisites:** E5, E7, E9, E14. **Effective prerequisites including substage edges:** E5, E7, E9, E14.

Checkpoint and integration treatment:

- Evidence collection/harness planning can start after E5 (E17.01), before the formal stage prerequisites are all met. Provider-specific behavior waits for written semantics. Full certification requires E5/E7/E9/E14; real credentials/provider replies are external evidence and must not be fabricated.

Source-derived stage gates:

- Paydrom-specific behavior requires written provider documentation (D-50.10); interface/harness preparation may start after E5.
- Capability evidence must establish withdrawal mode, status visibility, callback acknowledgement and safe cancellation.
- Certification and production enablement are separate per-integration gates.

[Stage description](../implementation-playbook-1.0.1/engineering/E17/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E17/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E17/SOURCE-READING-LIST.md)

### U17 — Provider certification and integration UX

**Substages:** 3. **Declared stage prerequisites:** E17. **Effective prerequisites including substage edges:** E17, U0.

Checkpoint and integration treatment:

- Real-provider capability displays and sandbox evidence must match verified backend certification records; unknown semantics remain fail-closed.

Source-derived stage gates:

- Every real adapter capability bound to provider evidence
- Sandbox scenario evidence accepted
- Unconfirmed Paydrom remains fail-closed

[Stage description](../implementation-playbook-1.0.1/ui/U17/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U17/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U17/SOURCE-READING-LIST.md)

### E18 — Production readiness, cutover and operating handover

**Substages:** 5. **Declared stage prerequisites:** E16, E17. **Effective prerequisites including substage edges:** E16, E17.

Checkpoint and integration treatment:

- A backend/release-preparation checkpoint can unblock U18 without declaring production launch accepted. Final production opening waits for the combined engineering, UI, financial, security, operations, provider and applicable business/approval gates.

Source-derived stage gates:

- Every source BLOCKER requires identified evidence and the designated qualified approval.
- Feature enablement is separate for write-off, recovery, transfers, statements and commercial metrics.
- No production opening before financial/security/operational/provider and business gates are satisfied.

[Stage description](../implementation-playbook-1.0.1/engineering/E18/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/engineering/E18/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/engineering/E18/SOURCE-READING-LIST.md)

### U18 — Onboarding, training and production UI readiness

**Substages:** 5. **Declared stage prerequisites:** E18. **Effective prerequisites including substage edges:** E18, U0.

Checkpoint and integration treatment:

- Readiness/training work may proceed from E18 release preparation. Completion requires evidence for all applicable UI gates; combine with E18 and the project-wide gate audit before production launch.

Source-derived stage gates:

- Core onboarding and independent optional gates evidenced
- Role-specific training includes failure/recovery paths
- Production launch checklist remains unchecked until real evidence

[Stage description](../implementation-playbook-1.0.1/ui/U18/README.md) · [Implementation prompt](../implementation-playbook-1.0.1/ui/U18/PROMPT.md) · [Required source reading](../implementation-playbook-1.0.1/ui/U18/SOURCE-READING-LIST.md)

## Project completion and maintenance

Final project acceptance accounts for every documented stage/substage, actual implementation and mandatory test evidence, closed integration joins, source-required qualified approvals, and the intended release/feature/provider enablement scope. Source-permitted optional features left disabled must be explicitly recorded as disabled; they cannot be represented as enabled production behavior. Unexecuted tests, unknown contracts, unresolved mandatory gates and model assertions do not supply completion evidence.

The original normative 2.1.0 specification/errata and owning documents govern semantics. This plan is derived from the stable 1.0.0 catalog; the concurrent 1.0.1 corrections require a final approved-catalog comparison before changed mappings/gates are adopted. Exclude the rejected demo from design, requirements and validation sources.

When an approved catalog changes, compare IDs, counts, all stage/substage dependencies and gate text and recheck the graph. Preserve actual task IDs, pair allocations, handoffs, findings and evidence. Never reset live progress by regenerating initial templates.

Catalog SHA-256: `820e9a148edfdac81573600d5eb6bab5ba910f0bd89be89ac2cfaf4d43af8f0a`.

Dependency-guide SHA-256: `c5a0eacc8f940fc76c76d082aedbed4906b55002b52d0a01be98fbb380dfbc50`.

[Source catalog](../implementation-playbook-1.0.1/registers/CATALOG.json) · [Dependency and scheduling guide](../implementation-playbook-1.0.1/governance/DEPENDENCIES-AND-SCHEDULING.md) · [Machine-readable stage plan](STAGE-PLAN.json)
