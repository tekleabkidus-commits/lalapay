# Source guide — spec/ERRATA-V4.4

Baseline version: **2.1.0**. Classification: **ERRATA**.

Unmodified source: [docs-engineering/spec/ERRATA-V4.4.md](../baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md). SHA-256: `91c22d6165415c17a5fae8c2a7af5b5536b0fb8fa19c7093e6b71a9186dbd078`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.01](../../engineering/E00/E0.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC136-S001: Document preamble and metadata](#src136-s001)
- [SRC136-S002: ERRATA — Authoritative V4.4 Specification](#src136-s002)
- [SRC136-S003: Recorded deviations of the engineering library from the frozen prose baseline (R-001)](#src136-s003)
- [SRC136-S004: Release 2.0 amendments (CHG-0007)](#src136-s004)
- [SRC136-S005: Release 2.1 clarification of amendment 14 (CHG-0008; spec-conformant)](#src136-s005)

<a id="src136-s001"></a>

## SRC136-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: spec/ERRATA-V4.4
doc_version: 2.1.0
status: ERRATA
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src136-s002"></a>

## SRC136-S002 — ERRATA — Authoritative V4.4 Specification

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# ERRATA — Authoritative V4.4 Specification

---

<a id="src136-s003"></a>

## SRC136-S003 — Recorded deviations of the engineering library from the frozen prose baseline (R-001)

Original source lines 11–31. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Recorded deviations of the engineering library from the frozen prose baseline (R-001)

The V4.4 spec is frozen; these audit-driven corrections deviate from its text deliberately. Under the precedence rule (`00-README §3`), **this errata file amends the specification** — the corrections below win over the cited spec wording. Each entry: spec location → corrected rule → justification.

1. **§38.4 rule 6 + evaluation trigger ("ledger balance")** → debit-direction REVERSAL posting (Flows 21/23) validates **AVAILABLE**, not ledger balance. *Justification:* the spec is internally contradictory — §38.5 item 6 and §46.2 already require AVAILABLE; the ledger-balance reading permits draining balance under an in-flight hold, wedging a post-provider-credit debit forever (audit P0-001/INV-013). §38.5/§46.2 are taken as the spec's true intent.
2. **§33.3 withdrawal state list** → extended with `EXCEPTION_REVIEW`, `EXCEPTION_RESOLVED_CREDIT_AGENT`, `EXCEPTION_RESOLVED_UNPAID` (Flow 24, `backend/04 §29A`). *Justification:* the spec's own §16.14-adjacent text acknowledges post-payout provider verification with no terminal path; absence of a state is itself the unsafe condition (audit P0-004).
3. **§16.14 (no definitive-failure branch after payout claim)** → a dual-controlled staff exception path exists (Flow 24) with hold-disposition branching (P1-011). Cancel/redirect remain impossible; the spec's protection intent is preserved and completed.
4. **§21 (emergency controls) as read with §33.3** → cancellation-type emergency policies may never cancel PROCESSING withdrawals; PROCESSING freezes (cause EMERGENCY). *Justification:* §21's own "does not silently destroy already-paid/in-progress transactions" principle; §16.16 attestation cannot be supplied by a system actor (audit P0-005/INV-017).
5. **Ledger entry-type closed list (§38-family)** → gains `WITHDRAWAL_EXCEPTION_CREDIT` as a tenth, finality-class type (DEC-015), because `ADJUSTMENT_CREDIT` is analytics-excluded and would hide a real payout credit from volume/closing.

6. **Provider-initiated reversals/hold revocations (no spec text)** → `domains/25`: typed inbox events (`player_credit.reversed`, `withdrawal_hold.revoked`), deposit reversal case model (deposit stays CONFIRMED; re-credit only via dual-controlled Flow 21), withdrawal dispositions by state (revocation event = release-finality artifact; PROCESSING freezes; PAYOUT_CLAIMED+ ⇒ Flow 24). *Addition* (CHG-0005).
7. **§20 "daily" limits** → tenant-local calendar day boundary, `cap_day` snapshot, consumption/release table (`domains/24`). *Addition; amends the library's `database/01 §10` "tenant timezone is rendering only" to "…except cap windows (`domains/24 §4`)".*
8. **§16 (no player-initiated cancel)** → `player_withdrawal_cancel` feature (`domains/27`), legal only at PLAYER_BALANCE_HELD/AGENT_ASSIGNED, protected reason `PLAYER_CANCELLED_SYSTEM`. *Addition.*
9. **§21 scopes** → agent / threshold / rail scopes realized (`domains/23 §3.1–3.3`); agent-stop is exclusion not lifecycle. *Spec-conformant completion.*
10. **§5.2 templates** → concrete matrix (`security/13`); `security/03` shorthand resolved to §5.4 strings plus a registered extension set. *Addition.*
11. **Feature toggles** → unified catalog/model (`domains/28`), retrofitting §15.1's enablement chain and D-50.6 without behavior change. *Addition.*
12. **§8.4 (staff-keyed top-ups/deductions only; "bank slip sent manually through Telegram/outside the platform")** → agents may *request* a top-up or cash-out in-platform with proof (`domains/29`, features `agent_topup_requests`/`agent_cashout_requests`); the request is a non-financial workflow row and the money still moves only by a staff-permissioned Flow 17/18 execution (§8.4's actor, record set, and "no direct overwrite" rule are unchanged). *Addition.*
13. **§30 / `api/02` ("no reporting on this surface in V1")** → a read-only reconciliation feed exists on the provider surface: `GET /v1/transactions` (finality-time list) and `GET /v1/statements/{YYYY-MM-DD}` (immutable daily statement), feature `tenant_reconciliation_feed` (`api/02 §7–§8`). §34.3's journal-based provider-side reconciliation is unchanged; the feed is the tenant-side counterpart. *Addition; supersedes the `api/02 §3` minimality sentence, which now reads "no reporting beyond the reconciliation feed".*

Additions that extend without contradicting the spec (recorded for completeness): global-ULID reference generation (DEC-001), `operation_reference` staff-op Kind-2 (INV-014), idempotency scope model `(scope_realm, scope_id)`, provider `hold_lifetime_seconds` capability + horizon regime (INV-016), stale-IN_FLIGHT recovery (INV-018), disposition-completeness sweep (INV-019), callback content validation (INV-020).


---

<a id="src136-s004"></a>

## SRC136-S004 — Release 2.0 amendments (CHG-0007)

Original source lines 32–44. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Release 2.0 amendments (CHG-0007)

14. **§37.10/time authority, §34 reporting, prior errata13 and DEC-024:** `domains/20`, `database/01`, `backend/04`, `database/02`, `api/02` replace inferred midnight/G completeness with admitted financial event time, shared writer/exclusive closer drain, canonical source capture and durable checkpoint. `now()` remains transaction-start time, never commit-time proof. Published revisions preserve exact canonical content and historical day windows; later source corrections produce revisioned replacements/notices. V2 reconciliation wire contract/migration → `api/10`; existing v1 checkout/status unchanged. This intentionally changes the 1.5.1 reader/writer contract.
15. **§20/20.1 daily limits and errata7:** `domains/24` defines each limit's consumption event/date basis; assignment days are per assignee; positive customization delta uses confirmation day; refused increase consumes nothing. Player/on-behalf consumption records, historical window handling, query and QA consumers in `database/02/04/05/06/10`, `backend/04`, `qa/05/06` conform to the owner, not a universal request-creation day.
16. **§38.4/§46.5 obligation closure, §50.1.1:** `domains/30`, `domains/06`, `database/02/03`, `backend/04` add WRITTEN_OFF as full policy-approved obligation resolution with no ledger entry, no recovered-money claim and no auto-unblock. Later full external receipt is separately evidenced/policy-gated and creates no float; partial collection is disabled. DEC-025 retains unapproved commercial decisions. Every direct/queued reversal path excludes a writtenoff original.
17. **§50.2 staff-only funding, §29.14 lock order, §38 ledger catalog and §38.5 closed AVAILABLE list:** optional direct parent-to-child transfers (`domains/31`) add Flow25 (`backend/04`), explicit TRANSFER_OUT/TRANSFER_IN entries (`domains/05`, `database/03`), ascending multi-account locks and required source AVAILABLE check. Full linked correction is the same flow's dual staff variant, never independent generic leg reversals. Recipient credit runs Flow23. Feature/permissions/API/query consumers updated in `domains/28`, `security/03/13`, `api/04/05/08`, `backend/01/02/03`, `database/02/06/07/10/11`; DEC-026 controls activation without implicit grant inheritance.
18. **§36 platform dashboard and deferred business96 B-17:** `domains/20`, `frontend/04`, `api/03`, `backend/07` extend existing operational dashboard with defined activity metrics and read-only commercial-source contract. No billing system or pricing choice is introduced; unavailable values are explicitly null/state-classified. DEC-027/B-5 remain open for source/pricing activation; access catalog extensions → `security/03/13`.
19. **§38.4 evaluation trigger:** in addition to in-credit Flow23, an authorized ledger.reverse+MFA staff command may run the same full FIFO evaluator against existing AVAILABLE after release of commitments. It creates no synthetic credit; only actual full REVERSAL postings if affordable. `backend/04`, `domains/06/30`, `api/05`, `backend/03` define the bound command. This closes the recoverable-debt path without weakening no-partial or loss policy.
20. **Spec-conformant correction of 1.5.1 funding consumers:** `domains/29`, `database/07`, `api/04` use the actual linked approval PENDING/APPROVED/REJECTED/EXPIRED/EXECUTED vocabulary; proof hashing happens at upload-persist, proofless approval skips a nonexistent file-state guard only where configured. No new cashout bank-payment workflow.
21. **§3.6 lifecycle dispositions; existing library interpretation D-L3 (historical audit P1-009):** preserve the pre-existing `domains/02 §3` matrix explicitly: SUSPENDED agents retain actions on already assigned/processing withdrawals and already submitted deposits; BLOCKED/RISK_FROZEN agents cannot act on unpaid AWAITING_PAYMENT deposits, but those existing payment windows expire normally rather than being silently early-expired by lifecycle change. BLOCKED/RISK_FROZEN AGENT_ASSIGNED withdrawals still redirect, PROCESSING still freezes, and already-started provider operations complete. This records an existing library deviation from the frozen spec's broader suspension redirection/early-expiry wording; it introduces no new lifecycle behavior in this release. New routing and commitments remain prohibited, and a separately activated emergency policy follows its own explicit disposition rules. *Justification:* preserve the documented completion/window behavior already consumed by domain/API/UX guards without changing provider finality or leaving an implicit precedence conflict. The historical audit remains unchanged evidence, not a current approval to ignore this amendment.

All touched security/financial normative documents implement these amendments or retain spec-conformant guarantees. Frozen spec/audit source files remain unchanged; new conformance obligations and review limitations are recorded in the release audit, not rewritten into historical audit verdicts.


---

<a id="src136-s005"></a>

## SRC136-S005 — Release 2.1 clarification of amendment 14 (CHG-0008; spec-conformant)

Original source lines 45–47. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Release 2.1 clarification of amendment 14 (CHG-0008; spec-conformant)

The admitted writer/exclusive closer design remains the authority. Its scope and availability acceptance rules are clarified in `domains/20 §2.9.4`, `backend/04`, `database/01–02`, and `infrastructure/12 §11`: complete bounded scopes and historical source changes, explicit scope coverage distinct from the tenant checkpoint, no unbounded whole-history capture, and measured contention/cancellation limits. Existing v2 payloads, immutable prior revisions and all 25 money flows are unchanged. Optional append-only optimization boundaries are [previous_safe_through,H); timestamp-only deltas cannot substitute for complete corrected projections. This adds verification constraints and introduces no new deviation from the frozen specification.
