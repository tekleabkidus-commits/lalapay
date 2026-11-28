---
doc_id: docs-external/tenant/16
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# Lala Pay — SLA Schedule & Incident Communications
## The service-level commitments template and the exact words we use when things break

**Audience:** internal + tenant-facing (the SLA schedule attaches to the MSA; the templates are operations tooling). **All bracketed numbers are proposals pending business sign-off** — they become commitments only via the agreement. Internal linkage: severities map to `operations/01–11` runbook classes; measurement sources are the Health Center metrics.

---

## Part A — SLA Schedule (MSA attachment template)

### A1. Service availability

Platform availability target: **[99.9%] monthly**, measured on the transaction-processing API and checkout availability (synthetic probes, published measurement method). Exclusions: scheduled maintenance per A4, force majeure, failures of the tenant's own integration/provider dependencies, and suspensions under the agreement's compliance terms. Service credits: **[5% / 10% / 25%]** of the monthly platform fee at **[<99.9% / <99.5% / <99.0%]**, claimed within 30 days, sole remedy for availability.

### A2. Support response & resolution targets

| Severity | Definition | Response | Update cadence | Target resolution/workaround |
|---|---|---|---|---|
| **SEV-1** | Money movement stopped or at risk platform/tenant-wide (deposits or withdrawals down; suspected financial-integrity issue) | **[15 min]**, 24/7 | every **[30 min]** | **[4 h]** workaround |
| **SEV-2** | Material degradation (one method down; delays breaching player expectations; backoffice money functions impaired) | **[1 h]**, 24/7 | every **[2 h]** | **[1 business day]** |
| **SEV-3** | Non-financial function impaired; workaround exists | **[4 business h]** | daily | **[5 business days]** |
| **SEV-4** | Questions, cosmetic issues, requests | **[1 business day]** | — | best effort |

Response = a qualified human engaged, not an auto-ack. Financial-ambiguity events (a transaction neither of us can immediately prove settled) are always SEV-1 regardless of volume — one player's double-payment risk is enough.

### A3. Transaction-processing service levels

Checkout session creation p95 latency **[< 2 s]**; webhook first-delivery attempt within **[60 s]** of the event; status API freshness within **[10 s]** of state change. *(These are performance targets, not credit-bearing SLAs, unless the agreement says otherwise.)*

### A4. Maintenance

Scheduled maintenance with **[7 days]** notice, in the published low-traffic window **[Wed 04:00–06:00 EAT]**, designed as zero-downtime; anything expected to interrupt processing gets **[14 days]** notice and tenant confirmation. Emergency security maintenance may proceed with best-effort notice.

### A5. Incident communication commitments

Status page (Part B) as the public record; direct notification to registered tenant contacts for SEV-1/SEV-2 within the A2 response window; post-incident report for every SEV-1 within **[5 business days]** (timeline, impact, root cause, corrective actions); **security/data incidents** affecting tenant data notified within **[legal/regulatory timeline — counsel to set]**, with facts known at notification time clearly separated from investigation-pending items.

---

## Part B — Status page copy

**Components:** Transaction Processing (Deposits) · Transaction Processing (Withdrawals) · Checkout · Provider API · Backoffice · Webhooks/Notifications. **States:** Operational · Degraded Performance · Partial Outage · Major Outage · Maintenance.

Standing header: *"This page reports Lala Pay platform status. Issues specific to a payment rail (e.g., a mobile-money service interruption) or to an operator's own systems are noted here when they affect processing, but originate outside the platform."*

---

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

## Part D — Internal mapping (not distributed)

SEV-1 ⇔ page-class alerts (financial invariants, ledger drift, AMBIGUOUS-age, DB/queue outage runbooks) · SEV-2 ⇔ degraded-class (provider circuit open, method outage, webhook exhaustion) · status-page components map to Health Center panels. The C1 "funds not at risk" line may only be sent when the invariant sweeps are green — otherwise use the verification-first wording; that rule is absolute. **Gates:** every bracketed value → business sign-off before any MSA references this schedule; C-templates → counsel review once (then they're standing tools); D-L-register: add SLA values as a decision row on adoption.
