---
doc_id: security/08
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# SECURITY 08 — FILE AND PII SECURITY
## Data classification, the PII vault, crypto-erasure, and file-handling security

**Classification:** NORMATIVE. Owns: the data classification scheme and PII-handling rules. Vault schema: `database/02 §3.10/§6` (owner); storage pipeline: `infrastructure/07` (owner); this document binds them into the protection story.
**Source requirements:** Spec §38.6, §48.2, §37.6; `security/04 §3.9/§3.16`.

---

## 1. Classification scheme (normative)

```text
C1 PUBLIC-SAFE      public refs, statuses, masked forms, tenant branding
C2 OPERATIONAL      amounts, timelines, agent identity, config — tenant-scoped,
                    permission-gated, no special crypto
C3 SENSITIVE-PII    full account identifiers, payout destinations, holder names,
                    player identifiers beyond provider-id, proof/evidence files
C4 SECRETS          credentials, tokens, keys → security/09 exclusively
```

Every field in `database/02` carries a class in the schema annotations; C3 handling rules below are binding wherever C3 lives.

## 2. C3 handling rules (normative)

1. **Vault-only storage**: encrypted value + keyed-HMAC search token + masked display column (`database/02 §3.10`); main rows hold vault refs + masks — immutable financial rows never contain removable PII (the retention/immutability reconciliation, Spec §38.6).
2. **Masked-by-default rendering** everywhere; unmask only via reveal components with need-based permissions, each access audited (`domains/21 §3`).
3. **Search by token equality only** — no LIKE over plaintext, no decrypt-and-scan (the `domains/04 §5` pattern platform-wide).
4. **Never in**: logs (redaction at logger, `infrastructure/08 §1`), URLs/titles/history (`frontend/09 §7`), exports (`domains/20 §2.6`), realtime payloads beyond entitled masked forms (`domains/17 §3`), Telegram (`domains/16 §5`), error bodies, client storage.
5. **Crypto-erasure**: per-tenant/per-class key refs (`key_ref`) allow destruction of decryption capability without touching immutable rows — the erasure mechanism for retention-expiry and legal requests; masks and tokens survive (non-reversible), history stays coherent. Erasure executions are SaaS-governed, audited, checklist-driven (`operations/01` procedure hook).
6. **Files**: proofs/evidence are C3 → the full `infrastructure/07` pipeline (private, signed-URL re-auth, scanned, re-encoded, retention-classed).

## 3. Retention interplay

Classes map to retention durations (ODR §50.8 values pending; classes fixed): C3 vault keys are the retention enforcement point (erase capability, keep structure); C2 follows financial/audit classes; backups age per `infrastructure/09 §5` with the documented interplay. Offboarding/TERMINATED: `domains/01 §6` freeze + eventual class-driven erasure.

## 4. Exposure-minimization review (standing rule)

Any new field, payload, template, or export proposing C3 content requires: class annotation, mask definition, vault decision, and this document's checklist in the PR (the `security/04 §4` in-PR pattern applied to data). Payload-parity (`domains/17 §3`) and template audits (`domains/16 §8`) are the standing automated arms.

## 5. Tests / acceptance criteria

Classification-annotation completeness check (schema fields without class fail CI); vault round-trip + token-search suites; mask-render audits per surface; the never-in list as automated scans (logs/exports/URLs/storage — reusing `frontend/09 §9`, `infrastructure/08 §6` suites); crypto-erasure drill (erase a fixture tenant-class → decrypts fail, masks/history intact, financial invariants still verify); reveal-audit emission matrix. Acceptance: zero unclassified fields; erasure drill green; no C3 finding in the leakage scans across a full staging soak.

## 6. Dependencies

`database/02`, `infrastructure/07/08/09`, `domains/04/16/17/20/21`, `frontend/09`, `security/04/09`, `operations/01`.
