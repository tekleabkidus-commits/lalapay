---
doc_id: docs-external/00
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# Lala Pay — External Documentation Index
## The outward-facing companion library to the internal engineering documentation

**Relationship to the engineering library:** every document here is a *projection* of the internal `/docs` library (document inventory and hashes are listed in the release manifest; external documents move with the library release — `implementation/08 §9`; documentation verification is not software certification). The engineering library remains the single source of truth; when the platform changes, internal docs update first and these projections follow. **The projection discipline:** external documents expose contracts and behavior, never internals — no internal state names beyond the published subsets, no lock orders, no fraud thresholds, no schema details.

---

## Inventory

| # | Document | Audience | Status / gates |
|---|---|---|---|
| `integration/01-lalapay-openapi.yaml` | partner engineers | Machine-readable API contract (OpenAPI version and API version as declared in the file). Derived from `api/02/07/08/09` + `backend/11 §6` (Money pattern); 1.5.0 adds the reconciliation feed, daily statements, `cancel_origin`, reversal event classes. Gate: replace `.example` servers/contacts at launch. |
| `integration/02-INTEGRATION-GUIDE.md` | partner engineers | End-to-end integration walkthrough: auth, deposit/withdrawal flows, webhooks, callbacks, idempotency, errors. |
| `integration/03-CERTIFICATION-GUIDE.md` | partner engineers | The sandbox scenario suite (Spec §31.2 realized) + go-live checklist. Prerequisite for production credentials. |
| `integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md` | provider engineering owners | The capability declaration form (withdrawal mode, idempotency, ack semantics, status visibility). Feeds adapter builds; certified answers per `domains/19`. |
| `partners/05-PAYDROM-PARTNER-BRIEF.md` | Paydrom BD/solutions | 2-page proposition: Lala Pay as one PSP, Ethiopian rails underneath. Unblocks D-50.10 engagement. |
| `partners/06-PAYDROM-QUESTION-LETTER.md` | Paydrom solutions | The formal Spec §27.2 questions as a sendable letter; internal note maps answers to the questionnaire + D-50.10. |
| `tenant/07-TENANT-ONBOARDING-GUIDE.md` | operator project owners | Six-stage onboarding: commercial → configuration → staff → agents → integration → controlled go-live; includes the "rules that surprise new tenants." |
| `tenant/08-BACKOFFICE-USER-GUIDE.md` | tenant staff | Per-role guide (Finance, Agent Manager, Support, Risk, Admin), final statement/revision examples, gated debt write-off and parent-transfer workflows + "things the backoffice will refuse to do." |
| `tenant/09-SALES-ONE-PAGER.md` | operator decision-makers | Problem/product/proof one-pager. Gate: pricing line pending. |
| `agent/10-AGENT-HANDBOOK.md` | agents/sub-agents | Float model, deposit/withdrawal procedure, direct-child transfers where enabled, daily-limit examples, statement revisions, the five non-negotiable rules, security. Gate: Amharic translation (rules in §6 must translate exactly). |
| `web/11-WEBSITE-COPY.md` | public | Full site copy deck with `[BLOCKED: …]` markers for pricing, compliance claims, entity details. Publication gates listed in-document. |
| `integration/12-SANDBOX-GUIDE.md` | partner engineers | Test players, amount-convention fault triggers, callback/webhook drills, rotation drill. **Internal note: normative contract for the sandbox build (E5/`qa/08`).** |
| `integration/13-IFRAME-EMBEDDING-REFERENCE.md` | partner frontend engineers | Embed snippet, origin registration, full postMessage catalog with envelope, resume/multi-tab semantics, the events-are-never-financial-truth rule. |
| `integration/14-API-VERSIONING-POLICY.md` | partner engineering leads | Non-breaking vs breaking, deprecation lifecycle with notice periods, stability guarantees (codes, statuses, signatures, idempotency), changelog process. Notice values referenced from agreements. |
| `tenant/15-PRODUCT-DECK-OUTLINE.md` | internal (sales) | 13-slide script + appendix slides + deck gates (pricing, market figures, screenshots pending demo env). |
| `tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md` | internal + MSA attachment | SLA schedule template (bracketed values pending sign-off), status-page copy, incident templates C1–C5, internal severity mapping. Gate: business sign-off + one counsel pass. |
| `business/96-BUSINESS-READINESS.md` | **INTERNAL only** | The B-register: 18 business workstreams across three tiers with owners, gates, sequencing; linked to `98` ODR items and publication gates. |

## Placeholder policy

`lalapay.example` domains/emails are deliberate placeholders throughout — one global find-replace at launch. No document makes licensing/compliance claims; those are gated on the Tier-1 legal workstream (see the business-readiness discussion) and must be inserted only with counsel sign-off.

## Maintenance rules

1. A change to `api/02`, `api/07–09`, or `domains/18–19` triggers a review of `integration/01–04` in the same cycle.
2. Certification-suite changes flow both ways: `03` here ↔ `qa/08` internally must describe the same scenarios.
3. The agent handbook's §6 rules are behavioral mirrors of platform enforcement — if the platform rule changes, the handbook changes in the same release, in both languages.
4. New external documents get a row here; nothing ships to a partner or tenant without an inventory entry and a named internal source.

## Release-2.0 projection note (CHG-0007)

The six selected changes are now specified across owner and consumer documents: correct daily-limit events, final statement completeness/revisions, consistent totals, policy-gated full debt write-off, optional parent-to-direct-child transfers, and extension of the existing Lala Pay platform dashboard. The handbook and backoffice guide explain them without implementation details. New capabilities are available only after implementation, validation and their stated enablement/policy gates; this package does not assert that software has been built or deployed. Cash-out remains the existing manual finance deduction and external bank-payment process.
