# SUP-009 — Include fixture TLS keys in the unadopted source candidate

Recorded 2026-09-09 UTC. Request: S1A's candidate implementation-scope escalation following SUP-008. Authority: delegated source-consistent technical preparation. Decision: **approve explicit proposal scope for local/CI PostgreSQL-fixture TLS private keys; do not issue keys, provision credentials or adopt a source change**.

## Reason and boundary

database/01 section 12 requires TLS-only authenticated connections; SUP-008 preserves that prerequisite. A self-contained certificate-based fixture needs its server private key and, if a separate per-run test issuer is used, that issuer's private key. security/09's eight-row registry has no explicit TLS-key class. The database credential proposal must not hide these keys under an unrelated class or pretend an external qualified TLS service has been supplied.

Include a separate, explicit local/CI fixture TLS-key class and its server/issuer subtypes in the same candidate library 3.0.0/security/09 2.0.0 owner amendment. A chooses and documents a concrete minimal fixture certificate architecture; register only the subtypes it actually uses. If it uses a separate issuer, that issuer is fixture-scoped, with no public trust, external certificate issuance, real endpoint identity or production authority. No staging/production/platform-wide TLS class is authorized by this proposal scope.

The chosen path is to finish a self-contained proposal. A prequalified external TLS fixture service is not the current plan because no such service or identity has been supplied. Revisit that alternative only with concrete evidence; do not invent it as a completed prerequisite. This choice is technical proposal preparation, not evidence of a working TLS implementation.

## Required candidate content

Add [the explicit TLS-key proposal](source-amendments/DB-FIXTURE-TLS-KEYS-PROPOSAL.md) to the owner diff, consistency/change-control records, fixture contract and review request. Specify every consumer, broker/resolver handoff, exact namespace, private-material transport and protection, certificate identity/trust boundaries, audit-before-release behavior, lifetime, interruption/revocation and cleanup. Account for both key files and credential material; source, application config/cache, command arguments, logs, client assets and immutable evidence must remain free of secret material.

A service's need to use a private key does not exempt its provisioning/broker path from the single audited resolver or namespace policy. If the server needs a private runtime file, the candidate must explicitly describe a protected per-run store/lease mechanism and its cleanup, rather than putting material in source or general configuration. Do not call a path or filesystem permission secure without implementation and evidence. Any unsupported broker, auditing or platform behavior remains a disabled contract gap.

Required eventual tests include valid TLS plus rejection of plaintext, untrusted/wrong-identity/expired certificate conditions applicable to the chosen fixture; wrong plane/consumer namespace; missing key and unavailable audit; lifecycle/interruption cleanup; and secret-free artifacts/logs. Exact cryptographic/runtime mechanisms and compatibility are specified and reviewed against actual supported tools before execution. A generated certificate or successful handshake alone is insufficient acceptance.

## Review and state

This expands the candidate's normative scope; it does not reopen or supersede the completed SUP-008 textual fixes. S1B independently reviews the new class, concrete fixture and full package. The declared MAJOR/security-normative quorum remains at least two distinct qualified reviewers collectively covering architecture owner and security engineer, with exact roles and artifact identities. Agent review remains labelled as such.

SUP-G004 remains OPEN and covers both database credentials and fixture TLS keys. Qualified review, source adoption and actual permitted runtime evidence remain outstanding. Source 2.1.0, adopted planning/Kit 1.0.1, historical snapshots and other SUP-G001–003 gates remain unchanged. S1A records impacts in E0/E0.03/E0.04 and the candidate change history; E0.05/06 and future consumers carry the unclosed dependency. Independent app-key, source, UI and non-provisioning work continues.

Use SUP-008's explicit gate phases: SUP-G004-A must authorize the exact qualification run before operational key/credential issuance; that run then collects SUP-G004-B runtime evidence. Verify TLS before credential-bearing client connections. SUP-G004-C retains hosted/operational gates. All three phases are presently OPEN; separating them grants no present permission and avoids requiring completed test evidence before the approved test can run.
