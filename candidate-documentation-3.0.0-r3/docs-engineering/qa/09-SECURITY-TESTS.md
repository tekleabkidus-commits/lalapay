---
doc_id: qa/09
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---

# QA 09 — SECURITY TESTS
## The automated security suite: authz matrices, injection/XSS/CSRF/replay, isolation, and leakage

**Classification:** NORMATIVE. Implements the `security/06 §2` hardening catalog + `security/03 §9` authz matrices as automated, gating tests. Manual/harness pentest: `security/10` (this is the automated half).
**Source requirements:** `security/06 §2/§4`, `security/03 §9`, `security/08/09` scans, `api/09 §2`, Spec §37A.

---

## 1. Scope

Automated, CI/staging security assertions: the classes a machine can check repeatably. Business-logic exploits and the financial-race harnesses live in `security/10 §3` / `qa/06` (framed as exploits).

## 2. Suite (by catalog class)

**Authz (`security/03 §9`, generated):** per endpoint — permission present⇒allow, absent⇒403; DENY-beats-grant; boundary-excision-beats-grant; dangerous⇒step-up demanded+expiry; dual⇒single/self/hash-drift/expired rejections; self-escalation attempts (`security/03 §4`). Generated from the permission catalog so new permissions ship tested.

**Injection:** sqlmap-class + static scan across every parameterized endpoint (expect clean). **XSS:** DOM-XSS hunt on all four apps; raw-HTML-ban lint; CSP-shape response tests. **CSRF:** mutation-without-XSRF-token matrix (cookie realms); iframe header-token independence. **SSRF:** webhook/callback target private-range denial at config *and* send (`security/06 §2`); pinned-DNS. **Replay:** callback in/out-of-window + duplicate event_ref; API same-key concurrent (claim-first). **Enumeration/oracles:** uniform-404 probes, uniform-auth-error probes, tamper-without-distinctive-response (iframe). **Mass assignment:** attribute-injection fuzz. **Object storage:** foreign-object signed-URL denial.

**Leakage scans:** the never-in-C3 list (`security/08 §2.4`) as automated scans — logs, exports, URLs/titles/history, client storage (post-journey storage scan, `frontend/09 §9`), realtime payload parity (`domains/17 §10`), Telegram template audit (`domains/16 §8`). **Secret scans:** repo/diff/artifact/DB-dump (`security/09 §5`) — zero-finding gate.

**Emission assertions:** every A/S-classed endpoint emits its audit/security event (`domains/21 §7`); S-class error codes emit their events.

## 3. Gating

PR: authz matrices, injection static, CSRF, mass-assignment, leakage/secret scans, emission assertions, isolation (delegated to `qa/07`). Staging: DAST full (`security/10 §2` scanner mapping), SSRF send-time, DOM-XSS. High/critical ⇒ block (`security/12 §3`); the four no-acceptable-risk classes never merge red.

## 4. Acceptance criteria

Catalog-row↔test parity (`security/06 §2` completeness — every class has a test; uncatalogued DAST findings add rows+tests in the remediation PR); authz matrix generation covers 100% of routes; leakage/secret scans zero-finding across a full staging soak; emission assertions cover every A/S endpoint.

## 5. Dependencies

`security/03/06/08/09/10/12`, `qa/06/07`, `api/09`, `domains/16/17/21`, `frontend/09`.


## Addendum (CHG-0005) — release 1.5.0 obligations

- **Template parity** (`security/13 §9`): generated fixtures assert seed ↔ §4 matrix per template (positive/negative); no string outside Spec §5.4 ∪ `security/13 §7` is seeded; shorthand-absence lint on the seed.
- **SoD detection** (`security/13 §5`): rules 1–3 and 7 produce `SOD_CONFLICT` security events at resolution; the events never block; owner exemption honored.
- **Activation gate** (`security/13 §6`): one holder ⇒ blocked, two ⇒ passes, MFA-unenrolled holder does not count.
- **`FEATURE_DISABLED` uniformity** (`domains/28 §5.3`): for every catalog key, OFF ⇒ identical body/status/latency class on every surface; player surfaces show no distinctive tamper response.
- **Funding requests authz** (`domains/29 §9`): agent without allowance ⇒ `FEATURE_DISABLED`/`FORBIDDEN` uniform; requester cannot review/approve (no staff identity); reviewer ≠ approver on cash-outs; `funding_requests.approve` requires MFA step-up; dual threshold enforced via `dual_approval_requests`.
- **Feed entitlement fuzz** (`api/02 §9`): random foreign `public_ref`s, cursor tampering, window abuse (> DEC-023 span ⇒ `VALIDATION_FAILED`), rate ceiling.
- **Player cancel** (`domains/27`): forged/expired session ⇒ `SESSION_INVALID`; cross-session cancel ⇒ uniform 404; replay ⇒ idempotent.

## Release 2.0 conformance obligations (CHG-0007)

Generate authz tests from security03 §14 and security13 §12, including statements.correct and conditional transfer-policy risk checker. Exercise absent/deny/boundary-excised permissions, feature OFF, expired MFA, self-approval, actor/tenant switching, stale approved policy, writeoff loss-bearer authority, receipt replay, altered transfer preview and privileged API misuse. Genuine dual coverage requires two distinct active humans; roles alone do not prove it. External evidence fraud remains a review/detection scenario, not assumed blocked by hashes.
