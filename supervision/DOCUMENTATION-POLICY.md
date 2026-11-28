# Stage and substage execution documentation

The user explicitly requires all review changes to be documented at both stage and substage level. These are living execution records that accompany the existing detailed Playbook/Kit descriptions and prompts. Preserve original source bytes, IDs, historical findings and prior execution evidence.

## Records required for every active stage and substage

The current approved Kit's `SESSION-HANDOFF.md` remains the existing continuity record. Each assigned implementer updates only its own stage/substage records after a checkpoint and before its turn/context ends. If a candidate Kit is still under migration review, preserve the existing records and put current supplemental evidence in the assigned delivery directory until the supervisor confirms the active pointer. Do not independently regenerate or migrate shared registers.

Under `delivery/engineering/E##/` or `delivery/ui/U##/`, maintain a stage-level `EXECUTION.md` and one `<original-substage-id>/EXECUTION.md` for each child. A stage summary links every child; each child has its own actual disposition. These files supplement the existing full documents rather than replacing them. The implementer owns these indexes; reviewers retain independent reports under their own review directories.

Each execution document must include:

1. Stage/substage identity, governing source IDs/sections and frozen hashes or exact source snapshot, active planning version, current implementer/reviewer task IDs and timestamps.
2. Actual built behavior, partial work, confirmed missing work and unverified assertions. Preserve separate design, contract, implementation, integration, verification and enablement states; do not use a vague single DONE flag.
3. An append-only change history: change ID, trigger/request, prior versus resulting behavior, files/commit or immutable manifest, rationale and affected requirement/screen/acceptance IDs. Record source corrections and implementation suggestions distinctly; no undocumented expansion or bypass.
4. A review index: request/checkpoint ID, reviewer report and immutable snapshot, every finding ID, severity, disposition, associated repair, retest evidence, open questions and remaining gates. Link B's report unchanged; A must not rewrite B's outcome.
5. Coverage: every applicable deliverable, requirement/source unit, acceptance scenario and UI screen/state/role points to actual implementation and evidence, or an explicit incomplete/reference-only/out-of-scope disposition with rationale and owner. A file existing or a source being read is not implemented coverage. Preserve stable catalog IDs and cross-references; unresolved document fallback allocations remain review work.
6. Exact tests actually run, environment and snapshot, results and artifact paths. Keep FAILED, NOT_RUN, BLOCKED and stale evidence visible with practical impact. Fixtures, unit checks, browser tests, load tests and actual provider/runtime qualification must remain distinguishable.
7. Dependencies and contract gaps with owner, affected behavior, next closure evidence and status. Cross-stream modifications identify every affected stage/substage and schedule its review/retest.
8. Next concrete action and a new-session handoff listing what to read, what already exists, what is missing, the current code/evidence snapshot and unresolved decisions. The next task should not depend on conversational memory.

Do not manufacture historical change dates or claim prior checks were run when reconstructing an index. Mark reconstructed records with the actual reconstruction time and cite original evidence. Link large field/screen/scenario matrices instead of duplicating them inconsistently.

## Review and supervisor checks

B verifies both the implementation and the completeness/accuracy of these stage/substage records against the checkpoint. A confirmed documentation omission is recorded as a finding and repaired before that checkpoint can be accepted. B's own report records all examined changes, actual validation, limitations and its recommendation. Changes authored by B receive independent A/lead verification as required by the ownership protocol.

At a stage checkpoint the supervisor checks every child document, source/acceptance coverage, findings and test evidence. Carry unresolved obligations explicitly into both the outgoing and incoming stage handoffs. Completion of later integration must update each affected earlier record with the closing evidence while preserving the original deferral history.

At project close, reconcile all stages and substages against the canonical inventory and source additions; no missing record or unchecked mandatory gate is hidden by a summary PASS. Distinguish source-permitted disabled optional features from unfinished mandatory requirements.
