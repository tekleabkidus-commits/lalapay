# SUP-008 — Database fixture credentials and source registry reconciliation

Recorded 2026-09-09 UTC. Request: S1B-SRC-003, raised by S1A for E0.03. Authority: delegated supervision within the documented requirements. Disposition: **no inferred synthetic-secret exemption; complete the amendment proposal and independent work while authenticated credential issuance remains gated**. This is a source interpretation and work assignment, not an application defect or a change to frozen source 2.1.0.

## Decision and source basis

The lead read security/09 sections 1–5, infrastructure/02 sections 1–5, database/01 sections 4 and 12, and implementation/08 sections 4–7 and 11. database/01 explicitly requires database credentials in the platform store. security/09 section 2 forbids provisioning a class absent from its eight-row inventory; database credentials have no row. infrastructure/02 permits synthetic local and ephemeral CI environments, but it does not exempt their credentials from that inventory or refs-only handling. Neither source identifies a controlling exception that the lead can apply without changing the requirement.

Accordingly, **do not issue or inject authenticated PostgreSQL fixture credentials under a supposed existing exception**. Keep already unbound synthetic value fixtures and pure adapter/contract work available. Do not substitute trust/anonymous authentication, a shared privileged connection, environment renaming, a catch-all existing secret class, or direct credential configuration to claim the missing authenticated path is covered. This decision does not ban real PostgreSQL testing; it identifies the exact prerequisite for its authenticated credential path.

The source's change procedure provides the resolution path. Prepare the missing inventory reconciliation as a concrete candidate, preserving the original package. A change from forbidden to permitted provisioning is behavior-affecting security-normative content, not a typo or a planning-only clarification. implementation/08 requires version/change-control evidence and at least two distinct reviewers collectively including the MAJOR architecture-owner role (section 4) and a qualified security engineer (section 7), with exact roles and artifact identities recorded. Section 11 explicitly distinguishes agent review from that qualified approval. The lead and reviewer can complete authoring and agent review but cannot relabel themselves as the missing qualified approval. No frozen source, active reference pointer or namespace policy is changed by this decision.

## Work authorized now

1. S1A continues the five REQ-008 repair retests, required-variable inventory, reference validation, use-time resolver/connector seams, safe startup/readiness behavior and negative fixtures that do not provision the absent class. Continue dependency-ready migration lint and deployment/CI preparation with actual runtime checks labelled accurately.
2. The lead supplies [the exact candidate amendment](source-amendments/DB-CREDENTIAL-REGISTRY-PROPOSAL.md). S1B reviews its scope and consistency as an agent, recording any defects and all remaining qualified-review gates. S1A supplies implementation impacts and source-version/change-control packaging work after that review, without publishing or adopting a new baseline.
3. Service definitions, role/grant SQL, connection fixtures and test orchestration may be authored and independently inspected now. Credentials remain absent/unbound until SUP-G004-A's source and qualified test-execution prerequisites are satisfied; unexecuted authenticated scenarios stay NOT_RUN/BLOCKED. Syntax, unit and fake-adapter results never stand in for real role isolation.
4. Preserve refs-only config/cache, canonical plane/namespace validation, a single audited use-time resolver, redacted evidence, separate role identities, TLS requirements and cleanup expectations in both the proposal and implementation. Do not manufacture hosted store capabilities, rotation contracts, credentials or operational facts.

## SUP-G004 — Credential inventory reconciliation

- Owner: E0.03 infrastructure/security contract, E0.04 database fixture consumers; source owners security/09 and database/01.
- Status: OPEN / SOURCE_AMENDMENT_AND_QUALIFIED_REVIEW_REQUIRED.
- Immediate affected behavior: issuing/injecting authenticated local/CI PostgreSQL fixture credentials. Hosted namespace provisioning, real store parity, deployment and capability enablement remain independently gated.
- Closure evidence: exact reviewed owner amendment with required version/change-control records and qualified review; adopted source identity and inventory-to-namespace mapping; then actual resolver/config/log secrecy, wrong-plane/role isolation, lifecycle/cleanup and authenticated PostgreSQL test results against the accepted implementation snapshot. A documentation approval alone is not runtime acceptance.
- Not blocked: existing REQ-008 retests, source and code preparation that does not exercise this credential path, and independent UI U0 work.

S1A appends the decision and gate to E0/E0.03/E0.04 execution and current handoff records; affected downstream records must carry it until closure. S1B records this precise scope and tests the eventual implementation independently. The supervisor tracks the gate and seeks only the concrete missing qualified input after the reviewable proposal is complete. No stage acceptance or blanket halt is granted.

## Gate phases — authorization to test is distinct from acceptance

Recorded after the initial proposal retest, alongside SUP-009's additional TLS-key scope. These phases clarify the future sequence and do not satisfy any prerequisite now:

1. **SUP-G004-A: source and qualified test-execution authority.** Complete/adopt the exact owner amendment through the documented process, record the qualified architecture/security reviews of the immutable fixture contract/code and explicitly authorize only its bounded local/CI qualification run. This must precede operational fixture credential/key issuance. Agent review and a draft package do not close this phase.
2. **SUP-G004-B: actual fixture qualification.** Once A is satisfied, the specifically authorized isolated test run may issue its per-run material to collect runtime evidence. Verify fixture TLS before enabling credential-bearing client connections; run the accepted negative/isolation/audit/lifecycle/cleanup checks and independently assess results. Until B passes, the fixture has no accepted qualification or downstream readiness. This prevents requiring successful runtime evidence before the authorized test that produces it can run.
3. **SUP-G004-C: hosted/operational qualification.** Hosted namespace/store parity, credentials, rotation/break-glass, deployment and capability activation require their own qualified contracts and actual evidence. A/B passing cannot close this phase or grant hosted provisioning.

The parent gate remains open for its unresolved phases. Record phase A's exact permitted run scope and identities rather than interpreting an open parent gate as either blanket permission or a permanent prohibition on the authorized qualification run. At this decision, A, B and C are all OPEN, and operational issuance remains prohibited. The frozen source baseline still has no exemption.
