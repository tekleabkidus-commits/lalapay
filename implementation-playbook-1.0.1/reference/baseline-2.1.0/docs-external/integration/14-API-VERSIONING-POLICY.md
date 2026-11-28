---
doc_id: docs-external/integration/14
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# Lala Pay — API Versioning, Deprecation & Changelog Policy
## What changes without warning, what never changes without notice, and how you'll hear about it

**Audience:** partner engineering leads. This policy is contractual in spirit: notice periods here are commitments referenced from partner agreements. *(Notice-period values below are Lala Pay defaults; your agreement may specify longer.)*

---

## 1. Versioning model

The API is versioned in the path (`/v1/...`). A major version is a **stability contract**: within it, we make only non-breaking changes. Breaking changes ship as a new major version (`/v2/...`) running **in parallel** with the old one through a published migration window — you migrate on your schedule within it, never on ours.

## 2. What counts as non-breaking (may appear any time, no action required)

- New endpoints; new **optional** request fields; new response fields; new enum values in fields documented as open (event types, method codes, error `code`s); new webhook event types; new headers.
- Relaxed validation; higher limits; performance changes; new locales.

**Your obligations that make this safe (build these in from day one):** ignore unknown response fields, unknown webhook event types, and unknown postMessage events; branch on error `code` (never on `message` text); treat documented-closed enums (`direction`, session `status`, transaction public statuses) as closed and everything else as open.

## 3. What counts as breaking (never inside a major version)

Removing/renaming fields or endpoints; changing a field's type or meaning; adding required request fields; removing values from **closed** enums; changing authentication or signature construction; changing idempotency or webhook-signing semantics; tightening validation in ways that reject previously-valid requests.

## 4. Deprecation lifecycle

```text
ANNOUNCED  → changelog entry + email to your technical contacts; migration guide published
DEPRECATED → responses carry Deprecation and Sunset headers with the retirement date;
             sandbox offers the replacement immediately
SUNSET     → minimum notice elapsed; old surface retired
```

Minimum notice: **6 months** for any breaking change / major-version sunset; **90 days** for retiring an individual deprecated endpoint or field within a version; **12 months** parallel-run minimum for a major version. Security-critical changes (e.g., a signature-scheme vulnerability) may compress these windows — with direct engineering-contact coordination, never a silent switch.

## 5. The parts with special stability guarantees

- **Error `code` strings:** never renamed or re-meaning'd. Deprecation = a new code introduced, both emitted where feasible, old one retired on the §4 schedule.
- **Public status values:** the deposit/withdrawal public projections are closed sets per major version.
- **Signature schemes (requests, callbacks, webhooks):** changes are versioned with dual-acceptance overlap windows, exactly like secret rotation — zero-downtime migration is our problem to guarantee, verified in sandbox before production.
- **Idempotency semantics** and the permanence of `provider_intent_reference` deduplication: invariant across versions.
- **Webhook envelope:** additive within a `version`; a breaking envelope change bumps the envelope `version` field and both versions deliver during your migration window (per-endpoint configurable).

## 6. Changelog

A dated, append-only changelog is published in the developer portal, one entry per change with: classification (non-breaking / deprecation / breaking), affected surfaces, action required (usually "none"), and effective/sunset dates. Subscribe your engineering alias — deprecations and breaking changes are **also emailed**; non-breaking changes are changelog-only. Sandbox always receives changes at least **2 weeks** before production, so your CI against sandbox is your early-warning system.

## 7. Your side of the contract

Keep a current technical contact registered · run your integration tests against sandbox on a schedule · migrate within published windows (we'll nudge at 50% and 90% of a sunset window) · report suspected undocumented changes with `correlation_id`s — an unannounced breaking change on our side is treated as an incident, not a support ticket.

## 8. Reconciliation v2 migration (documentation release 2.0.0)

The v1 reconciliation list/statement proposal had an unsafe completeness assumption. Wire-v2 reconciliation introduces captured feed pages, explicit OPEN/CLOSING/FINAL, immutable full-content statement revisions, a new canonical digest payload and durable replacement notices. These are breaking semantics, so they use `/v2/transactions`, `/v2/statements/{day}` and `/v2/statement-notices`; v1 checkout, status-by-reference and callbacks are unchanged. `closed` is retained as a state==FINAL alias, not as a claim that clients can ignore revisions.

The legacy v1 list/statement endpoints stay unavailable at proposed launch (`503 SERVICE_UNAVAILABLE`) pending a separately certified compatibility plan. This is a documentation baseline, **not evidence of deployed clients or authorization to disable an existing service without notice**. Before any real rollout, inventory clients, honor the published notice/parallel-run commitments above, announce the digest/version change and complete certification E6. A legacy adapter may only be enabled after proving it preserves promised semantics safely; never serve a falsely FINAL statement to maintain availability.

Migration checklist: consume `state`; bind pages to revision/snapshot; implement exact canonical digest; add notice polling and atomic day replacement/dedup; handle CLOSING/null previews, zero activity and snapshot expiry; validate the three shared fixtures; record sandbox execution evidence. Library documentation version2.0.0 does not silently version unrelated API surfaces.
