# LalaPay 2.1.0 — Independent-review follow-up

The supplied 2.0.0 design remains the starting point. This update resolves the confirmed documentation gaps and adds repeatable verification tooling.

| Finding | Resolution |
|---|---|
| RW-001 — capture scope and financial-write contention | Define complete bounded lineage/day, tenant-control/day and normalized feed captures; separate tenant horizon from scope coverage; preserve old-day source corrections and correct cutoff boundaries. Add required per-tier size ceilings, proposed timing/cooldown targets, watchdog/uncertain-outcome behavior, alerts, load qualification and R54–R58. |
| RW-002 — manifest convention | Name the root docs-manifest.json explicitly in the versioning owner and consumers. Preserve the historical 1.5.1 manifest at its existing path; it is excluded from current inventory. |
| RW-003 — four metadata-only version bumps | Confirm all four unchanged bodies by reconstructing their prior headers and matching the archived 1.5.1 hashes. Record the version/status/date changes and unknown original rationale in CHANGELOG; retain the delivered history and require reasons for future metadata-only bumps. This verifies those four files only, not the original full 1.5.1 diff. |
| RW-004 — repeatable fixture proof | Add scripts/verify_documentation.py, dependency requirements and negative regression tests for schema, row-derived Decimal totals, RFC8785 digests, inventory, metadata and contextual approval names. |
| RW-005 — approval vocabulary | Targeted reads found the canonical five approval states consistent; automate that check without banning legitimate withdrawal CANCELLED or independent case states. No application-state rename is introduced. |

The new verifier additionally found 23 pre-existing front-matter/body classification mismatches. Their labels now agree with their already stated body authority. The 21 otherwise unchanged documents receive explained PATCH metadata updates; two already edited documents include the correction in their MINOR update.

## Why bounded complete captures

A timestamp-only delta can omit later changes to transactions finalized on an older day, other lineages not previously captured, and control facts that cannot be reconstructed from ledger events alone. The existing proof closes times strictly before H; an append-only incremental window would be [previous_safe_through,H), not (previous_safe_through,H]. This release preserves full scoped evidence rather than inventing an unverified change-journal design.

Captured rows/control inputs are persisted before releasing the gate; hashing, serialization and downloads occur afterward. A daily statement that cannot fit the qualified plan stays CLOSING, and an existing FINAL revision remains available during a pending correction. Known oversized investigative feed queries receive range-narrowing guidance. Monthly control artifacts assemble from pinned complete daily evidence outside the gate.

## Versions and evidence

The library version is **2.1.0**, rather than the review's suggested 2.0.1, because this batch adds normative operational and verification requirements under implementation/08. It does not change public wire schemas: reconciliation remains v2 and checkout/callbacks remain v1.

The live inventory stays at 160 documents/fixtures. Scripts are separately packaged companions. CHANGELOG lists every changed live file and version. VERIFICATION-RESULTS.json records the executed focused checks and negative regressions; the package hash inventory and ZIP are independently checked at packaging.

The supplied 2.0.0 manifest and ZIP were rechecked during this run. The original full 1.5.1 baseline comparison was not rerun. Runtime financial/concurrency/load tests, executable migration validation, provider certification, human release reviews and production deployment remain outstanding. Timing defaults are proposed engineering targets; per-tier row/byte limits require actual qualification.
