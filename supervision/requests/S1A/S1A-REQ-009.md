# S1A-REQ-009 — use-time framework encryption and exact variable inventory

REVIEW_READY / PARTIAL E0.03; 2026-09-09 UTC. Immutable877-member manifest S1A-REQ-009/files-manifest.json SHA256 d37b50773cfd5777e8947bcb558a7fe8e18fa01de53f21cc431f72d5d32f69e1. Main/unborn HEAD; source files/lock/config/tests, command evidence, all seven execution records and SUP-008/009 are bound. No vendor or secret material is included. Earlier requests are unchanged.

Please independently review the added ReferenceEncrypter, SecretsServiceProvider, default deny store/auditor, current/previous reference ingress, exact environment inventory and bounded direct-store access rule. Exercise positive lazy boot/encryption/decryption/rotation/cipher and cache controls, unavailable/malformed/mismatched/tampered inputs, audit-before-release and secret-free output. Confirm no persistent raw key is retained by the long-lived binding and no disabled consumer becomes an active service. The three-class AST read rule is explicitly bounded; future SDK/interprocedural proof is not claimed.

Evidence and exact limits are reconciled in included work/e003_runtime_checkpoint.md (E0-CHG-A07): full304/2733 before the final cipher option, final affected24/193 after it, final PHPStan8, earlier production scans. No claim of a final full305 run. The R8 five findings are independently closed; their records are retained rather than overwritten. Native PHP8.3.30 is not hosted/target PHP8.5 qualification.

SUP-G004-A/B/C remain OPEN. This request has no DB credentials/TLS keys/services or candidate source adoption. All existing source2.1.0 and adopted planning1.0.1 identities stay fixed. Real stores, durable audit, closure signing, database connector/reconnect, readiness, full surface guards and E0.04–06 integration remain incomplete. The separate source3.0.0 candidate will be submitted under a different immutable request; do not combine its authoring/agent review with qualified activation authority.

A owns live application/continuity; B reviews isolated copies and owns its review artifacts. A may continue outside the snapshot while these inputs stay immutable. No full E0 acceptance is requested.
