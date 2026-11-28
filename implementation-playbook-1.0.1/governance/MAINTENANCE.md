# Maintaining this planning library

## Editable and preserved areas

Edit structured catalogs in authoring for implementation/UI task details, and governance_content.py for shared project controls. Stage/substage descriptions and prompts are generated outputs. Preserve reference/baseline-2.1.0 byte-for-byte. Do not modify source hashes, historical manifests, reference approvals or source release versions to conceal drift.

The CSV files delivered here are initial planning registers, not live connected project management tools. Before recording real project progress, copy/import them into a governed tracking location. Rebuilding 1.0.1 preserves existing execution columns by stable ID and records changed definitions for explicit reconciliation. Newly introduced IDs alone receive initial status values. Keep live evidence in a separate versioned evidence repository or explicitly merged tracker export.

## Rebuild and validate

From the extracted package root, using Python with its standard library:

```powershell
python authoring/build_library.py
python authoring/validate_library.py
```

The checked-in JSON catalogs are the rendered planning inputs. build_operations_catalog.py and build_ui_catalog.py are authored catalog generators where provided; run one only after deliberately changing its inputs, then review its JSON diff. A changed catalog is not automatically a approved product requirement. The baseline source is already included, so rebuild does not require the original D: drive ZIP.

The original source documentation verifier has its own dependencies and instructions under reference/baseline-2.1.0/scripts. Running the playbook validator does not run that verifier or any application tests. Keep result categories separate.

## Change review

After each approved planning/source change, inspect unique IDs, prerequisites, all paired engineering/UI impacts, prompts, exact owner references, source coverage, test IDs, UI states and open gates. Run validator, inspect representative generated stage/substage/prompt files and archive the new version with a checksum. Do not remove tasks, tests or source units to make the validator green; repair the real discrepancy or record a justified source-owner disposition.

Validate actual application changes in their own repository with the work-package evidence contract. Library lint cannot certify a migration, financial operation, browser workflow, provider adapter or production release.
