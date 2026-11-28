# Master implementation roadmap

This roadmap expands the E0–E18 spine from the frozen 2.1.0 library. It separates engineering work from a matching U0–U18 UI track, adds explicit source review and acceptance work, and preserves every later release extension. It supplies no fixed calendar or invented staffing commitment.

## Stage objectives and dependencies

| Stage | Objective | Technical prerequisites | UI counterpart |
| --- | --- | --- | --- |
| [E0: Foundation, documentation baseline and delivery pipeline](engineering/E00/README.md) | Create an executable modular-monolith foundation and a repeatable evidence pipeline before tenant or financial behavior is exposed. | None | [U0](ui/U00/README.md) |
| [E1: Tenancy, historical settings and feature-gate infrastructure](engineering/E01/README.md) | Make tenant context unavoidable in every execution mode and provide versioned tenant configuration with safe feature defaults before protected business workflows. | E0 | [U1](ui/U01/README.md) |
| [E2: Identity, permissions, approvals and secure evidence](engineering/E02/README.md) | Establish separated actor realms and server-enforced authorization, then deliver exact-payload two-person approval before any protected financial command is exposed. Deliver the shared Files/evidence lifecycle under tenant authority, with secure upload completion, scanning, quarantine, authorized access and retention. | E1 | [U2](ui/U02/README.md) |
| [E3: Exact Money, immutable float ledger and financial safety primitives](engineering/E03/README.md) | Implement the sole financial writer, reservations, reversals, obligation evaluation, cap arithmetic and 2.1 writer-admission contract before any payment workflow can spend float. | E2 | [U3](ui/U03/README.md) |
| [E4: Agents, hierarchy and versioned payment accounts](engineering/E04/README.md) | Implement agent lifecycle and per-action capability rules, independent agent accounts, historical hierarchy and secure approved payment-account versions. | E3 | [U4](ui/U04/README.md) |
| [E5: Provider abstraction, FakeProvider, idempotency and durable messaging](engineering/E05/README.md) | Build provider-independent integration primitives with explicit capabilities, recoverable ambiguity and durable deduplication so payment workflows can be developed against a deterministic fake. | E1 | [U5](ui/U05/README.md) |
| [E6: Routed deposits, customization, recovery and staff resolution](engineering/E06/README.md) | Deliver the complete immutable-assignment deposit lifecycle with float-backed provider credit, historical cap accounting and controlled reversal resolution; expose contract-complete APIs to later UI stages. | E4, E5 | [U6](ui/U06/README.md) |
| [E7: Withdrawals, reason engine, payout protection and exceptions](engineering/E07/README.md) | Deliver provider-held withdrawals from creation through assignment, payout, cancellation, redirect, frozen review and post-payout exception, including player cancel and provider hold revocation. | E6 | [U7](ui/U07/README.md) |
| [E8: Manual deposits, funding requests and direct-child float transfers](engineering/E08/README.md) | Deliver controlled manual player credits, evidence-backed agent funding requests and the later-dependent Flow 25 transfer/correction extension after hierarchy, authorization, Money, Limits and FeatureGate foundations exist. | E6 | [U8](ui/U08/README.md) |
| [E9: Secure checkout sessions, iframe APIs and player journeys](engineering/E09/README.md) | Expose deposit and withdrawal capabilities through a single-session/single-transaction player surface with server-owned authority, strict embedding policy and safe reload/status behavior. | E7 | [U9](ui/U09/README.md) |
| [E10: Live routing, presence and operational eligibility](engineering/E10/README.md) | Replace deterministic test candidate ports with live Redis-backed presence and shared two-stage routing while preserving all E6/E7 in-lock financial and eligibility guards. | E7 | [U10](ui/U10/README.md) |
| [E11: Realtime synchronization, notifications and tenant Telegram](engineering/E11/README.md) | Deliver outbox-driven private synchronization and optional notification channels with authoritative reconciliation and strict separation from financial commands. | E10 | [U11](ui/U11/README.md) |
| [E12: Ranking, confidence, overrides and routing weight](engineering/E12/README.md) | Compute immutable official deposit/withdrawal ranks from attributable snapshots, then expose separately governed live routing weight and staff simulation/override tools. | E10 | [U12](ui/U12/README.md) |
| [E13: Fraud, risk and governed debt resolution](engineering/E13/README.md) | Deliver evidence-based risk operations and the separately governed write-off/recovery workflows without granting the risk system financial authority. | E8, E12 | [U13](ui/U13/README.md) |
| [E14: Reports, statements, closing and support](engineering/E14/README.md) | Deliver complete scoped financial evidence, revision-safe reconciliation feeds, operational reports and truthful business metrics. | E8, E11, E13 | [U14](ui/U14/README.md) |
| [E15: Reconciliation, health and operational control](engineering/E15/README.md) | Make every invariant observable and actionable through read-only detectors, governed worker recovery, emergency controls and tested runbooks. | E14 | [U15](ui/U15/README.md) |
| [E16: Security, concurrency, resilience and capacity qualification](engineering/E16/README.md) | Execute the full release qualification program against a production-shaped staging configuration, preserving financial correctness under every stress and failure. | E15 | [U16](ui/U16/README.md) |
| [E17: Evidence-based provider integration and certification](engineering/E17/README.md) | Implement real adapters only from confirmed contracts and certify capabilities in sandbox before production enablement. | E5, E7, E9, E14 | [U17](ui/U17/README.md) |
| [E18: Production readiness, cutover and operating handover](engineering/E18/README.md) | Execute evidence-based launch gates, controlled first-tenant opening and measured hypercare with accountable owners. | E16, E17 | [U18](ui/U18/README.md) |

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
