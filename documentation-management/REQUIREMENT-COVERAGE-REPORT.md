# Requirement coverage report — initial state

The source register already provides stable document, section and unit IDs; use the [registry pointer](REQUIREMENT-REGISTRY.json) rather than copying or replacing it. The pinned planning counts are:

| Inventory | Count | Interpretation |
| --- | ---: | --- |
| Canonical documents | 160 | Source manifest entries |
| Source sections | 2,700 | Existing section allocations |
| Source units | 12,418 | Includes unclassified/audit/explanatory text; not verified individual requirements |
| Work packages | 227 | Engineering and UI substages |
| Acceptance scenarios | 1,244 | Existing test IDs; not evidence that they ran |

Structural preservation and full semantic coverage are different. No coverage percentage or acceptance is asserted. The initial Git inventory and manifest count are observed; the larger counts come from the adopted LIBRARY-COUNTS.json and remain to be independently executed and reconciled. The source generator explicitly labels unit mappings SOURCE_REVIEW_REQUIRED. Each task must document source applicability, implementation and test evidence in existing delivery records. Unresolved allocation, conflicting rules, unrun checks and deferred integration gates remain visible and block applicable acceptance.

Run `python3 documentation-management/tools/verify_coverage.py` for the actual structural result. Do not overwrite this historical baseline with a fabricated PASS. Preserve actual results in the existing review/evidence workflow and update only derived current context after supervisor reconciliation.
