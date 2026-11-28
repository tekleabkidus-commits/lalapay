# Source guide — security/10

Baseline version: **1.0.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/10-SECURITY-TESTING-PENTEST.md](../baseline-2.1.0/docs-engineering/security/10-SECURITY-TESTING-PENTEST.md). SHA-256: `842f4fd4cc85b15d969a9c510b5c3dd1a8f49cdc47307e91c9ea9a1a64e3c844`.

Primary planning allocation: [E16](../../engineering/E16/README.md). Consuming work packages: [E16.02](../../engineering/E16/E16.02/README.md), [E18.02](../../engineering/E18/E18.02/README.md), [U16.01](../../ui/U16/U16.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC132-S001: Document preamble and metadata](#src132-s001)
- [SRC132-S002: SECURITY 10 — SECURITY TESTING & PENTEST](#src132-s002)
- [SRC132-S003: The testing program: tool mapping, business-logic focus, and custom financial-race harnesses](#src132-s003)
- [SRC132-S004: 1. Philosophy](#src132-s004)
- [SRC132-S005: 2. Tool → authorized test-case mapping](#src132-s005)
- [SRC132-S006: 3. Custom race/business-logic harness suite (normative — the differentiator)](#src132-s006)
- [SRC132-S007: 4. Program cadence](#src132-s007)
- [SRC132-S008: 5. Finding management](#src132-s008)
- [SRC132-S009: 6. Acceptance criteria](#src132-s009)
- [SRC132-S010: 7. Dependencies](#src132-s010)

<a id="src132-s001"></a>

## SRC132-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/10
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---


---

<a id="src132-s002"></a>

## SRC132-S002 — SECURITY 10 — SECURITY TESTING & PENTEST

Original source lines 10–10. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 10 — SECURITY TESTING & PENTEST

---

<a id="src132-s003"></a>

## SRC132-S003 — The testing program: tool mapping, business-logic focus, and custom financial-race harnesses

Original source lines 11–17. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The testing program: tool mapping, business-logic focus, and custom financial-race harnesses

**Classification:** NORMATIVE for the program structure and scope obligations. Automated security tests live in `qa/09`; this document owns the pentest program and the manual/business-logic scope that scanners miss (master prompt §37 emphasis).
**Source requirements:** master prompt §37; `security/05` (attacks), `security/06` (classes), `security/04` (isolation).

---


---

<a id="src132-s004"></a>

## SRC132-S004 — 1. Philosophy

Original source lines 18–21. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Philosophy

Automated scanners find known-shape vulnerabilities; **this platform's real risk is business-logic and financial-race attacks scanners cannot express** (double-payout via redirect timing, freeze-vs-claim races, dual-verdict collusion, PendingReversal ordering games). The program therefore weights manual/harness testing heavily and treats scanner coverage as table stakes.


---

<a id="src132-s005"></a>

## SRC132-S005 — 2. Tool → authorized test-case mapping

Original source lines 22–35. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Tool → authorized test-case mapping

| Tool | Applied to | Notes |
|---|---|---|
| Burp Suite / OWASP ZAP | all authenticated surfaces | auth-aware crawls; the `security/06` class matrix; DAST in staging pipeline |
| Nmap | infra exposure | internal-fence verification (`infrastructure/03 §5`) |
| sqlmap | every parameterized endpoint | injection confirmation (expect clean — parameterized-only) |
| ffuf / content discovery | all surfaces | enumeration/oracle probing (expect uniform 404) |
| Nuclei | known-CVE/template scan | dependency+config CVEs |
| Metasploit | infra/known-vuln validation | scoped, staging |
| **Custom financial-race harnesses** | the flows | §3 — the core of the program |
| WebAuthn/MFA testers | auth realms | step-up bypass attempts |
| Hostile-parent harness | iframe | `security/07 §4` redressing |


---

<a id="src132-s006"></a>

## SRC132-S006 — 3. Custom race/business-logic harness suite (normative — the differentiator)

Original source lines 36–39. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Custom race/business-logic harness suite (normative — the differentiator)

Concurrent-actor harnesses driving the named races as *attacks* (not just correctness tests): redirect-vs-claim timing to induce double-payout; freeze-vs-claim to strand or double; expiry-vs-submit; duplicate-callback floods vs recovery; PendingReversal ordering manipulation; 100-way float contention for over-reservation; dual-approval replay/self-approval/hash-drift; on-behalf + frozen-verdict collusion sequences; registry-supersede abuse; capability-downgrade timing. Each harness asserts the invariant it targets (exactly-one-effect / no-negative / no-release-after-payout) holds under adversarial interleaving — these are `security/05`'s attack rows executed as live exploits, sharing fixtures with `qa/06` but framed to *break* rather than verify.


---

<a id="src132-s007"></a>

## SRC132-S007 — 4. Program cadence

Original source lines 40–43. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Program cadence

Per-release: full DAST + `qa/09` automated suite (gating). Quarterly: focused manual pentest rotating through `security/02` actor scenarios + a harness deep-dive on one flow family. Annually: full-scope external engagement. Post-incident: targeted re-test of the incident's class. New provider adapter: `domains/19 §9` certification + callback/replay pentest before production.


---

<a id="src132-s008"></a>

## SRC132-S008 — 5. Finding management

Original source lines 44–47. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Finding management

Severity per impact-to-assets (`security/02 §1`); **high/critical block production** (`security/12` gate); financial-integrity findings are critical by default; every finding → remediation + a regression test added to the permanent suite (findings become tests — the suite only grows); uncatalogued classes add rows to `security/06 §2` (§2 completeness rule).


---

<a id="src132-s009"></a>

## SRC132-S009 — 6. Acceptance criteria

Original source lines 48–51. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Acceptance criteria

Tool mapping operational in staging; the §3 harness suite exists and runs (shared-fixture with `qa/06` verified); release gate wired (high/critical block); quarterly cadence scheduled with actor-scenario rotation; findings-to-tests conversion audited (no closed finding without a regression test).


---

<a id="src132-s010"></a>

## SRC132-S010 — 7. Dependencies

Original source lines 52–54. Mapping: document-level fallback. Review queue: E16.02, E18.02, U16.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`qa/06/09`, `security/02/04/05/06/07/12`, `domains/19`, `implementation/06`.
