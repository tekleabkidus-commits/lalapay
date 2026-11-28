# U0 source coverage and inventory verification

This is a structural source/identity report. It is not a semantic approval, application test result or stage acceptance.

Generated UTC: 2026-09-09T01:24:55.381919+00:00. Python 3.14.3.

Executed command: `python delivery/ui/U00/U0.01/verify-inventories.py`. Working directory: `C:\Users\Kidus\Documents\ChatGPT\Lapay`.

Structural result: **PASS**. Frontend content allocation: **ALL_CONTENT_ROWS_HAVE_CITATIONS; SEMANTIC_REVIEW_PENDING**. Independent semantic review: **PENDING**. Product/browser/integration tests: **NOT_RUN**.

## Exact inputs and outputs

The input manifest in inventory-validation.json hashes this verifier, each loaded inventory, accepted register/reading-list inputs and all source files inspected. source-coverage.csv has one row per assigned U0 source unit. Its SHA256 is `266bf1f1295402f79753d1ece0c93528e5900335585a8b1504bf497ba6449e05`.

| Inventory | Screens | Fields | Actions | Obligations | Gaps |
|---|---:|---:|---:|---:|---:|
| delivery/ui/U00/U0.01/inventory-agent-backoffice.json | 102 | 628 | 242 | 99 | 102 |
| delivery/ui/U00/U0.01/inventory-admin-checkout.json | 70 | 313 | 87 | 81 | 22 |

Prior runs are preserved in the JSON with their exact command, inventory hashes, missing inputs, issues and prior-report digest:

| UTC | Command | Structural / frontend allocation |
|---|---|---|
| 2026-09-08T22:06:10.921595+00:00 | python delivery/ui/U00/U0.01/verify-inventories.py --allow-incomplete | INPUT_INCOMPLETE / INCOMPLETE |
| 2026-09-08T22:09:26.594541+00:00 | python delivery/ui/U00/U0.01/verify-inventories.py --allow-incomplete | INPUT_INCOMPLETE / INCOMPLETE |
| 2026-09-08T22:17:36.513190+00:00 | python delivery/ui/U00/U0.01/verify-inventories.py | PASS / INCOMPLETE |
| 2026-09-09T01:24:07.641986+00:00 | python delivery/ui/U00/U0.01/verify-inventories.py | PASS / INCOMPLETE |

## Assigned source-unit disposition

967 units are selected from 225 reading-list sections across 18 documents. The reading-list selection and U0 candidate/primary-stage selection differ; see explicit allocation issues.

All original primary stages, work-package candidates, unclassified status, section mapping basis and evidence columns are preserved. Proposed U0 owners only route future review; they do not amend accepted planning records.

| Structural disposition | Units |
|---|---:|
| REFERENCE_ONLY_STRUCTURAL_MARKUP | 271 |
| UNALLOCATED_SEMANTIC_GAP | 584 |
| CITATION_LINKED_SEMANTIC_REVIEW_REQUIRED | 112 |

A full source-range link only identifies an inventory citation. The CSV separately shows overlap, full-unit range links and narrow field/action references, plus missing content lines. None becomes a semantic PASS. Nonfunctional markup is narrowly classified as front matter, headings, separators, code fences and table column headers; prose, catalog rows and flow content still require allocation and review.

## Frontend row and release-addendum check

| Source | Content rows | With a citation | Unallocated lines | Broad-range-only lines |
|---|---:|---:|---|---|
| frontend/02 | 53 | 53 | none | none |
| frontend/03 | 46 | 46 | none | none |
| frontend/04 | 27 | 27 | none | none |
| frontend/05 | 32 | 32 | none | none |

inventory-validation.json preserves every nonblank frontend row, including exact source text and classification. Release addenda are part of this same denominator; no heading-based whitelist drops them. Broad range overlap is identified explicitly and still needs S2B semantic review.

## Remaining ownership and evidence

SOURCE-UNITS document-source allocations are fallback review queues. Fields/actions/states, exact permissions/DTOs and actual implementation/test evidence must be linked by the proposed owning substage before acceptance. Missing allocations have U0ALLOC-<unit_id>; citation-linked but unreviewed obligations have U0SEM-<unit_id>.

Supplemental owner documents cited by the inventories but absent from U0's assigned source-document set are listed in the JSON with their original owner and a proposed consumer-allocation review. These remain explicit gaps; no source-document fallback is silently promoted to verified coverage.

| Supplemental source owner | Proposed next disposition |
|---|---|
| api/03 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E15 |
| api/04 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E6 |
| api/05 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E2 |
| api/06 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E9 |
| backend/07 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E1 |
| domains/11 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E7 |
| domains/18 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E9 |
| domains/19 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E5 |
| domains/20 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E14 |
| domains/27 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E7 |
| domains/28 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E1 |
| security/07 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E9 |
| security/13 | U0.01 source-consumer allocation review; detailed owner work remains at original stage; original E2 |

## Check results and issues

| Check | Result |
|---|---|
| input JSON/schema, identifiers, gap links, known SC references, declared source hashes and source citation bounds | PASS |
| U0 reading-list versus candidate-work-package unit set | DIFFERENT_ALLOCATION_REVIEW_REQUIRED |
| U0 source document and all assigned unit text/hash identity | PASS |
| frontend/02-05 content-row citation allocation | ALL_CONTENT_ROWS_HAVE_CITATIONS; SEMANTIC_REVIEW_PENDING |
| semantic field/action/role/state completeness | NOT_ASSESSED |
| browser/keyboard/screen-reader/backend/provider integration | NOT_RUN |

Open issues:
- ALLOCATION_GAP READING_VS_WORK_ALLOCATION_DIFFERENCE: {"onlyReading": ["SRC002-U0001", "SRC002-U0002", "SRC002-U0003", "SRC002-U0004", "SRC002-U0005", "SRC002-U0006", "SRC002-U0007", "SRC002-U0008", "SRC002-U0009", "SRC002-U0010", "SRC002-U0011", "SRC002-U0012", "SRC002-U0013", "SRC002-U0014", "SRC002-U0015", "SRC002-U0016", "SRC002-U0017", "SRC002-U0018", "SRC002-U0019", "SRC002-U0020", "SRC002-U0021", "SRC002-U0022", "SRC002-U0023", "SRC002-U0024", "SRC002-U0025", "SRC002-U0026", "SRC002-U0027", "SRC002-U0028", "SRC002-U0029", "SRC002-U0030", "SRC002-U0031", "SRC002-U0032", "SRC002-U0033", "SRC002-U0034", "SRC002-U0035", "SRC002-U0036", "SRC002-U0037", "SRC002-U0038", "SRC002-U0039", "SRC002-U0040", "SRC002-U0041", "SRC002-U0042", "SRC002-U0043", "SRC002-U0044", "SRC002-U0045", "SRC002-U0046", "SRC002-U0047", "SRC002-U0048", "SRC002-U0049", "SRC002-U0050", "SRC002-U0051", "SRC002-U0052", "SRC002-U0053", "SRC002-U0054", "SRC002-U0055", "SRC002-U0056", "SRC002-U0057", "SRC002-U0058", "SRC002-U0059", "SRC002-U0060", "SRC002-U0061", "SRC002-U0062", "SRC002-U0063", "SRC002-U0064", "SRC002-U0065", "SRC002-U0066", "SRC002-U0067", "SRC002-U0068", "SRC002-U0069", "SRC002-U0070", "SRC002-U0071", "SRC002-U0072", "SRC002-U0073", "SRC002-U0074", "SRC002-U0075", "SRC002-U0076", "SRC002-U0077", "SRC002-U0078", "SRC002-U0079", "SRC002-U0080", "SRC002-U0081", "SRC002-U0082", "SRC002-U0083", "SRC002-U0084", "SRC002-U0085", "SRC002-U0086", "SRC002-U0087", "SRC002-U0088", "SRC002-U0089", "SRC002-U0090", "SRC002-U0091", "SRC002-U0092", "SRC002-U0093", "SRC002-U0094", "SRC002-U0095", "SRC002-U0096", "SRC002-U0097", "SRC002-U0098", "SRC002-U0099", "SRC002-U0100", "SRC002-U0101", "SRC002-U0102", "SRC002-U0103", "SRC002-U0104", "SRC002-U0105", "SRC002-U0106", "SRC002-U0107", "SRC002-U0108", "SRC002-U0109", "SRC002-U0110", "SRC002-U0111", "SRC002-U0112", "SRC002-U0113", "SRC002-U0114", "SRC002-U0115", "SRC002-U0116", "SRC002-U0117", "SRC002-U0118", "SRC002-U0119", "SRC002-U0120", "SRC002-U0121", "SRC002-U0122", "SRC002-U0123", "SRC002-U0124", "SRC002-U0125", "SRC002-U0126", "SRC002-U0127", "SRC002-U0128", "SRC002-U0129", "SRC002-U0130", "SRC002-U0131", "SRC002-U0132", "SRC002-U0133", "SRC002-U0134", "SRC002-U0135", "SRC002-U0136", "SRC002-U0137", "SRC002-U0138", "SRC002-U0139", "SRC002-U0140", "SRC002-U0141", "SRC002-U0142", "SRC002-U0143", "SRC002-U0144", "SRC002-U0145", "SRC002-U0146", "SRC002-U0147", "SRC002-U0148", "SRC002-U0149", "SRC002-U0150", "SRC002-U0151", "SRC002-U0152", "SRC002-U0153", "SRC002-U0154", "SRC002-U0155", "SRC002-U0156", "SRC002-U0157", "SRC002-U0158", "SRC002-U0159", "SRC002-U0160", "SRC002-U0161", "SRC002-U0162", "SRC002-U0163", "SRC002-U0164", "SRC002-U0165", "SRC136-U0001", "SRC136-U0002", "SRC136-U0003", "SRC136-U0004", "SRC136-U0005", "SRC136-U0006", "SRC136-U0007", "SRC136-U0008", "SRC136-U0009", "SRC136-U0010", "SRC136-U0011", "SRC136-U0012", "SRC136-U0013", "SRC136-U0014", "SRC136-U0015", "SRC136-U0016", "SRC136-U0017", "SRC136-U0018", "SRC136-U0019", "SRC136-U0020", "SRC136-U0021", "SRC136-U0022", "SRC136-U0023", "SRC136-U0024", "SRC136-U0025", "SRC136-U0026", "SRC136-U0027", "SRC136-U0028", "SRC136-U0029", "SRC136-U0030"], "onlyWork": []}

Next action: freeze both input inventory hashes and these outputs in S2A's stable request; S2B reviews exact field/action/role/state semantics and fallback allocations. Rerun this verifier after any accepted inventory repair. Keep U0.01-AC01 semantic acceptance and AC02–05 functional/browser evidence open until actually reviewed/executed.
