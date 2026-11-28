# S1B-HIST-001 — independent historical finding verification

Disposition: F-001, F-002 and F-004 confirmed; F-003's duplication concern confirmed with a correction to its literal line-count claim. This is an E0 planning-artifact review, not application or full-stage acceptance.

Snapshot: 769 current local authored 1.0.0 files enumerated in `S1B-HIST-001-SHA256.txt`. SHA-256 of that manifest: `0c356d7dc9312d31502468573b30ce7982eed54ede61aacefaa47b5d7ad5171b`. The independent script reads each input into memory, calculates from those bytes, and checks identical bytes at the end. All 769 remained unchanged. Exact per-file hashes, timestamps, command, measurements and line anchors are in the adjacent manifest and `S1B-HIST-001-results.json`. The historical review was treated as claims to test, never as execution instructions.

Actual command from the project root:

```powershell
C:\Python314\python.exe -B supervision\reviews\S1B\historical-findings\verify_historical.py
```

Exit 0. This script uses Python's standard library and does not import or execute any project builder, shipped validator, generator or migration. Only this review directory receives writes.

## Findings

### S1B-HIST-001/F-001 — confirmed material traceability defect; high confidence

Scope: all planning stages, tracked as an E0 library correction. Expected: a source section/unit queue is either semantically scoped or explicitly identified as a document fallback, and its granularity is accurately described. Actual: 160/160 documents have exactly one identical section queue and one identical unit queue. All 2,700 sections and 12,418 units inherit the parent document's queue. All section rows say `document-source allocation; semantic review pending`. Correction to the historical report: the unit CSV has no `mapping_basis` column; the inherited allocation is demonstrated by comparing its queue to its document, not by reading that nonexistent column.

Evidence: `implementation-playbook-1.0.0/authoring/build_library.py` lines 153–190 computes `tasks` once at line 160 and `allocated` at line 162, then uses it for both row loops; `registers/SOURCE-{DOCUMENTS,SECTIONS,UNITS}.csv`. The spec has 420 sections and 3,174 units, all routed to U3.05; only U3.05 explicitly names the spec in the substage catalog. 24 documents have one candidate substage, including 9 NORMATIVE documents. 5,875 units have E0 as their primary stage. The source guide openly says allocation is document-level at line 9; the README at lines 57–61 describes mechanical indexing and warns that source allocation is a review queue. This mitigates overclaiming but does not make the spec's sole commission-UI queue useful for requirement coverage.

Validator review: `authoring/validate_library.py` lines 98–124 checks document candidate existence/validity, line retention and contiguous section coverage; it does not test semantic routing. Smallest source-consistent fix: explicit section mappings with documented fallback semantics and derived work-package coverage. Preserve all source bytes and tracked evidence while regenerating.

Reproduction: run the independent script and inspect F-001 counters and details. Required verification for 1.0.1: section rules and inherited descendants must resolve to real task IDs; unit allocation must follow its containing section; broad spec topics must map to appropriate source-owned task scopes; unmapped NORMATIVE/SPEC counts and limitations must remain explicit. A good-looking count alone is insufficient.

### S1B-HIST-001/F-002 — confirmed medium scope ambiguity; high confidence

Expected: shared parent-stage guidance must retain mandatory applicable constraints while clearly stating that it does not expand the selected substage assignment. Actual: for both roles, 227 substage prompts contain exactly 38 distinct bodies for each of four headings: `Stage-specific review focus`, `Failure probes that must be considered`, `Scope-specific repair boundaries`, and `Required evidence and continuity emphasis`. Every sibling shares all four bodies.

Evidence: `claude-codex-stage-kit-1.0.0/authoring/build_kit.py` lines 131, 135, 139, 184 renders these lenses. In E7.04's review prompt, line 11 limits work to assignment/start/redirect; lines 43 and 57 include Flow 24, and line 51 calls for emergency mass-cancel across PROCESSING/FROZEN/PAYOUT_CLAIMED fixtures. Its playbook README lines 17–47 specifies assignment, processing and redirect deliverables/tests. Those parent requirements remain valuable integration constraints but their heading/scope relationship is ambiguous.

Reproduction: section-extract all 454 substage role prompts and count exact text; results include the complete E7.04 bodies. Smallest fix: relabel all four sections as parent-stage context with intersection-only applicability and say the selected substage's own deliverables/procedures/acceptance/boundary define its owned work. Required verification: no sibling loses shared safety constraints; all 227 prompts per role use consistent scoping language; example E7.04 does not become the owner of Flow 24 or emergency-containment implementation by heading implication.

### S1B-HIST-001/F-003 — confirmed low disclosure issue; historical line count corrected; high confidence

Expected: inventory counts distinguish scope templates, role variants and repeated scenario instances. Actual: 265 role pairs exist. All 227 substage pairs differ by exactly three lines. The 38 parent-stage pairs have additional differences in role-specific child prompt links (6–16 changed lines total per pair). Therefore “all 265 pairs differ by exactly three lines” is literally false on this snapshot; the substantive conclusion that the variants share nearly all scope content is supported.

The acceptance register has 1,244 instances and 1,042 exact scenario texts. Two UI floor templates each occur 102 times: AC04 for loading/empty/failure/stale-state coverage and AC05 for keyboard/screen-reader/responsive coverage. All 102 UI substages have both; 318 screen contracts exist. These are valid per-screen floors, not 204 individually authored scenario designs.

Reproduction: independent `difflib` line comparison for each role pair and exact `Counter` over parsed CSV scenario text; see F-003 results. Smallest fix: state 265 shared scope templates, two role variants each, 1,244 scenario instances/1,042 exact texts, and two UI templates repeated 102 times. Required verification: disclosure matches archive contents and preserves per-screen evidence requirements. Repetition itself is not a reason to remove required tests.

### S1B-HIST-001/F-004 — confirmed low governing-source visibility defect; high confidence

Expected: playbook-only consumers can directly find global source authority without relying on the companion kit. Actual: the governing-source table cites the spec in only U3.05 (1/227 substage READMEs), the source index in 1/227, and errata in 0/227. Kit mitigation confirmed: every one of 265 prompt pairs cites all three globals in both required-source sections.

Evidence: `implementation-playbook-1.0.0/authoring/build_library.py` line 279 renders only `t['sources']`; `claude-codex-stage-kit-1.0.0/authoring/build_kit.py` line 65 separately injects globals. The spec authority in the common prompt is not a replacement for direct governing-source links.

Reproduction: parse the governing-source table in each of 227 substage READMEs and the required-source section in all 530 kit prompts. Smallest fix: add explicit source-index/spec/errata rows as global authority separately from section ownership. Required verification: every standalone stage/substage description and prompt directly links all three global sources without implying every source unit belongs to every substage.

## Limitations and next action

These checks cover current local 1.0.0 authored bytes, not original archive provenance. The historical E7.04 word percentages were not reproduced because their counting/category rules were unspecified. No live continuity/handoff records, changing 1.0.1 directory, runtime application, provider, business-policy approval, baseline correctness or full E0 acceptance was assessed. No builds, shipped validators, generators or migrations ran.

Next action: root now has S1A-REQ-001 with fixed 1.0.1 archive hashes. This reviewer will independently check F-002–F-004 in those archive entries; root owns F-001 semantic review and a separate reviewer owns packaging/preservation checks. S1B-HIST-001 remains historical evidence and must not be treated as acceptance of 1.0.1.
