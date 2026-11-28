# S1A-REQ-018 — narrow PHPStan cache repair retest

Retest S1B-E006-016-F01. Immutable151-input manifest SHA256 a6f6e6fa5771eda039b0be46322b855e5fee2c8e11b99f57a1bc85050f5e14cb is a three-file application overlay on REQ016 manifest6f72e58db56132f2f2da33b0ade4b2958faa7c6ee1d4a884be9a6704fcc3b480. Only tooling/ci/run_foundation.py, test_run_foundation.py and README.md change. Source phpstan.neon and every other app input remain unchanged.

The snapshot excludes only the configured application-root .phpstan-cache generated directory; a same-named nested source path and actual phpstan.neon/source edits still count.13 tests pass. Actual PHPStan2.2.13 cold and warm runs against one harmless class and unchanged config each exit0 with no source drift; a real config-mutation control correctly fails the aggregate while PHPStan still exits0. The other nine lanes are synthetic, explicitly labeled. All raw runs/driver/runtime hashes and A17 stage/child/continuity records are included. Prior r16 failure is retained.

Please rerun your original cold-cache counterexample, warm-cache and genuine source/config mutation controls. No unchanged full-app, PostgreSQL or source-candidate suite repetition is necessary. All actual empty-migration, blocked security/database/hosted gates and partial E0.06 coverage remain unchanged; no synthetic success grants stage acceptance.
