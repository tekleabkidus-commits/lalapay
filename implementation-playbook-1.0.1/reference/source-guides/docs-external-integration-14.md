# Source guide — docs-external/integration/14

Baseline version: **2.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/14-API-VERSIONING-POLICY.md](../baseline-2.1.0/docs-external/integration/14-API-VERSIONING-POLICY.md). SHA-256: `6fbd5875917db03457279434511bcb2b63edc8e00100d1a205893f98ac57a4e8`.

Primary planning allocation: [E5](../../engineering/E05/README.md). Consuming work packages: [E14.04](../../engineering/E14/E14.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC149-S001: Document preamble and metadata](#src149-s001)
- [SRC149-S002: Lala Pay — API Versioning, Deprecation & Changelog Policy](#src149-s002)
- [SRC149-S003: What changes without warning, what never changes without notice, and how you'll hear about it](#src149-s003)
- [SRC149-S004: 1. Versioning model](#src149-s004)
- [SRC149-S005: 2. What counts as non-breaking (may appear any time, no action required)](#src149-s005)
- [SRC149-S006: 3. What counts as breaking (never inside a major version)](#src149-s006)
- [SRC149-S007: 4. Deprecation lifecycle](#src149-s007)
- [SRC149-S008: 5. The parts with special stability guarantees](#src149-s008)
- [SRC149-S009: 6. Changelog](#src149-s009)
- [SRC149-S010: 7. Your side of the contract](#src149-s010)
- [SRC149-S011: 8. Reconciliation v2 migration (documentation release 2.0.0)](#src149-s011)

<a id="src149-s001"></a>

## SRC149-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/integration/14
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src149-s002"></a>

## SRC149-S002 — Lala Pay — API Versioning, Deprecation & Changelog Policy

Original source lines 10–10. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — API Versioning, Deprecation & Changelog Policy

---

<a id="src149-s003"></a>

## SRC149-S003 — What changes without warning, what never changes without notice, and how you'll hear about it

Original source lines 11–16. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## What changes without warning, what never changes without notice, and how you'll hear about it

**Audience:** partner engineering leads. This policy is contractual in spirit: notice periods here are commitments referenced from partner agreements. *(Notice-period values below are Lala Pay defaults; your agreement may specify longer.)*

---


---

<a id="src149-s004"></a>

## SRC149-S004 — 1. Versioning model

Original source lines 17–20. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Versioning model

The API is versioned in the path (`/v1/...`). A major version is a **stability contract**: within it, we make only non-breaking changes. Breaking changes ship as a new major version (`/v2/...`) running **in parallel** with the old one through a published migration window — you migrate on your schedule within it, never on ours.


---

<a id="src149-s005"></a>

## SRC149-S005 — 2. What counts as non-breaking (may appear any time, no action required)

Original source lines 21–27. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. What counts as non-breaking (may appear any time, no action required)

- New endpoints; new **optional** request fields; new response fields; new enum values in fields documented as open (event types, method codes, error `code`s); new webhook event types; new headers.
- Relaxed validation; higher limits; performance changes; new locales.

**Your obligations that make this safe (build these in from day one):** ignore unknown response fields, unknown webhook event types, and unknown postMessage events; branch on error `code` (never on `message` text); treat documented-closed enums (`direction`, session `status`, transaction public statuses) as closed and everything else as open.


---

<a id="src149-s006"></a>

## SRC149-S006 — 3. What counts as breaking (never inside a major version)

Original source lines 28–31. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. What counts as breaking (never inside a major version)

Removing/renaming fields or endpoints; changing a field's type or meaning; adding required request fields; removing values from **closed** enums; changing authentication or signature construction; changing idempotency or webhook-signing semantics; tightening validation in ways that reject previously-valid requests.


---

<a id="src149-s007"></a>

## SRC149-S007 — 4. Deprecation lifecycle

Original source lines 32–42. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Deprecation lifecycle

```text
ANNOUNCED  → changelog entry + email to your technical contacts; migration guide published
DEPRECATED → responses carry Deprecation and Sunset headers with the retirement date;
             sandbox offers the replacement immediately
SUNSET     → minimum notice elapsed; old surface retired
```

Minimum notice: **6 months** for any breaking change / major-version sunset; **90 days** for retiring an individual deprecated endpoint or field within a version; **12 months** parallel-run minimum for a major version. Security-critical changes (e.g., a signature-scheme vulnerability) may compress these windows — with direct engineering-contact coordination, never a silent switch.


---

<a id="src149-s008"></a>

## SRC149-S008 — 5. The parts with special stability guarantees

Original source lines 43–50. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. The parts with special stability guarantees

- **Error `code` strings:** never renamed or re-meaning'd. Deprecation = a new code introduced, both emitted where feasible, old one retired on the §4 schedule.
- **Public status values:** the deposit/withdrawal public projections are closed sets per major version.
- **Signature schemes (requests, callbacks, webhooks):** changes are versioned with dual-acceptance overlap windows, exactly like secret rotation — zero-downtime migration is our problem to guarantee, verified in sandbox before production.
- **Idempotency semantics** and the permanence of `provider_intent_reference` deduplication: invariant across versions.
- **Webhook envelope:** additive within a `version`; a breaking envelope change bumps the envelope `version` field and both versions deliver during your migration window (per-endpoint configurable).


---

<a id="src149-s009"></a>

## SRC149-S009 — 6. Changelog

Original source lines 51–54. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Changelog

A dated, append-only changelog is published in the developer portal, one entry per change with: classification (non-breaking / deprecation / breaking), affected surfaces, action required (usually "none"), and effective/sunset dates. Subscribe your engineering alias — deprecations and breaking changes are **also emailed**; non-breaking changes are changelog-only. Sandbox always receives changes at least **2 weeks** before production, so your CI against sandbox is your early-warning system.


---

<a id="src149-s010"></a>

## SRC149-S010 — 7. Your side of the contract

Original source lines 55–58. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Your side of the contract

Keep a current technical contact registered · run your integration tests against sandbox on a schedule · migrate within published windows (we'll nudge at 50% and 90% of a sunset window) · report suspected undocumented changes with `correlation_id`s — an unannounced breaking change on our side is treated as an incident, not a support ticket.


---

<a id="src149-s011"></a>

## SRC149-S011 — 8. Reconciliation v2 migration (documentation release 2.0.0)

Original source lines 59–65. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Reconciliation v2 migration (documentation release 2.0.0)

The v1 reconciliation list/statement proposal had an unsafe completeness assumption. Wire-v2 reconciliation introduces captured feed pages, explicit OPEN/CLOSING/FINAL, immutable full-content statement revisions, a new canonical digest payload and durable replacement notices. These are breaking semantics, so they use `/v2/transactions`, `/v2/statements/{day}` and `/v2/statement-notices`; v1 checkout, status-by-reference and callbacks are unchanged. `closed` is retained as a state==FINAL alias, not as a claim that clients can ignore revisions.

The legacy v1 list/statement endpoints stay unavailable at proposed launch (`503 SERVICE_UNAVAILABLE`) pending a separately certified compatibility plan. This is a documentation baseline, **not evidence of deployed clients or authorization to disable an existing service without notice**. Before any real rollout, inventory clients, honor the published notice/parallel-run commitments above, announce the digest/version change and complete certification E6. A legacy adapter may only be enabled after proving it preserves promised semantics safely; never serve a falsely FINAL statement to maintain availability.

Migration checklist: consume `state`; bind pages to revision/snapshot; implement exact canonical digest; add notice polling and atomic day replacement/dedup; handle CLOSING/null previews, zero activity and snapshot expiry; validate the three shared fixtures; record sandbox execution evidence. Library documentation version2.0.0 does not silently version unrelated API surfaces.
