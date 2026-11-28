# Source guide — docs-external/tenant/16

Baseline version: **1.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md](../baseline-2.1.0/docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md). SHA-256: `be72a0f2ba9febf28d1e6a4c9738f7299e8728e46b9dce61bd3098bc5266dde9`.

Primary planning allocation: [E18](../../engineering/E18/README.md). Consuming work packages: [E15.05](../../engineering/E15/E15.05/README.md), [E18.01](../../engineering/E18/E18.01/README.md), [E18.05](../../engineering/E18/E18.05/README.md), [U18.04](../../ui/U18/U18.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC159-S001: Document preamble and metadata](#src159-s001)
- [SRC159-S002: Lala Pay — SLA Schedule & Incident Communications](#src159-s002)
- [SRC159-S003: The service-level commitments template and the exact words we use when things break](#src159-s003)
- [SRC159-S004: Part A — SLA Schedule (MSA attachment template)](#src159-s004)
- [SRC159-S005: A1. Service availability](#src159-s005)
- [SRC159-S006: A2. Support response & resolution targets](#src159-s006)
- [SRC159-S007: A3. Transaction-processing service levels](#src159-s007)
- [SRC159-S008: A4. Maintenance](#src159-s008)
- [SRC159-S009: A5. Incident communication commitments](#src159-s009)
- [SRC159-S010: Part B — Status page copy](#src159-s010)
- [SRC159-S011: Part C — Incident notification templates](#src159-s011)
- [SRC159-S012: Part D — Internal mapping (not distributed)](#src159-s012)

<a id="src159-s001"></a>

## SRC159-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/tenant/16
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src159-s002"></a>

## SRC159-S002 — Lala Pay — SLA Schedule & Incident Communications

Original source lines 9–9. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — SLA Schedule & Incident Communications

---

<a id="src159-s003"></a>

## SRC159-S003 — The service-level commitments template and the exact words we use when things break

Original source lines 10–15. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The service-level commitments template and the exact words we use when things break

**Audience:** internal + tenant-facing (the SLA schedule attaches to the MSA; the templates are operations tooling). **All bracketed numbers are proposals pending business sign-off** — they become commitments only via the agreement. Internal linkage: severities map to `operations/01–11` runbook classes; measurement sources are the Health Center metrics.

---


---

<a id="src159-s004"></a>

## SRC159-S004 — Part A — SLA Schedule (MSA attachment template)

Original source lines 16–17. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part A — SLA Schedule (MSA attachment template)


---

<a id="src159-s005"></a>

## SRC159-S005 — A1. Service availability

Original source lines 18–21. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A1. Service availability

Platform availability target: **[99.9%] monthly**, measured on the transaction-processing API and checkout availability (synthetic probes, published measurement method). Exclusions: scheduled maintenance per A4, force majeure, failures of the tenant's own integration/provider dependencies, and suspensions under the agreement's compliance terms. Service credits: **[5% / 10% / 25%]** of the monthly platform fee at **[<99.9% / <99.5% / <99.0%]**, claimed within 30 days, sole remedy for availability.


---

<a id="src159-s006"></a>

## SRC159-S006 — A2. Support response & resolution targets

Original source lines 22–32. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A2. Support response & resolution targets

| Severity | Definition | Response | Update cadence | Target resolution/workaround |
|---|---|---|---|---|
| **SEV-1** | Money movement stopped or at risk platform/tenant-wide (deposits or withdrawals down; suspected financial-integrity issue) | **[15 min]**, 24/7 | every **[30 min]** | **[4 h]** workaround |
| **SEV-2** | Material degradation (one method down; delays breaching player expectations; backoffice money functions impaired) | **[1 h]**, 24/7 | every **[2 h]** | **[1 business day]** |
| **SEV-3** | Non-financial function impaired; workaround exists | **[4 business h]** | daily | **[5 business days]** |
| **SEV-4** | Questions, cosmetic issues, requests | **[1 business day]** | — | best effort |

Response = a qualified human engaged, not an auto-ack. Financial-ambiguity events (a transaction neither of us can immediately prove settled) are always SEV-1 regardless of volume — one player's double-payment risk is enough.


---

<a id="src159-s007"></a>

## SRC159-S007 — A3. Transaction-processing service levels

Original source lines 33–36. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A3. Transaction-processing service levels

Checkout session creation p95 latency **[< 2 s]**; webhook first-delivery attempt within **[60 s]** of the event; status API freshness within **[10 s]** of state change. *(These are performance targets, not credit-bearing SLAs, unless the agreement says otherwise.)*


---

<a id="src159-s008"></a>

## SRC159-S008 — A4. Maintenance

Original source lines 37–40. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A4. Maintenance

Scheduled maintenance with **[7 days]** notice, in the published low-traffic window **[Wed 04:00–06:00 EAT]**, designed as zero-downtime; anything expected to interrupt processing gets **[14 days]** notice and tenant confirmation. Emergency security maintenance may proceed with best-effort notice.


---

<a id="src159-s009"></a>

## SRC159-S009 — A5. Incident communication commitments

Original source lines 41–46. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A5. Incident communication commitments

Status page (Part B) as the public record; direct notification to registered tenant contacts for SEV-1/SEV-2 within the A2 response window; post-incident report for every SEV-1 within **[5 business days]** (timeline, impact, root cause, corrective actions); **security/data incidents** affecting tenant data notified within **[legal/regulatory timeline — counsel to set]**, with facts known at notification time clearly separated from investigation-pending items.

---


---

<a id="src159-s010"></a>

## SRC159-S010 — Part B — Status page copy

Original source lines 47–54. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part B — Status page copy

**Components:** Transaction Processing (Deposits) · Transaction Processing (Withdrawals) · Checkout · Provider API · Backoffice · Webhooks/Notifications. **States:** Operational · Degraded Performance · Partial Outage · Major Outage · Maintenance.

Standing header: *"This page reports Lala Pay platform status. Issues specific to a payment rail (e.g., a mobile-money service interruption) or to an operator's own systems are noted here when they affect processing, but originate outside the platform."*

---


---

<a id="src159-s011"></a>

## SRC159-S011 — Part C — Incident notification templates

Original source lines 55–75. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part C — Incident notification templates

*(Sent to registered tenant technical/ops contacts. Discipline: facts, impact, action, next update time — never speculation about cause, never blame in the first message, never the word "hack/breach" outside a confirmed security notification drafted with counsel.)*

**C1 — Initial (SEV-1/2), send within the A2 response window:**
> **[Lala Pay] Incident — {component} — investigating**
> Since **{time EAT}** we are investigating **{observable symptom, e.g., "delayed deposit confirmations"}** affecting **{scope}**. Player funds are **{not at risk / being verified — chosen carefully; if unverified, say "we are verifying transaction integrity as our first priority"}**. In-flight transactions remain tracked end-to-end and will complete or resolve through their normal lifecycle — no transaction is lost when processing is delayed.
> **What you should do:** {nothing / advise support teams X / pause promotion Y}.
> Next update by **{time}**. Ref: **{INC-…}**.

**C2 — Update:** ref, what changed, current impact, revised next-update time. Send *on cadence even when nothing changed* ("no change; still investigating") — silence is the real SLA breach.

**C3 — Resolution:**
> **[Lala Pay] Resolved — {component}** — resolved at **{time}**; duration **{X}**; impact **{final scope, counts if known}**. All in-flight transactions have **{completed / been resolved via their recovery process}**; **no transaction was double-processed or lost** *(only if verified — otherwise state the verification status and its ETA)*. Post-incident report follows within {A5 window}. Ref {INC-…}.

**C4 — Maintenance notice:** window (EAT), expected impact ("none expected — zero-downtime deployment"), what to avoid scheduling, contact.

**C5 — Post-incident report skeleton:** Summary · Timeline (UTC+EAT) · Impact (transactions affected, by outcome; explicitly: financial-integrity verification result) · Root cause (plain language) · What worked / what didn't · Corrective actions with owners and dates · SLA determination (credit-bearing or not, per A1).

---


---

<a id="src159-s012"></a>

## SRC159-S012 — Part D — Internal mapping (not distributed)

Original source lines 76–78. Mapping: document-level fallback. Review queue: E15.05, E18.01, E18.05, U18.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part D — Internal mapping (not distributed)

SEV-1 ⇔ page-class alerts (financial invariants, ledger drift, AMBIGUOUS-age, DB/queue outage runbooks) · SEV-2 ⇔ degraded-class (provider circuit open, method outage, webhook exhaustion) · status-page components map to Health Center panels. The C1 "funds not at risk" line may only be sent when the invariant sweeps are green — otherwise use the verification-first wording; that rule is absolute. **Gates:** every bracketed value → business sign-off before any MSA references this schedule; C-templates → counsel review once (then they're standing tools); D-L-register: add SLA values as a decision row on adoption.
