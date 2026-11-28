# S1B-PKG-001 — immutable package and preservation review

Review request: S1A-REQ-001. Reviewer: S1B package-preservation subagent. Disposition: **PASS for scoped package integrity, content preservation and rebuild mechanics, with one low-severity evidence-hash correction.** This is not E0 application or full-stage acceptance.

## Exact snapshot

All three SHA-256 values independently match the request:

| Archive in outputs/ | SHA-256 | File members | Manifest rows |
| --- | --- | ---: | ---: |
| LalaPay-Implementation-Playbook-1.0.1.zip | add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b | 986 | 985 |
| LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip | b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d | 2412 | 2411 |
| LalaPay-2.1.0-Updated-Documentation.zip | 5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552 | 172 | 171 |

Checks completed at 2026-09-08T21:29:47Z (snapshot) and 2026-09-08T21:30:30Z (last isolated subprocess). Each PACKAGE-CONTENTS-SHA256.csv enumerates precisely every other archive member, with matching byte length and SHA-256. All CRC checks passed. No duplicate names, case collisions, parent/absolute/backslash/drive escapes, symbolic-link entries or trailing-dot/space path components were found before extraction. Original archive hashes remained unchanged after isolated execution.

## Expected / actual preservation

| Stable check ID | Expected behavior and source section | Actual independent result |
| --- | --- | --- |
| S1B-PKG-001-C01 | S1A-REQ-001 immutable snapshot table and embedded-copy claim | All supplied hashes match; all 986 standalone files equal embedded Playbook bytes and member sets. |
| S1B-PKG-001-C02 | S1A-REQ-001: source 2.1.0 unchanged | Both 172-member frozen baselines and current documentation/ match the actual source ZIP exactly, including its root manifest. |
| S1B-PKG-001-C03 | before-sha256.json: pre-existing work must remain unchanged | All 3,463 captured files hash-match: documentation 172; Playbook 1.0.0 948; kit 1.0.0 2,330; outputs 10; historical E0 evidence 2; supplied review 1. New files outside that captured set are not called drift. |
| S1B-PKG-001-C04 | S1A-REQ-001: ten stable-ID/live-column sets retained | All ten old/new ID sets match and have unique IDs. All 84,720 checked execution/classification/live cells match. Row counts are below. |
| S1B-PKG-001-C05 | S1A-REQ-001: 12,418 source units retained | All 12,418 IDs, text, text_sha256, start_line, end_line, doc_id and section_id values match old Playbook 1.0.0; each text_sha256 also independently matches the current text. |
| S1B-PKG-001-C06 | prepare.py copytree and reconcile_and_assemble.py append_once; preserve existing kit intake/history | All 268 original live records retain their historical text. 263 are byte-identical, 2 retain an exact byte prefix plus appends, and 3 normalize CRLF/LF line endings then append documented checkpoints. See qualification below. |
| S1B-PKG-001-C07 | Playbook authoring/live_registers.py lines 17–46: retain live/custom fields, reject orphaned IDs, record definition changes | Isolated end-to-end rebuild with synthetic prior PASSED evidence, a custom column, and reviewed/classified source unit retained all ten ID/live/custom sets. Scenario restoration was recorded in DEFINITION-RECONCILIATION.json with REVALIDATE_IF_REFERENCED and old reconciliation history retained. |
| S1B-PKG-001-C08 | Kit authoring/build_kit.py lines 21–25, 411, 544, 567 and 583; live-preservation guide | Full isolated rebuild retained exact bytes of all 268 live files and 47 additional contracts/review/evidence files, including a new mixed-newline handoff sentinel and two synthetic evidence/review artifacts. |

| Register | Stable rows |
| --- | ---: |
| WORK-PACKAGES.csv | 227 |
| ACCEPTANCE-SCENARIOS.csv | 1,244 |
| SCREEN-INVENTORY.csv | 318 |
| SOURCE-DOCUMENTS.csv | 160 |
| SOURCE-SECTIONS.csv | 2,700 |
| SOURCE-UNITS.csv | 12,418 |
| NAMED-RACES.csv | 58 |
| FINANCIAL-FLOWS.csv | 25 |
| MODULE-OWNERSHIP.csv | 37 |
| DEPENDENCIES.csv | 393 |

The 37 module register rows are a preservation count, not acceptance of the disputed canonical module inventory or SupportLookup scaffold. Semantic source questions are reviewed separately by the parent S1B task.

## Informational qualification S1B-PKG-001-N01

Severity: informational; no lost historical content found. The claim that all 268 live records were transferred **exactly before appends** is supported by A's contemporaneous 012-preservation-before-reconciliation command record and output (exit 0, at 2026-09-08T20:56:36Z), and by the inspected check's actual byte comparison. That earlier instant cannot be independently replayed from the final archive.

The current immutable archive supports the narrower independently demonstrated statement: all original history is preserved, with exact equality/prefix equality for 265 records and newline-normalized original text for CONTINUITY-REGISTER.md, engineering/E00/SESSION-HANDOFF.md and engineering/E00/E0.01/SESSION-HANDOFF.md. Normalized diffs contain only appended DOCS checkpoints. Five complete diffs and per-record hashes are saved. The reviewer harness's initial strict raw-prefix check flagged those three files; retained initial logs show that result, and the final classification was corrected after inspecting normalized diffs. This is a harness assumption refinement, not a reported S1A history-loss defect.

Recommendation: preserve this distinction when summarizing evidence; do not overwrite newer live 1.0.1 handoffs from these archives. No correction or user decision is required on this preservation point.

## Finding S1B-PKG-001-F01 — raw log hash field identifies normalized text

Severity: **Low (P3)**; evidence provenance defect, not package or history corruption. Source: S1A-REQ-001's exact command/hash/raw-log claim; work/release-1.0.1/run.py's log writer and output_sha256 assignment. Expected: a field named output_sha256 paired with a log path identifies that file's actual bytes, or explicitly declares the normalization it hashes. Actual: **all 20 command records' output_sha256 values fail raw-file comparison and match LF-normalized log text instead**.

Smallest reproduction: calculate SHA-256 over evidence/documentation-1.0.1/commands/012-preservation-before-reconciliation.log. Its raw hash is `7f9a87643250aef6e1b310bd769496eb7d2cff260a836566a22a09b7b7cd20cc`; the command metadata declares `e778d6b250fc2c367f53e051c22bb1ab9e07ffba5d1a13606b0a5942925bc886`. Replacing CRLF with LF before hashing produces the declared value. The writer uses Path.write_text(result.stdout), which translates newlines on Windows, then hashes result.stdout.encode() rather than the written file. A consumer comparing the declared hash against the referenced log bytes will reject every current command log.

Recommended bounded correction: keep existing logs and metadata intact; provide an additive reconciliation/identity sidecar that records each raw log SHA-256 and labels each legacy value as LF-normalized UTF-8 stdout. For new runs, either write exact encoded bytes and hash them, or hash the file after writing. Require a regression that compares each recorded raw hash to read_bytes() on a log with multiple lines under Windows. Do not discard earlier failed runs or claim this review's normalized match establishes independent execution truth. All raw log bytes remain bound by the verified archive manifests, so this finding does not invalidate the independently executed preservation/kit results.

Evidence: command-output-hash-audit.json contains all 20 exact metadata/log paths and hashes, raw versus normalized comparisons, and CRLF counts. A bounded Windows reproduction in reproduce_log_hash_contract.py confirms the legacy mismatch and the proposed hash-after-write correction using byte-identical before/after log fixtures; results and saved historical record/log/runner copies are retained under this reviewer directory. The inspected runner SHA-256 is `d52889b06962ceb7560d193415fe45163afda33dbded149ab28a4e6fcb6dccfd`. Historical runner-hash binding is **UNAVAILABLE**: record 012 has an empty authoring_snapshot and no runner/tool hash. Its saved source explains the observed mismatch, but is not claimed to be independently pinned to that earlier invocation. Parent S1B determines whether this correction must precede its overall document-review disposition.

## Actual isolated execution

Environment: C:/Python314/python.exe, Python 3.14.3; -B and PYTHONDONTWRITEBYTECODE=1. All execution happened under supervision/reviews/S1B/package-preservation/isolated-20260908T2129/. No generator, validator, migration or test wrote S1A's application, authoring, source or live handoff files.

Four recorded subprocess commands all exited 0:

1. Kit authoring/validate_kit.py on the fresh extracted snapshot: **7/7 checks PASS**.
2. Playbook authoring/build_library.py after synthetic prior-execution fixture edits: ID/live/custom-field preservation PASS; changed definition and revalidation record PASS; seven protected governance/template files unchanged.
3. Playbook authoring/build_library.py again: all 17 CSV/governance/template files byte-identical to the preceding rebuilt state.
4. Kit authoring/build_kit.py after synthetic history/evidence appends: all 268 live + 47 additional protected files byte-identical.

The independent harness also exercised orphan removal through write_register (rejected before overwriting the original fixture) and both PASS/PASSED missing-evidence checks (rejected). Its **34 scoped assertions passed**. Synthetic strings test retention only and are explicitly not application evidence. Parent S1B runs the supplied correction regression suite separately; it was not redundantly rerun here.

Reproduction: run verify_snapshot.py from this report directory for the read-only comparisons. verify_isolated_rebuilds.py uses a fresh unique isolated directory and intentionally refuses to reuse an existing one; change its RUN suffix or copy the script with a new suffix before repeating. It extracts only request-hash-bound, safety-checked ZIPs, applies fixtures under that directory, captures each command's stdout/stderr, and writes hashes and an eight-file mutation diff. Existing isolated outputs must not be mistaken for an unmodified release snapshot.

## Evidence and limitations

- snapshot-check-results.json and input-hashes.json: archive/member, old-file, live-record, unit and register evidence; all 268 record hashes and exact classifications retained.
- isolated-rebuild-results.json: exact commands, paths, UTC start/end times, exit codes, executing Python version, 34 assertion outcomes and packaged authoring module hashes.
- isolated-mutation-diff.json: exact before/after hashes for every changed or added file in the isolated reproduction.
- Per-command stdout/stderr logs, snapshot-check.log, and initial strict-check results/log are retained. REVIEW-EVIDENCE-SHA256.json binds review scripts, report and output evidence; historical 012 command identity and its raw-versus-normalized distinction are separately recorded.
- Actual prior-release 2.0.0 comparison: **NOT_RUN**. No claim that author-supplied earlier PASS results were independently rerun except the named current checks. No application behavior, E0 completion, provider, deployment, production or financial activity was evaluated or executed.
- Merge protection retains earlier statuses and records revalidation work; it does not prove retained evidence is still valid against changed definitions. The supervisor must use current application evidence for stage acceptance.

Exact next action: parent S1B incorporates this scoped PASS, low-severity S1B-PKG-001-F01 correction, and informational transfer qualification into the combined S1A-REQ-001 result. This subtask is complete and available for a bounded new snapshot or follow-up; no live-file ownership is claimed.
