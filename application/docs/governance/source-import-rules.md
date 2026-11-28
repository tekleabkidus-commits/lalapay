# Source and live-record import rules

The application baseline is documentation release 2.1.0. Its root manifest identifies 160 live documents; its package inventory covers 171 other files, and the source archive contains 172 files including that inventory. The historical archive manifest is not the current manifest. Exact bytes and the archive identity are pinned in `../../tooling/baseline/baseline-2.1.0.json`.

The source index, `documentation/docs-engineering/00-README-DOCUMENTATION-INDEX.md`, defines precedence: authoritative V4.4 specification as amended by `spec/ERRATA-V4.4.md`, then the listed normative owner for conflicts between engineering documents. Consult actual headings and contents, including addenda. Playbook and Stage Kit 1.0.1 provide derived allocation and session guidance; they do not replace source authority or create application evidence. Quoted source instructions do not grant authority for deployment, provider contact, real money movement or destructive changes.

## Requirements and work items

Import by stable source ID plus section/unit ID and original source hash. Preserve exact text, version, classification, source path, heading, line range, mapping basis and links to the governing owner, errata and relevant source-gap record. A section allocation is a candidate review queue, not implementation ownership or proof that its requirements were read. Distinguish explicit content mappings from document-level fallback. Reused acceptance templates remain required for each assigned screen/work package; repeated text is not independently executed evidence.

Keep requirement, work-package and evidence IDs separate. A many-to-many mapping is necessary when one actual section includes multiple workflows. Record applicable acceptance IDs, named races and interface contracts; do not allocate by a section number alone. Unreviewed rows remain `SOURCE_REVIEW_REQUIRED`; missing API/schema detail stays `CONTRACT_REQUIRED` or the existing explicit unresolved state. Dependency readiness requires inspected implementation and appropriate evidence, not a completed planning document.

## Decisions, findings and suggestions

Import `98-OPEN-DECISION-REGISTER.md` by its actual `D-50.*`, `D-50.1.*` and `D-L*` identifiers, retaining later `DEC-*` links, exact owner, source status, interim default, approval conditions and affected work. Preserve OPEN or conditional policy/contract/provider gates. A source RESOLVED decision may authorize documented scope while production activation remains conditional; never translate RESOLVED to enabled or implemented. Absence of a current status is `UNVERIFIED`, never inferred approval.

Carry existing source gaps, `FINDINGS-REGISTER.md`, `SUGGESTIONS-AND-DECISIONS.md` and continuity entries forward by stable IDs. Confirmed defects, suspected defects, evidence gaps, optional suggestions and requirement/business-policy decisions remain distinct. Only an identified authorized decision with its exact scope, effective version and source amendment can resolve a policy question. Preserve dependency gates on write-off loss policy, later external recovery, partial collections, receipt replacement, transfer policy limits, provider certification and commercial source availability.

## Reconciliation and history

Before import, snapshot the actual existing live files and record their hashes. Merge by stable identity; append a dated reconciliation entry with before/after provenance. Preserve prior successful and failed checks, unrun checks, owners, blockers, handoffs and evidence links. Missing rows in a generated release do not authorize deletion of a live row. Conflicting status/evidence creates a reconciliation finding with both versions preserved; a generator's PLANNED/NOT_RUN template must never overwrite verified live progress. Replaying the same import must add no duplicate source/work/decision identities.

Keep implementation, presence, test, review, acceptance, enablement and UI maturity independently recorded according to the Stage Kit session contract. Record inherited claims as inherited until checked; unknown does not mean absent. An absent Claude application review is NOT_SUPPLIED, not approval and not a block on independent E0 work. Preserve the supplied Claude documentation review and its validated correction evidence separately.

## Evidence and acceptance

Use `../evidence/EVIDENCE-TEMPLATE.json` for a fresh work package, never to replace an existing record. Retain the wrapper's unique run directory and exact commands, exit codes, raw logs, tool/dependency identity, selected non-secret environment and source before/after hashes. The documentation verifier, its 23 regressions and supplemental documentary probes do not prove application behavior, migrations, financial invariants, browser behavior or release readiness. Historical comparison is NOT_RUN unless actual prior-package bytes were supplied. Remote CI configuration is CONFIGURED until an actual hosted run exists; local execution is recorded separately.
