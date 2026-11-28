# E4.04 — Implement private payment-account vaulting and immutable versions

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Store agent bank/mobile-money identifiers safely and make every identifier/holder change a new auditable version.

Parent stage: [E4](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E4.03](../E4.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Account entity/version migrations and atomic current-version pointer update.
- [ ] Encrypted identifier storage, keyed-HMAC search token and masked display.
- [ ] Account create/edit/remove APIs with ownership/permission enforcement.
- [ ] Immutable routing snapshot DTO and sensitive-view audit integration.

## Implementation procedure

1. Accept only tenant-enabled payment methods and explicit holder/identifier fields.
2. Encrypt full identifiers in the PII vault and generate masked displays plus versioned normalization/HMAC tokens.
3. Create PENDING_APPROVAL accounts and new immutable versions for holder/identifier edits.
4. Swap current version atomically without altering old snapshots or approval evidence.
5. Enforce agent self-ownership/staff permissions and audit every authorized unmasked view.
6. Soft-remove accounts from future routing while preserving account/version history and published transaction snapshots.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E4.04-AC01 | Changing an identifier creates a new version and cannot UPDATE the previous version. | NOT RUN |
| E4.04-AC02 | A masked API response contains no full account identifier or reversible raw secret. | NOT RUN |
| E4.04-AC03 | Unauthorized unmasking is denied while authorized access creates an audit event. | NOT RUN |
| E4.04-AC04 | Removing/editing an account leaves an already-bound deposit snapshot unchanged. | NOT RUN |
| E4.04-AC05 | Duplicate normalized tokens across agents can produce a fraud signal without raw-value comparison. | NOT RUN |
| E4.04-AC06 | Tenant-A users cannot discover or reveal tenant-B identifiers. | NOT RUN |

## UI and cross-team handoff

- Provide masked account list, version history, new-version editing and limited reveal controls.
- Show that changes apply to future assignments and present approval status distinctly from active selection.

## Boundary and prohibited shortcuts

The account is a real-world payment destination record, not an in-platform wallet or cash balance; no public storage exposure is allowed.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/04 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) · [Section guide](../../../reference/source-guides/domains-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../../reference/source-guides/security-08.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S022](../../../reference/source-guides/database-02.md) | 5.4 `agent_payment_accounts` + versions | section-level |
| [SRC080-S012](../../../reference/source-guides/implementation-01.md) | E4 — Agents, hierarchy, payment accounts | section-level |
| [SRC139-S010](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.6 Existing transactions preserve history | section-level |
| [SRC139-S059](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9. Agent Payment Accounts | section-level |
| [SRC139-S061](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.2 Agent capabilities | section-level |
| [SRC139-S063](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.4 Historical account snapshot | section-level |
| [SRC139-S064](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.5 Editing account identifiers | section-level |
| [SRC139-S065](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.6 Soft removal | section-level |
| [SRC139-S266](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.7 PII/account data minimization | section-level |
| [SRC139-S296](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent | section-level |
| [SRC139-S303](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.1 Snapshot-at-transaction-time rule | section-level |
| [SRC139-S310](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.6 PII Snapshot Retention and Crypto-Erasure | section-level |
| [SRC139-S317](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.6 Agent changes/deactivates bank account | section-level |
| [SRC139-S395](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.16 Payment accounts | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
