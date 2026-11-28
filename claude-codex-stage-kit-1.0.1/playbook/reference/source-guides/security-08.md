# Source guide — security/08

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/08-FILE-AND-PII-SECURITY.md](../baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md). SHA-256: `f6f00eba9cbf94c610049763b2bba95bd9905268bc9bc63667fefd22e9a11f95`.

Primary planning allocation: [E2](../../engineering/E02/README.md). Consuming work packages: [E1.04](../../engineering/E01/E1.04/README.md), [E2.06](../../engineering/E02/E2.06/README.md), [E2.07](../../engineering/E02/E2.07/README.md), [E4.04](../../engineering/E04/E4.04/README.md), [E11.06](../../engineering/E11/E11.06/README.md), [E14.07](../../engineering/E14/E14.07/README.md), [E16.02](../../engineering/E16/E16.02/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U7.01](../../ui/U07/U7.01/README.md), [U11.02](../../ui/U11/U11.02/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U16.03](../../ui/U16/U16.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC130-S001: Document preamble and metadata](#src130-s001)
- [SRC130-S002: SECURITY 08 — FILE AND PII SECURITY](#src130-s002)
- [SRC130-S003: Data classification, the PII vault, crypto-erasure, and file-handling security](#src130-s003)
- [SRC130-S004: 1. Classification scheme (normative)](#src130-s004)
- [SRC130-S005: 2. C3 handling rules (normative)](#src130-s005)
- [SRC130-S006: 3. Retention interplay](#src130-s006)
- [SRC130-S007: 4. Exposure-minimization review (standing rule)](#src130-s007)
- [SRC130-S008: 5. Tests / acceptance criteria](#src130-s008)
- [SRC130-S009: 6. Dependencies](#src130-s009)

<a id="src130-s001"></a>

## SRC130-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/08
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src130-s002"></a>

## SRC130-S002 — SECURITY 08 — FILE AND PII SECURITY

Original source lines 9–9. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 08 — FILE AND PII SECURITY

---

<a id="src130-s003"></a>

## SRC130-S003 — Data classification, the PII vault, crypto-erasure, and file-handling security

Original source lines 10–16. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Data classification, the PII vault, crypto-erasure, and file-handling security

**Classification:** NORMATIVE. Owns: the data classification scheme and PII-handling rules. Vault schema: `database/02 §3.10/§6` (owner); storage pipeline: `infrastructure/07` (owner); this document binds them into the protection story.
**Source requirements:** Spec §38.6, §48.2, §37.6; `security/04 §3.9/§3.16`.

---


---

<a id="src130-s004"></a>

## SRC130-S004 — 1. Classification scheme (normative)

Original source lines 17–29. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src130-s005"></a>

## SRC130-S005 — 2. C3 handling rules (normative)

Original source lines 30–38. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. C3 handling rules (normative)

1. **Vault-only storage**: encrypted value + keyed-HMAC search token + masked display column (`database/02 §3.10`); main rows hold vault refs + masks — immutable financial rows never contain removable PII (the retention/immutability reconciliation, Spec §38.6).
2. **Masked-by-default rendering** everywhere; unmask only via reveal components with need-based permissions, each access audited (`domains/21 §3`).
3. **Search by token equality only** — no LIKE over plaintext, no decrypt-and-scan (the `domains/04 §5` pattern platform-wide).
4. **Never in**: logs (redaction at logger, `infrastructure/08 §1`), URLs/titles/history (`frontend/09 §7`), exports (`domains/20 §2.6`), realtime payloads beyond entitled masked forms (`domains/17 §3`), Telegram (`domains/16 §5`), error bodies, client storage.
5. **Crypto-erasure**: per-tenant/per-class key refs (`key_ref`) allow destruction of decryption capability without touching immutable rows — the erasure mechanism for retention-expiry and legal requests; masks and tokens survive (non-reversible), history stays coherent. Erasure executions are SaaS-governed, audited, checklist-driven (`operations/01` procedure hook).
6. **Files**: proofs/evidence are C3 → the full `infrastructure/07` pipeline (private, signed-URL re-auth, scanned, re-encoded, retention-classed).


---

<a id="src130-s006"></a>

## SRC130-S006 — 3. Retention interplay

Original source lines 39–42. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Retention interplay

Classes map to retention durations (ODR §50.8 values pending; classes fixed): C3 vault keys are the retention enforcement point (erase capability, keep structure); C2 follows financial/audit classes; backups age per `infrastructure/09 §5` with the documented interplay. Offboarding/TERMINATED: `domains/01 §6` freeze + eventual class-driven erasure.


---

<a id="src130-s007"></a>

## SRC130-S007 — 4. Exposure-minimization review (standing rule)

Original source lines 43–46. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Exposure-minimization review (standing rule)

Any new field, payload, template, or export proposing C3 content requires: class annotation, mask definition, vault decision, and this document's checklist in the PR (the `security/04 §4` in-PR pattern applied to data). Payload-parity (`domains/17 §3`) and template audits (`domains/16 §8`) are the standing automated arms.


---

<a id="src130-s008"></a>

## SRC130-S008 — 5. Tests / acceptance criteria

Original source lines 47–50. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Tests / acceptance criteria

Classification-annotation completeness check (schema fields without class fail CI); vault round-trip + token-search suites; mask-render audits per surface; the never-in list as automated scans (logs/exports/URLs/storage — reusing `frontend/09 §9`, `infrastructure/08 §6` suites); crypto-erasure drill (erase a fixture tenant-class → decrypts fail, masks/history intact, financial invariants still verify); reveal-audit emission matrix. Acceptance: zero unclassified fields; erasure drill green; no C3 finding in the leakage scans across a full staging soak.


---

<a id="src130-s009"></a>

## SRC130-S009 — 6. Dependencies

Original source lines 51–53. Mapping: document-level fallback. Review queue: E1.04, E2.06, E2.07, E4.04, E11.06, E14.07, E16.02, U1.02, U7.01, U11.02, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dependencies

`database/02`, `infrastructure/07/08/09`, `domains/04/16/17/20/21`, `frontend/09`, `security/04/09`, `operations/01`.
