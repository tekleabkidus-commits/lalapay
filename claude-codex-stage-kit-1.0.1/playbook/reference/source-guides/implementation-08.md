# Source guide — implementation/08

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md](../baseline-2.1.0/docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md). SHA-256: `2a204c17a836ea056093616a59933e6b28f7c005f35df9af4c109529e5146608`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.01](../../engineering/E00/E0.01/README.md), [E18.05](../../engineering/E18/E18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC087-S001: Document preamble and metadata](#src087-s001)
- [SRC087-S002: IMPLEMENTATION 08 — DOCUMENT VERSIONING AND CHANGE CONTROL](#src087-s002)
- [SRC087-S003: Front-matter, bump rules, the docs manifest, review quorum, and the library changelog](#src087-s003)
- [SRC087-S004: 1. Purpose](#src087-s004)
- [SRC087-S005: 2. Scope / Non-goals](#src087-s005)
- [SRC087-S006: 3. Front-matter schema (normative — every document)](#src087-s006)
- [SRC087-S007: 4. Bump rules (normative)](#src087-s007)
- [SRC087-S008: 5. Library release and manifest](#src087-s008)
- [SRC087-S009: 6. Docs-lint obligations (CI, blocking)](#src087-s009)
- [SRC087-S010: 7. Review quorum (normative)](#src087-s010)
- [SRC087-S011: 8. Tests / acceptance criteria](#src087-s011)
- [SRC087-S012: 9. Open decisions](#src087-s012)
- [SRC087-S013: 10. Dependencies](#src087-s013)
- [SRC087-S014: 11. Review record versus activation evidence](#src087-s014)

<a id="src087-s001"></a>

## SRC087-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: implementation/08
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src087-s002"></a>

## SRC087-S002 — IMPLEMENTATION 08 — DOCUMENT VERSIONING AND CHANGE CONTROL

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# IMPLEMENTATION 08 — DOCUMENT VERSIONING AND CHANGE CONTROL

---

<a id="src087-s003"></a>

## SRC087-S003 — Front-matter, bump rules, the docs manifest, review quorum, and the library changelog

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Front-matter, bump rules, the docs manifest, review quorum, and the library changelog

**Classification:** NORMATIVE. Normative owner of: the front-matter schema (§3), version bump rules (§4), the library release and manifest (§5), docs-lint obligations (§6), and review quorum for normative changes (§7). `99 §4` (standing maintenance rules) and `implementation/03` (CI toolchain) consume this document.
**Source requirements:** master-prompt maintenance rules (`99 §4`); `database/11` (phase discipline — the analogous rule for schema); `backend/01 §2` (no versions hardcoded in code); audit finding A5 ("no document carries a version or date; after four correction batches nobody can say which revision E3 implemented").

---


---

<a id="src087-s004"></a>

## SRC087-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make "which text did we build against?" answerable for every module, and make every normative change visible, reviewed, and linked to its decision or errata.


---

<a id="src087-s005"></a>

## SRC087-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

All files under `docs-engineering/` and `docs-external/`, the errata, and `CHANGELOG.md`. Not in scope: code versioning (semver of the application — `infrastructure/11`), OpenAPI wire versioning (`api/10`), queue payload `schema_version` (`backend/05 §5`).


---

<a id="src087-s006"></a>

## SRC087-S006 — 3. Front-matter schema (normative — every document)

Original source lines 26–40. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Front-matter schema (normative — every document)

```yaml
---
doc_id: backend/04            # path stem without number-less prefix; unique
doc_version: 1.4.0            # semver, per §4
status: NORMATIVE             # NORMATIVE | EXPLANATORY | OPERATIONAL | EXTERNAL | AUDIT | SPEC | ERRATA
changed_on: 2026-08-26        # date of the last bump (UTC)
change_ref: CHG-0004          # CHANGELOG entry id; one per bump
supersedes: 1.3.0             # optional; previous version
---
```

Rules: the block is the first thing in Markdown files; OpenAPI carries the equivalent leading YAML comments. JSON contract fixtures remain valid wire payloads and carry their required doc_id/doc_version/status/changed_on/change_ref in the root manifest, never extra response properties. Each fixture has its own doc_id and hashes/version changes are checked like documents; `doc_id` matches the `00-README §2` tree; `status` matches `00-README §4` classification; the H1 title and `**Classification:**` line remain as today (the front-matter is machine metadata, the header is the human contract).


---

<a id="src087-s007"></a>

## SRC087-S007 — 4. Bump rules (normative)

Original source lines 41–52. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Bump rules (normative)

| Bump | When | Requires |
|---|---|---|
| **MAJOR** | a normative rule changes behavior (guard basis, state machine, constraint, permission semantics, capability gating, money arithmetic) | errata entry if it deviates from the spec; `98` row if a business decision moved; `97` row update; two reviewers incl. the architecture owner (§7) |
| **MINOR** | additive normative content (new flow, new state, new column, new endpoint, new invariant, new feature key) with no change to existing behavior | `97` row(s); `00-README §7` glossary where applicable |
| **PATCH** | wording, cross-references, typos, examples | one reviewer |

A document that is only *cited* by a changed owner does not bump. A document whose front-matter `doc_version` is unchanged while its content hash changed fails docs-lint (§6). Deleting or renaming a document is a MAJOR bump of `00-README` and a CONTRACT-class entry in the CHANGELOG (the file is retained under `docs-engineering/archive/` with a tombstone header — nothing normative is ever silently removed).

Version hygiene is checked against an explicitly identified prior package, separately from whole-file integrity. Compare the bodies after removing only the leading metadata block (including OpenAPI's equivalent commented block); record line-ending normalization if used. A version/date bump with an unchanged body requires a per-file CHANGELOG explanation identifying the prior/new versions and the metadata correction or release bookkeeping performed. For repeatable validation, the paragraph in the section matching that document's `change_ref` contains its exact `doc_id`, the literal `metadata-only`, and `rationale:` followed by a nonempty explanation. A library release alone does not require every document to bump. An unexplained metadata-only bump fails docs-lint. The four infrastructure/01, /02, /05 and /06 bumps in CHG-0007 are recorded as historical metadata-only changes in CHANGELOG, not recast as implementation or configuration changes; preserved prior-package bytes are not rewritten to hide them. An unrecorded historical rationale is labelled unknown rather than invented. Missing baseline means the comparative check is NOT_RUN, never PASS.


---

<a id="src087-s008"></a>

## SRC087-S008 — 5. Library release and manifest

Original source lines 53–61. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Library release and manifest

- The **library release** is a semver on the whole tree, recorded in `CHANGELOG.md` and `00-README` header (`Library release: <current semver>`). MAJOR/MINOR/PATCH follows the highest bump in the batch.
- The single authoritative live inventory is **`<documentation-package-root>/docs-manifest.json`**. CI generates it with the library release and each live file's package-relative path, metadata and SHA-256. It is committed at that root; application `schema.sql` snapshots (`database/11 §8`) retain their own repository location and do not relocate the documentation manifest. Consumers take an explicit package root, never recursively select the first file named `docs-manifest.json`.
- `docs-engineering/archive/docs-manifest.json` is the preserved **1.5.1 historical inventory**. Keep its path and bytes intact. All archive files are historical, excluded from the live count, live metadata lint and current-version/hash comparison; no archived manifest can supply the active library release or count. New historical copies are labelled by release and never replace the root manifest.
- Live inventory includes `CHANGELOG.md`, the live engineering/external documents and registered contract fixtures. The root manifest excludes itself, archive files, packaging companions, and `scripts/` verification tooling/dependency files. Those excluded files remain in `PACKAGE-CONTENTS-SHA256.csv`, which covers every package file except itself, including the root manifest and historical files. Exclusion from the live document count is not exclusion from package integrity checks.
- **Binding rule for implementation:** each epic's Definition-of-Done record (`implementation/05`) and each application release manifest (`infrastructure/11`) pins the library release and the `doc_version` of every normative document the epic implements. Code never carries document versions in comments or constants (`backend/01 §2`); traceability lives in the manifest and the DoD record.
- A normative MAJOR bump after an epic shipped opens a **conformance ticket**: the epic re-verifies against the new text or the document is corrected — never silently diverged (`implementation/01 §5` conformance track).


---

<a id="src087-s009"></a>

## SRC087-S009 — 6. Docs-lint obligations (CI, blocking)

Original source lines 62–72. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Docs-lint obligations (CI, blocking)

1. Front-matter (or the explicitly allowed machine-artifact manifest metadata) present and schema-valid on every live file; `doc_id` unique; `status` consistent with `00-README §4`.
2. Content hash changed ⇒ `doc_version` bumped and `change_ref` present in `CHANGELOG.md`.
3. MAJOR bump on a document that cites the spec ⇒ an errata entry exists whose text references the `doc_id` (or the change is annotated `spec-conformant`).
4. `97` rows reference the current owner `doc_id` for every moved rule.
5. `00-README` document count equals the root manifest count and actual live inventory; manifest paths are unique and package-relative, with no archive/tooling/packaging entries misclassified as live. `§9` tracker rows cover every new live file. The package hash inventory independently covers every packaged file except itself.
6. The `99 §2` mechanical checks (state strings, entry types, error codes, ODR labels, permission strings vs `security/13 §7`, feature keys vs `domains/28`) run on every batch; a failing check blocks the batch.
7. No `docs-external` file changes without a corresponding owner change in the same batch (external documents are regenerated projections — `00-README §9`).
8. The focused repeatable verifier is `scripts/verify_documentation.py`, with its scope and negative regressions in `implementation/03 §9.1`: canonical manifest selection, version/body hygiene, OpenAPI/fixture validation, independently derived row totals and RFC8785 digests, and context-aware dual-approval vocabulary. Approval-table states are checked against `database/02 §5.13`; legitimate withdrawal `CANCELLED`, payment-account `PENDING_APPROVAL`, and subject-case `APPROVAL_PENDING` are not banned globally. Existing broader §6 obligations remain applicable even when this script does not automate them.


---

<a id="src087-s010"></a>

## SRC087-S010 — 7. Review quorum (normative)

Original source lines 73–83. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Review quorum (normative)

| Change class | Reviewers |
|---|---|
| Financial-normative (`backend/04`, `database/03`, `domains/05–11/24–27`, `api/08`, `backend/11`) | 2, one of whom is the architecture owner; the audit's adversarial checklist (`security/05 §3` two-layer rule) applied to the diff |
| Security-normative (`security/*`, `backend/07/08`, `domains/18/28`) | 2, one security engineer |
| Other normative | 1 + owner |
| Explanatory / operational / external | 1 |

Spec deviations additionally require the errata entry in the same PR (no "follow-up" PRs for errata).


---

<a id="src087-s011"></a>

## SRC087-S011 — 8. Tests / acceptance criteria

Original source lines 84–89. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Tests / acceptance criteria

Lint fixtures for each §6 rule (missing front-matter, unbumped hash, MAJOR-without-errata, count mismatch, external-only change); manifest generation reproducible; DoD record template updated with the pinned-version field. Acceptance: the root manifest describes the current library release, all live documents/fixtures carry their required metadata, and CHANGELOG preserves the release history through that release. Archived metadata is assessed against its historical role, not current live-file requirements.

For the focused verifier, negative regressions must fail if the root manifest is missing/replaced with the historical inventory, an archived/tooling file is counted as live, a packaged companion lacks its package hash, or a metadata-only bump lacks the required explanation. Positive controls retain the archived 1.5.1 manifest and permit an explicitly explained metadata correction. Fixture and approval regressions are enumerated in `implementation/03 §9.1`. Tests run against temporary copies or in-memory mutations and never rewrite the release fixtures or archived evidence. The result names package revision, baseline (if used), checks actually run, failures and NOT_RUN checks; passing this focused verifier is not a claim that every documentary or application gate passed.


---

<a id="src087-s012"></a>

## SRC087-S012 — 9. Open decisions

Original source lines 90–93. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Open decisions

None business-level. Technical: whether `docs-external` gets its own release line (interim: no — it moves with the library release).


---

<a id="src087-s013"></a>

## SRC087-S013 — 10. Dependencies

Original source lines 94–97. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Dependencies

`00-README`, `97`, `98`, `99`, `implementation/03/05`, `infrastructure/11`, `database/11 §8`, `spec/ERRATA-V4.4.md`.


---

<a id="src087-s014"></a>

## SRC087-S014 — 11. Review record versus activation evidence

Original source lines 98–100. Mapping: document-level fallback. Review queue: E0.01, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Review record versus activation evidence

Automated/agent document review is recorded as such and does not impersonate the architecture owner, security engineer or business policy owner. A completed documentation package may be delivered with their implementation/activation review gates explicitly pending; no authoring task is left unfinished solely to obtain a production sign-off. Code release and capability enablement must satisfy §7 and the implementation checklists. Historical audit PASS entries remain historical; each release states exactly which checks actually ran and which runtime evidence is still absent.
