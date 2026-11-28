# Source guide — frontend/09

Baseline version: **1.0.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/09-FRONTEND-SECURITY.md](../baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md). SHA-256: `75f4abbcb115671d28ec82a451b674419dd82a8987d3555857c08b0991450414`.

Primary planning allocation: [U16](../../ui/U16/README.md). Consuming work packages: [E1.04](../../engineering/E01/E1.04/README.md), [E2.01](../../engineering/E02/E2.01/README.md), [E2.06](../../engineering/E02/E2.06/README.md), [E9.02](../../engineering/E09/E9.02/README.md), [E16.06](../../engineering/E16/E16.06/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U0.02](../../ui/U00/U0.02/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U0.04](../../ui/U00/U0.04/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U2.01](../../ui/U02/U2.01/README.md), [U2.02](../../ui/U02/U2.02/README.md), [U2.04](../../ui/U02/U2.04/README.md), [U5.02](../../ui/U05/U5.02/README.md), [U9.01](../../ui/U09/U9.01/README.md), [U9.02](../../ui/U09/U9.02/README.md), [U9.03](../../ui/U09/U9.03/README.md), [U9.04](../../ui/U09/U9.04/README.md), [U9.05](../../ui/U09/U9.05/README.md), [U9.06](../../ui/U09/U9.06/README.md), [U9.07](../../ui/U09/U9.07/README.md), [U16.01](../../ui/U16/U16.01/README.md), [U16.02](../../ui/U16/U16.02/README.md), [U16.03](../../ui/U16/U16.03/README.md), [U16.04](../../ui/U16/U16.04/README.md), [U16.05](../../ui/U16/U16.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC078-S001: Document preamble and metadata](#src078-s001)
- [SRC078-S002: FRONTEND 09 — FRONTEND SECURITY](#src078-s002)
- [SRC078-S003: Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain](#src078-s003)
- [SRC078-S004: 1. Purpose](#src078-s004)
- [SRC078-S005: 2. XSS & output handling (normative)](#src078-s005)
- [SRC078-S006: 3. CSP per app (normative split)](#src078-s006)
- [SRC078-S007: 4. Tokens, sessions, CSRF](#src078-s007)
- [SRC078-S008: 5. Clickjacking & UI redressing](#src078-s008)
- [SRC078-S009: 6. Dangerous-action confirmation pattern (normative)](#src078-s009)
- [SRC078-S010: 7. Data-at-rest & leakage hygiene](#src078-s010)
- [SRC078-S011: 8. Supply chain (frontend-specific)](#src078-s011)
- [SRC078-S012: 9. Tests / acceptance criteria](#src078-s012)
- [SRC078-S013: 10. Dependencies](#src078-s013)

<a id="src078-s001"></a>

## SRC078-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/09
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---


---

<a id="src078-s002"></a>

## SRC078-S002 — FRONTEND 09 — FRONTEND SECURITY

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 09 — FRONTEND SECURITY

---

<a id="src078-s003"></a>

## SRC078-S003 — Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain

**Classification:** NORMATIVE for all four apps. Server-side counterparts: `security/06` (API), `security/07` (iframe/browser deep-dive), `backend/08` (auth mechanics). Iframe embedding specifics: `domains/18`.
**Source requirements:** Spec §37A.6–37A.9, §29.4, §37.1; master prompt §7.14.

---


---

<a id="src078-s004"></a>

## SRC078-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Close the client-side attack classes: script injection, credential theft, forged requests, UI redressing, and data-at-rest leakage — with rules that are lintable/auditable, not aspirational.


---

<a id="src078-s005"></a>

## SRC078-S005 — 2. XSS & output handling (normative)

Original source lines 22–25. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. XSS & output handling (normative)

React's default escaping is the baseline; **`dangerouslySetInnerHTML` is banned repo-wide** (lint error; the sole exception path — sanitized rich text — does not exist in V1 because no feature renders user HTML: tenant branding is structured fields + assets, never raw HTML, Spec §37A.6). All user/tenant-originated strings render as text nodes; URLs from data validated against safe-scheme allowlist (`https:`, `tel:`, `mailto:`) before use in href/src; file/proof previews render via sandboxed viewers (images re-encoded server-side by the Files pipeline; PDFs in sandboxed context per `security/07`); no string-built HTML anywhere (lint).


---

<a id="src078-s006"></a>

## SRC078-S006 — 3. CSP per app (normative split)

Original source lines 26–38. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. CSP per app (normative split)

```text
agent/backoffice/saas:  default-src 'self'; frame-ancestors 'none';
                        script-src 'self' (hash/nonce for the boot inline if any);
                        connect-src 'self' + realtime host; object-src 'none';
                        base-uri 'none'; form-action 'self'
iframe-checkout:        same hardening EXCEPT frame-ancestors <tenant list>
                        (session/tenant-derived, domains/18 §4)
```

No third-party scripts/analytics on any surface handling money (V1 posture: none anywhere); report-uri wired to security telemetry; CSP changes are security-reviewed config (`infrastructure/03` edge ownership).


---

<a id="src078-s007"></a>

## SRC078-S007 — 4. Tokens, sessions, CSRF

Original source lines 39–42. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Tokens, sessions, CSRF

Session cookies HttpOnly+Secure+SameSite=Lax (staff/agent apps) — JS never reads credentials; **nothing secret in localStorage/sessionStorage ever** (list of banned keys patterns + the automated storage scan, `frontend/08 §8`); CSRF via framework XSRF-cookie pairing on all state-changing calls (api-client attaches automatically); iframe surface authenticates by session token in the Authorization header (not cookies — third-party-cookie independence, `domains/18 §2`) making CSRF structurally inapplicable there; session-expiry UX: proactive warning before idle timeout on staff apps, silent-to-login on expiry with draft-hygiene purge (`frontend/08 §7`), never a token-refresh loop that masks revocation (`backend/08 §2` revocability rationale).


---

<a id="src078-s008"></a>

## SRC078-S008 — 5. Clickjacking & UI redressing

Original source lines 43–46. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Clickjacking & UI redressing

Deny-framing on the three non-iframe apps (CSP + XFO fallback); iframe-checkout accepts framing only per tenant list; inside-iframe redressing (hostile parent overlaying our iframe) is mitigated by: confirmation steps carrying amount/destination visibly adjacent to the action (context re-statement pattern — an overlaid button still commits only what the session allows, `domains/18 §3` recomputation being the real guard).


---

<a id="src078-s009"></a>

## SRC078-S009 — 6. Dangerous-action confirmation pattern (normative)

Original source lines 47–50. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dangerous-action confirmation pattern (normative)

Design-system `<DangerousDialog>`: consequence-first copy (what will happen, sourced from domain-doc semantics), context re-statement (amount/target inline), explicit affirmation (checkbox or type-to-confirm on the severe tier — block, reversal, emergency, frozen exits), audit notice line, no default-focused confirm button (focus lands on cancel), no Enter-key submit on severe tier. Which actions take which tier: severe = the `security/03` dual/MFA classes; standard = other mutations with irreversible effect.


---

<a id="src078-s010"></a>

## SRC078-S010 — 7. Data-at-rest & leakage hygiene

Original source lines 51–54. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Data-at-rest & leakage hygiene

No PII/financial values in: URLs (route params are public refs only), document titles, browser history state, console logs (prod log-stripping), error reports (client telemetry redacts payloads — correlation_id only), clipboard beyond the sanctioned copy affordances (`frontend/02 §9`), or any persistent storage (§4 + `frontend/07 §9` scan). Print styles mask by default.


---

<a id="src078-s011"></a>

## SRC078-S011 — 8. Supply chain (frontend-specific)

Original source lines 55–58. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Supply chain (frontend-specific)

Lockfile-pinned deps; automated advisory scanning gating CI (`security/12` pipeline); no runtime CDN dependencies (all bundled — CSP enforces); bundle-diff review on dependency bumps for the checkout app (size + content); Subresource integrity irrelevant by construction (self-hosted only); postinstall scripts disabled in CI installs.


---

<a id="src078-s012"></a>

## SRC078-S012 — 9. Tests / acceptance criteria

Original source lines 59–62. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Tests / acceptance criteria

Lint gates: dangerous-HTML ban, string-built HTML ban, storage-key patterns, raw-fetch ban (`frontend/01 §8`). Automated: CSP presence/shape per app (response-header tests), storage scans post-journey, URL/title leakage scans in E2E, session-expiry UX matrix, XSRF attachment on every mutation (api-client contract test), DangerousDialog tier coverage (generated from the `security/03` dangerous list — every dangerous action renders the pattern). Pen-test scope hooks: `security/10` includes DOM-XSS hunting, redressing attempts on checkout, and token-exfiltration attempts.


---

<a id="src078-s013"></a>

## SRC078-S013 — 10. Dependencies

Original source lines 63–65. Mapping: document-level fallback. Review queue: E1.04, E2.01, E2.06, E9.02, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U2.01, U2.02, U2.04, U5.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Dependencies

`security/03/06/07/10/12`, `backend/08`, `domains/18`, `frontend/01/02/07/08`, `infrastructure/03`.
