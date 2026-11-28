# Authoring, live records and verification

This kit uses Python's standard library. It includes a byte-preserved copy of implementation playbook 1.0.1, structured stage review lenses, and a renderer for prompts, context checklists and initial handoffs. The build does not require Claude, Codex APIs, credentials or network access.

From the extracted kit root:

```powershell
python authoring/build_kit.py
python authoring/check_live_preservation.py
python authoring/validate_kit.py
python authoring/package_kit.py
```

`build_kit.py` regenerates static prompts/checklists and seeds a live record only when it does not already exist. `check_live_preservation.py` hashes all existing live records, runs a complete rebuild and checks that each remains unchanged. `validate_kit.py` checks inventories, exact task/scenario/screen retention, source identity, context files, local links and preservation evidence. None of these commands validates application behavior or the truth of progress claims.

`package_kit.py` reruns structural validation, creates a complete file/hash inventory and ZIP, compares every ZIP member with its source bytes, and writes a checksum plus verification summary to a sibling outputs directory. Use `--output-dir` for another explicitly selected directory outside this kit. Existing same-name output artifacts are replaced; preserve dated snapshots before publishing a later live-progress edition.

## Controlled editing

Edit the stage-specific review lenses in the two JSON files for review guidance, the builder for generated structure, and the shared root contract/workflow for common operating rules. Review suggestions that alter product requirements against the source authority first. The included playbook is pinned reference material; do not run its authoring scripts or edit its baseline as a way to make this kit's checks pass.

Live SESSION-HANDOFF.md files and the continuity/findings/decision registers are deliberately outside regeneration. Edit those records through the actual working session and retain evidence/history. When a scope or source definition changes, explicitly migrate affected live rows, IDs, dependencies and stale evidence; a preserved file is not automatically up to date.

The builder's first-install options `--playbook-source` and `--lenses-dir` were used to assemble this release from local documentation. An extracted complete kit already has all static inputs, so they are not needed for ordinary regeneration. Keep the pinned reference identity intact and create a reviewed new kit version for source-baseline changes.
