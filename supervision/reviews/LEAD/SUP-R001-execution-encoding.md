# SUP-R001 — execution-record text encoding

Observed 2026-09-08 21:53 UTC supervision cycle. Severity P3; confirmed documentation readability defect. Scope: E0/E0.02, S1A-REQ-003. This is not an application behavior or frozen-source defect.

Expected: DOCUMENTATION-POLICY.md's source references, stable item ranges and change history remain readable UTF-8 text. Observed: the new E0.02-CHG-A02 entry contains mojibake in its heading, section signs and DEL/AC ranges. Examples include `â€”`, `Â§` and `â€“`. The prior history and actual numeric source references are still present.

Affected live paths: delivery/engineering/E00/EXECUTION.md lines 73/75/77 and E0.02/EXECUTION.md lines 85/87/89. The same text is present in their immutable S1A-REQ-003 snapshot copies. Snapshot manifest SHA-256: 18ce1690c58799bcd87871f44471d38ef71e1bf65132d5f11007909f2fd6d835.

Actual reproduction: read-only `rg -n 'â|Â'` against both live execution documents and both snapshot copies. The six lines are returned in each set. No application test, generator or live file mutation was performed by this review.

Required repair: S1A corrects the text encoding in the affected live documentation and the writer/source that introduced it, records the repair and supplies a new immutable correction identity. Keep REQ-002/REQ-003 and historical raw evidence unchanged. Verify the resulting UTF-8 characters/source/item references directly; no unchanged application suite needs to rerun for a text-only repair.

S1B should include this documentation finding in the application checkpoint's review index and independently verify the small correction. Current disposition: OPEN, sent to S1A and S1B; no application or stage acceptance implication.

## Closure under SUP-007

S1A-REQ-005 supplies the exact corrected documentation/writer snapshot. S1B-DOC-005 independently executed the actual writer with an explicit UTF-8 read and a negative default-encoding mutation, confirmed the corrected characters and preserved prior history. The lead verified all 15 snapshot identities and accepts closure of SUP-R001 within this documentation scope. Original findings and snapshots remain intact. No application test or full-stage acceptance is granted by this closure.
