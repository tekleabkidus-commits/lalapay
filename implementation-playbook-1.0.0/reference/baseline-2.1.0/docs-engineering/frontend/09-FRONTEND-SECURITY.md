---
doc_id: frontend/09
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---

# FRONTEND 09 — FRONTEND SECURITY
## Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain

**Classification:** NORMATIVE for all four apps. Server-side counterparts: `security/06` (API), `security/07` (iframe/browser deep-dive), `backend/08` (auth mechanics). Iframe embedding specifics: `domains/18`.
**Source requirements:** Spec §37A.6–37A.9, §29.4, §37.1; master prompt §7.14.

---

## 1. Purpose

Close the client-side attack classes: script injection, credential theft, forged requests, UI redressing, and data-at-rest leakage — with rules that are lintable/auditable, not aspirational.

## 2. XSS & output handling (normative)

React's default escaping is the baseline; **`dangerouslySetInnerHTML` is banned repo-wide** (lint error; the sole exception path — sanitized rich text — does not exist in V1 because no feature renders user HTML: tenant branding is structured fields + assets, never raw HTML, Spec §37A.6). All user/tenant-originated strings render as text nodes; URLs from data validated against safe-scheme allowlist (`https:`, `tel:`, `mailto:`) before use in href/src; file/proof previews render via sandboxed viewers (images re-encoded server-side by the Files pipeline; PDFs in sandboxed context per `security/07`); no string-built HTML anywhere (lint).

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

## 4. Tokens, sessions, CSRF

Session cookies HttpOnly+Secure+SameSite=Lax (staff/agent apps) — JS never reads credentials; **nothing secret in localStorage/sessionStorage ever** (list of banned keys patterns + the automated storage scan, `frontend/08 §8`); CSRF via framework XSRF-cookie pairing on all state-changing calls (api-client attaches automatically); iframe surface authenticates by session token in the Authorization header (not cookies — third-party-cookie independence, `domains/18 §2`) making CSRF structurally inapplicable there; session-expiry UX: proactive warning before idle timeout on staff apps, silent-to-login on expiry with draft-hygiene purge (`frontend/08 §7`), never a token-refresh loop that masks revocation (`backend/08 §2` revocability rationale).

## 5. Clickjacking & UI redressing

Deny-framing on the three non-iframe apps (CSP + XFO fallback); iframe-checkout accepts framing only per tenant list; inside-iframe redressing (hostile parent overlaying our iframe) is mitigated by: confirmation steps carrying amount/destination visibly adjacent to the action (context re-statement pattern — an overlaid button still commits only what the session allows, `domains/18 §3` recomputation being the real guard).

## 6. Dangerous-action confirmation pattern (normative)

Design-system `<DangerousDialog>`: consequence-first copy (what will happen, sourced from domain-doc semantics), context re-statement (amount/target inline), explicit affirmation (checkbox or type-to-confirm on the severe tier — block, reversal, emergency, frozen exits), audit notice line, no default-focused confirm button (focus lands on cancel), no Enter-key submit on severe tier. Which actions take which tier: severe = the `security/03` dual/MFA classes; standard = other mutations with irreversible effect.

## 7. Data-at-rest & leakage hygiene

No PII/financial values in: URLs (route params are public refs only), document titles, browser history state, console logs (prod log-stripping), error reports (client telemetry redacts payloads — correlation_id only), clipboard beyond the sanctioned copy affordances (`frontend/02 §9`), or any persistent storage (§4 + `frontend/07 §9` scan). Print styles mask by default.

## 8. Supply chain (frontend-specific)

Lockfile-pinned deps; automated advisory scanning gating CI (`security/12` pipeline); no runtime CDN dependencies (all bundled — CSP enforces); bundle-diff review on dependency bumps for the checkout app (size + content); Subresource integrity irrelevant by construction (self-hosted only); postinstall scripts disabled in CI installs.

## 9. Tests / acceptance criteria

Lint gates: dangerous-HTML ban, string-built HTML ban, storage-key patterns, raw-fetch ban (`frontend/01 §8`). Automated: CSP presence/shape per app (response-header tests), storage scans post-journey, URL/title leakage scans in E2E, session-expiry UX matrix, XSRF attachment on every mutation (api-client contract test), DangerousDialog tier coverage (generated from the `security/03` dangerous list — every dangerous action renders the pattern). Pen-test scope hooks: `security/10` includes DOM-XSS hunting, redressing attempts on checkout, and token-exfiltration attempts.

## 10. Dependencies

`security/03/06/07/10/12`, `backend/08`, `domains/18`, `frontend/01/02/07/08`, `infrastructure/03`.
