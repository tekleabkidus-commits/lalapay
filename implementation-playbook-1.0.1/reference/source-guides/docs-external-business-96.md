# Source guide — docs-external/business/96

Baseline version: **2.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/business/96-BUSINESS-READINESS.md](../baseline-2.1.0/docs-external/business/96-BUSINESS-READINESS.md). SHA-256: `12a69f90967ca6e7d34302b12e7f3826018b819c575e15cae261e6532f591f07`.

Primary planning allocation: [E18](../../engineering/E18/README.md). Consuming work packages: [E18.01](../../engineering/E18/E18.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC142-S001: Document preamble and metadata](#src142-s001)
- [SRC142-S002: 96 — BUSINESS READINESS REGISTER](#src142-s002)
- [SRC142-S003: Everything Lala Pay needs as a business that no engineering document can provide](#src142-s003)
- [SRC142-S004: Tier 1 — Existential (block first real money)](#src142-s004)
- [SRC142-S005: Tier 2 — Commercial model (block selling)](#src142-s005)
- [SRC142-S006: Tier 3 — Operational & company readiness (block scaling, not building)](#src142-s006)
- [SRC142-S007: Sequencing view](#src142-s007)
- [SRC142-S008: Linkage rules](#src142-s008)
- [SRC142-S009: Release-2.0 policy boundaries (CHG-0007)](#src142-s009)

<a id="src142-s001"></a>

## SRC142-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/business/96
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src142-s002"></a>

## SRC142-S002 — 96 — BUSINESS READINESS REGISTER

Original source lines 10–10. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# 96 — BUSINESS READINESS REGISTER

---

<a id="src142-s003"></a>

## SRC142-S003 — Everything Lala Pay needs as a business that no engineering document can provide

Original source lines 11–17. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Everything Lala Pay needs as a business that no engineering document can provide

**Classification:** INTERNAL — not for distribution. Companion to the engineering library's `98-OPEN-DECISION-REGISTER.md`: that register holds *product* decisions; this one holds *business/legal/commercial* workstreams. Same discipline: every item has an ID, an owner slot, a gate it blocks, and a status. Nothing on this list is optional for launch unless its row says so.
**Statuses:** `NOT STARTED` · `IN PROGRESS` · `DONE` · `BLOCKED(by)`.

---


---

<a id="src142-s004"></a>

## SRC142-S004 — Tier 1 — Existential (block first real money)

Original source lines 18–27. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Tier 1 — Existential (block first real money)

**B-1 · Ethiopian regulatory position.** Obtain a written opinion from Ethiopian counsel that the Lala Pay model — platform never holds or transmits funds; agents pay tenants directly; players pay agents directly; Lala Pay moves ledger entries only — does not constitute a licensable payment-system/payment-instrument activity under current NBE directives, and covers the betting-adjacency question (National Lottery Administration exposure sits with tenants; confirm ours). Deliverable: the opinion + the exact public claims it permits (feeds `web/11` Security & Trust gates). **Owner:** founder + counsel. **Gate:** blocks first production transaction and all public compliance wording. **Status:** NOT STARTED.

**B-2 · AML/CFT program.** A documented program, not tooling: agent KYC standard (who verifies, which documents, refresh cycle), suspicious-activity reporting procedure to the Financial Intelligence Service, named compliance officer, record-keeping policy. Resolves the legal classes behind retention decision D-50.8. **Owner:** founder (+ counsel review). **Gate:** blocks go-live; D-50.8 resolution depends on it. **Status:** NOT STARTED.

**B-3 · Paydrom engagement.** Commercial track for the fenced epic: NDA → send `partners/05` brief + `partners/06` letter → documentation → mapped plan → sandbox → certification → commercial terms. **Owner:** founder (BD). **Gate:** unblocks D-50.10 / epic E17; the distribution thesis rests on it. **Status:** NOT STARTED — *artifacts ready to send today.*

**B-4 · Agreements.** Tenant MSA (attach `tenant/16` SLA schedule once values sign; resolve loss-ownership D-50.1.1/D-50.1.2 as contract terms; data terms per B-1/B-2) and Agent Agreement (float prepayment, false-confirmation liability, payout conduct mirroring the handbook's §6, collection rights on RISK_FROZEN debt, full debt write-off loss/authority policy and separately approved later external recovery policy under `domains/30`; partial collection remains disabled). **Owner:** counsel, briefed by founder. **Gate:** blocks Stage 1 of every tenant onboarding. **Status:** NOT STARTED. *(Term-sheet skeletons deliberately deferred per decision — brief counsel directly from this row + the two ODR items.)*


---

<a id="src142-s005"></a>

## SRC142-S005 — Tier 2 — Commercial model (block selling)

Original source lines 28–41. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Tier 2 — Commercial model (block selling)

**B-5 · Pricing model.** Per-transaction bps vs platform fee vs hybrid; setup/certification fees; pilot terms. Unblocks: one-pager, deck slide 13, website For-Operators, MSA schedule, and the unit-economics test in B-8. **Owner:** founder. **Status:** NOT STARTED.

**B-6 · Agent economics & recruitment ownership.** Commission scheme guidance (what makes carrying float worthwhile) and the structural decision: who recruits/vets agents — tenant, Lala Pay, or hybrid. Changes cost structure, KYC obligations (B-2), and the website's For-Agents CTA. **Owner:** founder + first tenant input. **Status:** NOT STARTED.

**B-7 · Rail-level account risk.** Investigate merchant/agent account tiers on Telebirr, CBE, M-Pesa: terms-of-service exposure for high-velocity gambling-adjacent P2P volume, freeze/recovery procedures, and whether upgraded account classes exist for agents. Output: guidance in the agent onboarding stage + a risk note for tenants. **Owner:** founder (rail conversations). **Gate:** soft — but an unexamined rail freeze mid-withdrawal is a FROZEN_FOR_REVIEW generator at scale. **Status:** NOT STARTED.

**B-8 · Financial model.** Costs (Laravel Cloud, staffing, fraud-loss reserve, counsel) vs B-5 revenue; break-even at N tenants × M volume; runway math. **Owner:** founder. **Status:** NOT STARTED.

**B-9 · Design-partner tenant.** One friendly operator for pilot — the single highest-leverage item on this page: answers B-5/B-6 with real preferences, several ODRs, and produces the first evidence for slides 2/11. **Owner:** founder. **Status:** NOT STARTED.

**B-10 · Competitive & market landscape.** Document how Ethiopian operators handle agent deposits today (direct rail integrations, vouchers, informal networks) and who else sells into this; produces deck-slide-2 figures and positioning. **Owner:** founder (Claude research pass available on request). **Status:** NOT STARTED.


---

<a id="src142-s006"></a>

## SRC142-S006 — Tier 3 — Operational & company readiness (block scaling, not building)

Original source lines 42–61. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Tier 3 — Operational & company readiness (block scaling, not building)

**B-11 · Staffing & coverage plan.** The roles the docs assume: dual approvers, frozen-review operators, fraud analyst, Telegram support with nights/weekends coverage (betting peaks off-hours). Training = `tenant/08` per role + the runbooks. **Status:** NOT STARTED.

**B-12 · Treasury & FX.** Paying foreign vendors (Laravel Cloud etc.) from Ethiopia under FX controls — mechanism decided before invoices bounce. **Status:** NOT STARTED.

**B-13 · Insurance.** Crime/fidelity cover quote given insider-fraud exposure; cyber cover consideration. **Status:** NOT STARTED.

**B-14 · SLA values & incident-comms adoption.** Sign the bracketed numbers in `tenant/16`; one-time counsel pass on the C-templates; status page stood up. **Gate:** blocks MSA completion (B-4). **Status:** NOT STARTED.

**B-15 · Brand & entity.** Name **DONE (Lala Pay)**; remaining: domain acquisition, trademark search/filing, entity details for the website imprint, replace `.example` placeholders globally. **Status:** IN PROGRESS.

**B-16 · Demo environment.** Seeded fake tenant for sales demos; also unblocks real screenshots for deck slides 5/8. Dependent on the build (post-documentation). **Status:** BLOCKED(build).

**B-17 · Operator-side metrics.** Extension of the existing Lala Pay SaaS dashboard, distinct from tenant reporting. **Specification complete in release 2.0.0:** `domains/20 §8`, `frontend/04 §2A`, `api/03`, `operations/02`. Operational views use tenant status/activity, requested vs finalized volume, last activity and health. Commercial views distinguish billed fees, cash collected, outstanding/overdue invoices and recurring contract revenue. Transaction volume and agent float are never Lala Pay revenue; a one-time setup fee is not MRR. Every value names its source, currency, reporting basis and freshness. Missing billing/pricing setup is NOT_CONFIGURED/null; never zero.

**Owner:** founder/business owner for definitions and commercial source approval; engineering/reporting owner for implementation; ops for source health. **Status:** IN PROGRESS — specification completed; implementation/validation not established by this documentation package. **Gates:** operational dashboard can be implemented independently from revenue; commercial activation blocked on B-5 approved pricing and trusted invoice/contract/payment source. This request does not commission a full billing system. Example: 100,000 birr processed with no billing setup ⇒ volume 100,000, revenue “Not configured”; 3,000 billed and unpaid ⇒ billed and outstanding 3,000, collected zero only when receipt records are complete. No SaaS tenant-operation permissions are implied by dashboard access.

**B-18 · Resolved-decision log.** Standing habit: every resolved D-item and B-item gets a dated entry with reasoning, here or in the repo. Starts with the first resolution. **Status:** NOT STARTED.


---

<a id="src142-s007"></a>

## SRC142-S007 — Sequencing view

Original source lines 62–72. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Sequencing view

```text
This week:      B-3 (send the letter) · B-15 (domain) · B-9 (start the hunt)
Parallel track: B-1 → B-2 → B-4  (counsel chain; longest lead time — start now)
Before selling: B-5 · B-10  (pricing + landscape feed every sales artifact gate)
Before go-live: B-1 · B-2 · B-4 · B-7 · B-11 · B-14   (map to implementation/06–07 gates)
Build dependent: B-16 (demo) · B-17 operational dashboard implementation
Policy dependent: B-17 commercial metrics (B-5 + trusted billing/receipt source)
```


---

<a id="src142-s008"></a>

## SRC142-S008 — Linkage rules

Original source lines 73–76. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Linkage rules

A B-item resolving a `98` ODR updates both registers in one pass (B-2→D-50.8, B-3→D-50.10, B-4→D-50.1.1/1.2, B-14→SLA row). Public-claim gates in `web/11` and deck gates in `tenant/15` cite B-1/B-5 — nothing publishes past a gate whose B-item isn't DONE.


---

<a id="src142-s009"></a>

## SRC142-S009 — Release-2.0 policy boundaries (CHG-0007)

Original source lines 77–81. Mapping: document-level fallback. Review queue: E18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Release-2.0 policy boundaries (CHG-0007)

The new debt-resolution mechanism does not decide loss allocation or waive a contract. Keep write-off/later-recovery execution disabled until their respective policies are approved and recorded through the governed process; B-4 and the engineering decision register must agree. A write-off records a full obligation resolution without touching the original ledger or granting float, and does not automatically restore agent access. Parent-to-child transfers deliberately extend scope but remain OFF until the transfer policy, limits, permissions and technical evidence are ready; they move existing float and are not a new revenue stream.

Specification completion is recorded separately from business approval, implementation, tests and deployment. Do not mark B-17 DONE, promise a billing feature, or carry forward a software PASS on the strength of documentation checks alone.
