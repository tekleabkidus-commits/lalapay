# S1B-REV-012 — E0.04 static migration lint

Disposition: REVIEWED_WITH_FINDINGS. Three new findings: two P2 rejection gaps and one P3 CLI evidence gap. No migration or credential/key/service was executed or issued. This is independent agent review of static tooling, not E0.04/E0 acceptance or qualified database/security approval.

Input S1A-REQ-012:898 immutable members, manifest SHA256 `5e7d35127e5eb520edc4f99b0a5476941634577b9bf9c4f939c1d046aa63b055`. Linter SHA256 `564fda66868a711fed1377fb06d2651a0c262e5d9fa5d159f3817bc6648b5ff0`. All898 members verified and755 app files copied under B/r12. The746 previously reviewed REQ009+010 app files are unchanged; exactly nine new files add the migration tooling/fixture and empty live migration directory marker. No existing app file is removed. Source2.1.0 remains active; candidate3.0.0 remains separate and unadopted.

## S1B-E004-012-F01 — P2 — recognize complete ADD COLUMN semantics

`application/tooling/migrations/migration_lint.py` lines231–237 accepts an ADD COLUMN prefix plus any remaining definition after checking literal NOT NULL, DEFAULT and REFERENCES tokens. Actual CLI probes return PASS for:

```sql
ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS review_id BIGINT GENERATED ALWAYS AS IDENTITY;
ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS review_id BIGSERIAL;
ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS safe_note TEXT CHECK (actor_type = 'SYSTEM');
```

These are not the supported plain nullable additions: identity and serial forms imply NOT NULL; serial also supplies sequence-generated defaults. The last statement restricts an existing protected column: actual database/02 lines632–633 admits SAAS_USER/TENANT_USER/AGENT/SYSTEM/PROVIDER. PostgreSQL permits a column CHECK to reference other columns. The inline form bypasses both the protected-table constraint guard and status-set review. It can reject existing or future permitted audit events despite being labelled EXPAND. Primary-key and large-table identity variants also pass the static CLI; the former is an unsupported implicit non-null/index form, not a claim that adding a second primary key to the existing agents schema would execute successfully.

Source database/11 §4.3 permits only additive nullable columns/new indexes for these protected tables; §§4.6/4.8 require the staged non-null path. PostgreSQL documents [identity nullability](https://www.postgresql.org/docs/17/ddl-identity-columns.html), [serial expansion](https://www.postgresql.org/docs/17/datatype-numeric.html#DATATYPE-SERIAL) and [column/table CHECK semantics](https://www.postgresql.org/docs/17/ddl-constraints.html#DDL-CONSTRAINTS-CHECK-CONSTRAINTS). SQL semantics are source-backed; only the linter was executed.

Repair: use a complete, closed supported column-definition grammar and reject unknown/unreviewed forms, including identity/serial aliases, implicit primary/unique constraints, generated expressions and inline CHECKs unless separately supported with all corresponding guards. Do not patch only one spelling. Retain harmless keyword string literals and normal nullable additions. Tests must include the actual protected actor_type example, implicit-null forms and safe controls.

## S1B-E004-012-F02 — P2 — CHECK narrowing is not confined to IN syntax

Linter lines238–247 rejects an existing-table CHECK only when its body contains IN(. Fresh `ADD CONSTRAINT ck_agents_status CHECK (status = 'ACTIVE')` and `CHECK (status = 'ACTIVE' OR status = 'PAUSED')` both pass in EXPAND. Equivalent IN('ACTIVE') is rejected MIG005, proving the result depends on expression spelling. Actual database/02 lines203–205 permits PENDING/ACTIVE/SUSPENDED/BLOCKED/RISK_FROZEN; adding the equality constraint narrows its accepted values even without dropping the old named constraint. Existing excluded rows cause validation failure; absent such rows, future old-code writes can fail during the rolling window. A generic preflight marker provides no old/new state-set proof.

Repair: either conservatively reject unsupported existing-table CHECK additions regardless of expression spelling, or require and verify a sufficiently precise reviewed old/new semantic contract. Keep the documented source-permitted widening rule distinct from unsupported tooling. If the supported subset is narrowed further, explicitly update README/positive controls; B's nonstatus counter check control currently passes but does not require supporting arbitrary CHECKs forever. Source database/11 §§3–5 governs compatibility, not the regular expression.

## S1B-E004-012-F03 — P3 — report invalid root input through the CLI result

At line280 `resolve(strict=True)` runs before the structured result/error path. Running the actual CLI with a nonexistent migration directory and `--json <B/evidence/path>` exits1 with an uncaught FileNotFoundError and creates no JSON report. It fails closed; no safety bypass is claimed. The requested machine-readable failure evidence is missing precisely when a caller supplies an unavailable path.

Repair: classify root resolution/type/read failures in the ordinary FAIL report and preserve nonzero exit. Test absent path, file instead of directory and an inaccessible path where supported, plus the existing empty-root and positive controls. Do not conceal failures or return a vacuous PASS. Report-write failures should remain explicit nonzero failures if the destination itself cannot be written.

## Actual review and validation

B ran27 original test methods, the positive fixture CLI and PHP8.3.30 syntax check: pass. Empty actual migrations correctly return FAIL/MIG000. Thirteen independent SQL probes were executed through both copied lint/API or actual CLI as recorded: eight expected rejection examples returned PASS; the existing IN-list negative is rejected; four supported positive controls pass. Missing-directory CLI separately produces the unstructured failure. All original failures/logs/probe packages are retained. No PostgreSQL execution, grants, table sizes, lock measurements or live mutation is claimed by these probes.

Checked actual database/11 §§3–10 and five pinned database01/02/03/10/11 hashes against REQ011's frozen2.1.0 predecessor, not its candidate. Protected core names and `_snapshot` matching cover §4.3; extra immutable owner names are conservative. Original tests exercise all nine rejection categories with positive controls, but F01/F02 show the passing suite does not cover semantic alternatives. Exact thin PHP wrapper comparison, phase/name/hash/metadata checks, no plain large indexes, separate validation/backfill/CONTRACT metadata and member completeness remain useful static controls. Arbitrary runtime expressions, actual retry/catalog recovery, fleet telemetry and source-complete migrations remain outside what strings can establish.

All755 copied app files and898 snapshot members remained stable after the main review run. Additional probe writes are confined to B/probes and reports. All17 original inherited Temp proposal/evidence identities independently rehashed unchanged. Seven execution records preserve REQ011 byte prefixes: E00 and E0.04 append A10; the other five are unchanged. A10 maps DEL02/03, STEP03/04 and static STEP05/AC03 as pending B, while DEL01/04 and runtime AC01/02/04/05, complete schema/drift/rolling/rollback/unknown-status work remain incomplete. Twelve UI obligations and downstream E0.05/06 dependencies are retained; no handoff is accepted by this review. B's initial supplementary check incorrectly expected A10 in all seven records; it failed, and `supplement-attempt1.py` is preserved. The corrected audit records the two actual appends and five unchanged records; this is not an A defect.

Evidence: review.py; input-audit.json; app-diff.json; source-pin-audit.json; commands.json and raw-byte-hashed logs/; actual probe SQL/metadata/PHP packages under probes/; probe-results.json; extra-probe.json; results.json; supplement.json. The original27 tests were executed without editing them. All temporary/cache paths stayed inside B/r12. No unnecessary Composer/vendor or encryption suite rerun occurred.

## Next scope and ownership

A repairs these three findings in a new immutable snapshot/overlay and appends the repair/results to current handoffs; B retests affected lint/CLI controls plus the original exact counterexamples and file/source preservation. No database service is necessary. Previously closed app/scanner/documentary findings remain closed.

Separately, source candidate F01 remains OPEN and Q01 is answered for authoring by SUP-010: prepare the explicit encrypted fixture-store/root-key proposal; its correction and qualified conformance are pending. New scope is captured at ../r11-sup010/. SUP-G004-A/B/C, SUP-G001–003 and all incomplete actual/runtime/hosted/UI gates remain OPEN. Source2.1.0 and adopted bounded planning/Kit1.0.1 remain unchanged. B has no currently running test process; resume with the exact repaired candidate and migration-lint identities, preserving all earlier reports.
