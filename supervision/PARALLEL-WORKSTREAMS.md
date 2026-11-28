# Parallel engineering and UI delivery

The user's 9 September 2026 instruction authorizes a separately supervised UI stream alongside engineering, with complete stage/substage change and review documentation. This supersedes the earlier default of one active pair across the project. Keep one engineering pair and one UI pair active by default. Each pair has its own implementer A and independent reviewer B. Later pairs are created when the relevant stream has a ready scope; the shared source dependency graph remains binding.

## Initial assignments and ownership

- S1A/S1B: engineering E0. S1A owns `application/`, its engineering evidence, and current documentation correction authoring. It retains sole ownership of the versioned Playbook/Kit build, package and migration work.
- S2A/S2B: UI U0. S2A owns `frontend/`, containing the documented four separate `apps/` and four shared `packages/`, its UI evidence, and delivery records under `delivery/ui/U00/`. Do not modify the backend or shared authoring scripts.
- Reviewers own `supervision/reviews/<B-label>/`, use immutable checkpoints and isolated tests, and may return bounded patches under the existing ownership-transfer rules.
- The supervisor owns control, scheduling, decisions and cross-stream integration dispositions. A change touching both streams requires an explicit file/contract ownership handoff; no simultaneous package-lock, schema, generator, CI or live-register edits.

Initial local execution is necessary because the repository has no HEAD. The directories above isolate writers within that checkout. Each pair must record its actual directory and checkpoint. Once a reviewed Git baseline exists, follow the canonical integration and worktree verification prerequisite in the supervisor runbook.

## U0 scope available now

Authority: Playbook governance/DEPENDENCIES-AND-SCHEDULING.md, U0 scope and U0.03 preparation conditions; normative frontend/01 governs the four React+TypeScript app boundaries. Source-based UI design is allowed before backend implementation. This is a preparation checkpoint, not a waiver of E0 or later dependencies.

S2A starts U0.01's complete screen/dialog/role/journey inventory, including every source addendum. Continue U0.02's source-derived tokens and accessible primitives, U0.03's isolated four-app/shared-package scaffold, and U0.04's state, error and intent interaction fixtures to the extent their stable source contracts permit. Make ordinary visual decisions explicitly as implementation choices, not fabricated business rules. Distinguish contract-only fixtures from backend-verified behavior. No content from the rejected demo may be inspected, copied or used.

Four bundles and separate auth/trust/deployment boundaries remain mandatory. No guessed endpoint, permission, business policy, backend status or provider behavior may fill a source gap. Live binding waits for ratified backend contracts; auth/permissions/secure Files joins require their E2 evidence, and applicable worker joins require E5. Record every missing contract with owner, affected screens/actions, closure evidence and disabled behavior.

## Independent advancement and monitoring

On each wake inspect every active pair listed in CONTROL.json, batching compact snapshots. Persist cursors, checkpoints, findings, blocker counts and next actions per pair. A healthy engineering stream must not prevent UI review, and a UI dependency must not block unrelated engineering work. Both streams may prepare source-authorized independent work while retaining explicit integration gates.

The stage plan's single suggested order is a reference topological order, not a requirement to idle a ready second stream. Select the next ready engineering or UI stage using actual stage/substage prerequisites and verified behavior. Allocate S-numbers once at dispatch; preserve E/U requirement IDs. Before dependency-bearing worktree dispatch, integrate and verify the accepted baseline, and verify the new task contains it. Source-only isolated UI preparation does not consume unaccepted backend code.

Cross-stream changes invalidate affected contract fixtures and acceptance evidence. Record the impacted stage/substage IDs, ask their reviewers to verify the changed snapshot, and keep integration acceptance open until the joined behavior is tested. Never mark an original epic complete from only one of its tracks.

## Documentation and completion

Follow DOCUMENTATION-POLICY.md for every checkpoint, review, repair and stage handoff. The supervisor must reconcile all 38 stages, 227 substages and applicable source obligations, tests and carried gates before final project acceptance. No queue of generated documents, model approval or mocked UI constitutes implemented and verified behavior.
