# SUP-010 — Encrypted fixture-store proposal and source interpretation

Recorded 2026-09-09 UTC. Dispositions S1B-SRC-011-Q01 and S1A's proposed repair. Authority: delegated technical preparation within the source change-control process. This decision authorizes drafting and independent review of an expanded candidate; it does not adopt source 3.0.0, approve cryptographic conformance or permit operational key/credential generation.

## Source interpretation

Frozen Spec §37.3 requires KMS/secret manager encryption. The reviewed REQ011 security/09 §9 instead defines a volatile broker store and postpones the encryption contract to a future persisted store. No explicit local/CI or volatile-store exemption has been supplied. Necessary transient plaintext at a consumer does not establish such an exemption for the store itself. Therefore the lead does not accept the unencrypted-store rationale as sufficient conformance evidence. Q01 is answered for authoring; its actual correction and qualified conformance remain review obligations.

Preserve REQ011, its package and the S1B report unchanged. Replace that rationale in a separately frozen candidate revision. The design-level sender identity finding S1B-SRC-011-F01 remains independently tracked and needs its own repaired mechanism and retest; this decision does not close it.

## Chosen preparation path

Prepare an encrypted, isolated, per-run local/CI fixture store. S1A's proposed AES-256-GCM object encryption is an acceptable direction for a complete candidate, subject to exact contract and independent review. Add an explicit narrowly scoped fixture-store root encryption-key class to security/09's proposed registry, with its actual broker-only consumer, namespace, internal generation/use operations, phases, lifetime, audit and destruction rules. This is additional proposed normative scope. Do not hide it under app keys, TLS keys or an existing catch-all class.

Use precise key terminology: a key directly encrypting objects is an encryption key; call it a wrapping key only if the candidate actually specifies a separate data-key wrapping hierarchy. Do not add unnecessary keys or an infinite root-wrapping chain to imply stronger protection. Specify the ultimate in-memory root's custody and trust boundary explicitly. It cannot be returned to clients, exported into a lease, injected through environment/configuration or preserved for another run. Its bootstrap authorization and audit must not depend on first decrypting the store or connecting to the database.

The complete proposal must define authenticated ciphertext framing, algorithm/key/tag/nonce parameters, unambiguous reference/run/class/version/expiry binding, enforceable nonce uniqueness and exhaustion handling, bounded object/message sizes, and refusal before release on malformed objects, authentication failure, wrong binding, missing key, stale run or denied phase. Specify atomicity and failure behavior for generation, encryption, audit, storage and release; retain no alternate plaintext store or fallback. Use the supported library implementation rather than new cryptographic primitives. Do not substitute a static test assertion for an implemented nonce/custody control.

Describe where plaintext necessarily exists during generation, decryption and authorized use; how its lifetime is bounded; and which encrypted objects, root access and consumer state are removed on teardown or interruption. Co-resident key/ciphertext do not establish protection against compromise of the trusted broker/host, hardware-backed KMS security, forensic RAM erasure or hosted-store equivalence. Existing OS isolation, no-swap/core/trace controls, consumer separation, audit, deadline and verified cleanup requirements remain applicable.

The algorithm reference is [NIST SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final), checked 2026-09-09: GCM defines authenticated encryption with associated data. The standard supports mechanism review; neither the reference nor this decision certifies this proposed store. S1A must pin and verify the actual library/runtime contract during implementation preparation.

## Delivery and review

Carry the new class and mechanism through the normative owner, fixture projection, exact binding table, change/version/history records, section mappings, candidate archive and static controls. Include negative cases for object/binding/nonce misuse, root access and audit/bootstrap failures, with implementation/runtime checks explicitly distinguished from documentary/model checks. All material-bearing runtime qualification remains BLOCKED / NOT_RUN. Preserve earlier failures, checks and reviewed identities.

Security/09 2.0.0 and library 3.0.0 remain the unadopted candidate version scope. Qualified architecture/security review by at least two distinct actual reviewers, affected database-owner involvement and exact artifact/run authority remain required under implementation/08 and SUP-G004-A. A finding that the final design deviates from the frozen spec requires the documented same-batch errata/change process; the lead does not declare a deviation resolved merely by labelling it spec-conformant.

SUP-G004-A/B/C remain OPEN. Source 2.1.0 and adopted Playbook/Kit 1.0.1 remain active. Complete candidate authoring, disabled implementation preparation and independent migration/UI work continue without operational issuance. S1A records this decision in affected E0/E0.03/E0.04 and dependency handoffs; S1B reviews the new immutable revision and qualified-gate wording independently.
