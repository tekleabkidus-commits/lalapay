# E0.01 — Pin and verify the authoritative documentation baseline

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Register the 2.1.0 release as the requirement baseline, preserve its archive and distinguish document checks from future runtime evidence.

Parent stage: [E0](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

No predecessor work package; start after baseline and workspace checks.

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Baseline identity record containing release, root-manifest path, checksum and package inventory identity.
- [ ] CI invocation of the existing documentation verifier and its regression suite.
- [ ] Requirement-to-work-item and decision-register import rules with explicit unresolved status.
- [ ] Evidence record template including baseline, tool revision, checks run, NOT_RUN checks and limitations.

## Implementation procedure

1. Inventory the root live manifest and compare all live document paths, IDs, versions and hashes with the 160-document package.
2. Verify PACKAGE-CONTENTS-SHA256 coverage separately, including companions and historical files excluded from the live count.
3. Run the existing verifier from the package root; name a previous baseline only when available and report comparative checks NOT_RUN otherwise.
4. Run negative and positive regressions against temporary copies for historical-manifest substitution, count changes, missing companion hashes and metadata-only bumps.
5. Validate OpenAPI fixtures, derive totals independently with exact arithmetic, verify RFC8785 digests and check linked approval vocabulary.
6. Record open decisions and normative-owner precedence; preserve the release bytes and exclude the interactive demo from all requirements and examples.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E0.01-AC01 | Replacing the root manifest with the historical archive inventory fails verification. | NOT RUN |
| E0.01-AC02 | Adding a tooling or archive file to the live count fails while retaining the untouched archive passes. | NOT RUN |
| E0.01-AC03 | Mutating a statement row while retaining stale totals fails even if the digest is recomputed. | NOT RUN |
| E0.01-AC04 | FINAL with null totals, missing required fields or a corrupt canonical digest fails. | NOT RUN |
| E0.01-AC05 | Adding CANCELLED to the shared approval state CHECK fails; legitimate withdrawal CANCELLED remains valid. | NOT RUN |

## UI and cross-team handoff

- Provide source links and evidence-state vocabulary for later UI implementation briefs; no end-user screen is delivered.
- Use only authoritative frontend documents for later screen definitions.

## Boundary and prohibited shortcuts

This establishes document integrity and planning traceability; it does not claim that application migrations, financial invariants or production tests have run.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../../reference/source-guides/implementation-03.md) |
| implementation/08 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md) · [Section guide](../../../reference/source-guides/implementation-08.md) |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| 97 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/97-CONSISTENCY-MATRIX.md) · [Section guide](../../../reference/source-guides/97.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |
| CHANGELOG | 2.1.0; AUDIT | [Original](../../../reference/baseline-2.1.0/CHANGELOG.md) · [Section guide](../../../reference/source-guides/changelog.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
