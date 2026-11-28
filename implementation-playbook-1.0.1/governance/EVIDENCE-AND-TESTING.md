# Testing, source coverage and evidence

## Evidence categories

| Category | What it can prove | What it cannot prove |
| --- | --- | --- |
| Baseline checksum/hash verification | The supplied/extracted bytes match the recorded release | Correct business rules or runtime safety |
| Planning library lint | Stage/prompt/source/link/dependency structure is coherent | Semantic completeness or implemented behavior |
| Documentation fixtures/verifier | Packaged schemas/totals/digests/metadata meet executed documentary checks | Application database concurrency, load or real provider behavior |
| Unit/model tests | Deterministic domain rules under the actual tested model | Database isolation, production infrastructure or external provider facts |
| PostgreSQL integration/constraint/race tests | Actual tested transaction/lock/schema behavior | Untested pooler/topology or arbitrary production workload |
| Browser/E2E/a11y tests | Actual tested role/state/browser interactions and accessibility controls | Financial correctness beyond the backend evidence they exercise |
| Load/chaos/restore evidence | Measured behavior and recovery for the recorded data/topology/configuration | Unmeasured tiers, future deployments or guaranteed timing beyond evidence |
| Sandbox provider certification | Tested behavior of that adapter/provider/capability contract | Business agreement, production credentials or untested provider changes |
| Human business/security/release approval | Decision by the named authorized reviewer over identified evidence | Automatically verified implementation or blanket future authority |

## Registers

The library currently defines 1244 authored acceptance scenarios, 58 source named races and 25 flow allocations. [ACCEPTANCE-SCENARIOS.csv](../registers/ACCEPTANCE-SCENARIOS.csv) begins NOT_RUN; [NAMED-RACES.csv](../registers/NAMED-RACES.csv) retains the source IDs, exact scenario/expected outcome and source line. Every named race must have an executable owner and evidence, including out-of-order R41 and the R54–R58 follow-up set. Number order is not permission to skip a row.

The 160 source documents, 2700 sections and 12418 text units are retained in registers. Units are paragraphs, list/table rows and fenced/code blocks with line ranges and content hashes. They include metadata, examples, audit and reference content as well as requirements. Every nonblank source line is accounted for. **Document-level fallback allocation is not sentence-level semantic proof**; owners must classify applicability and map real requirements to code/tests. A reference-only disposition needs a reason and cannot discard a normative obligation.

## Test selection and completion

Run the source qa/01–12 inventories plus each work package's scenarios. The authored scenarios supplement the source set and never replace it. Each new financial invariant or race ships with its creating epic; E16 consolidates and measures the complete system. Use actual PostgreSQL independent sessions/barriers for concurrency. Mocked sequential execution cannot validate admission/lock/constraint behavior.

Verify both success and rejection atomicity: forbidden/foreign tenant, stale version/reason/assignment, duplicate payload/same key, payload mismatch, insufficient AVAILABLE, expired/retired policy, changed evidence/permissions, timeout/ambiguous provider outcome, job replay, source unavailable and restore/crash boundaries. Every stress/fault scenario concludes with invariant replay and reconciliation; latency-only success with drift fails.

UI evidence covers every screen's meaningful loading/empty/error/stale/offline/unavailable/permission/MFA/approval/conflict/recovery state across required roles and browsers. Contract fixtures can develop screens early; mark that result separately from actual API integration. Add accessibility keyboard/focus/screen-reader evidence, not just screenshots.

## Result recording

Record test ID, source units, executable test location, exact command, seed/data shape, commit/build, dependency/runtime versions, environment/topology/pooler/configuration, execution timestamp, raw result artifact and reviewer. For performance include plans/histograms/row-byte sizes and failed/aborted capture attempts. For security include finding/retest identity. For provider cases attach safe contract evidence and capability version. Never log raw secrets or protected evidence unnecessarily.

Keep PLANNED, NOT_RUN, RUNNING, PASSED, FAILED and BLOCKED distinct in project tracking. A skipped test remains incomplete. A test generated but never executed remains NOT_RUN. An inherited result applies only if its code/configuration assumptions still hold; record why reuse is valid or rerun the affected cases.

## Mechanical validation delivered with this library

The validator checks catalog/source identities, 19+19 stage inventory, unique substage IDs, description/prompt pairing, required detailed fields, dependencies/cycles, preserved source hashes, source-unit coverage, authored local links, expected financial flow and named-race inventories, and initial evidence honesty. It does not run the application or source documentation verifier, call a provider, perform browser acceptance, measure capacity or grant human approval. Refer to [VALIDATION-REPORT.md](../VALIDATION-REPORT.md) for actual checks and limits.
