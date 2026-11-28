# Review findings — Implementation Playbook 1.0.0 and Claude/Codex Stage Kit 1.0.0

**Reviewer:** Claude · **Date:** 2026-09-08 · **Mode:** read-only review of uploaded archives; no application repository inspected; no patches applied.
**Inputs:** `LalaPay-Implementation-Playbook-1_0_0.zip`, `LalaPay-Claude-Codex-Stage-Kit-1_0_0.zip`, their `.sha256` files and `-Verification.json` companions.

## 1. Mechanical verification — all PASS

| Check | Result |
| --- | --- |
| Archive SHA-256 vs supplied `.sha256` (both zips) | MATCH |
| Path-traversal entries | none |
| Playbook `PACKAGE-CONTENTS-SHA256.csv` (947 rows) vs extracted bytes | 0 mismatch · 0 missing · 0 unlisted files |
| Kit `PACKAGE-CONTENTS-SHA256.csv` (2,329 rows) vs extracted bytes | 0 mismatch · 0 missing · 0 unlisted files |
| Kit-embedded `playbook/` vs standalone playbook | byte-identical (`diff -rq`) |
| Frozen baseline 2.1.0 manifest (171 rows) vs extracted bytes | 0 mismatch · 0 missing |
| Shipped `authoring/validate_library.py` re-run on a clean copy | PASS, 14/14 checks; only the two timestamped result files change |
| Independent relative-link check over all authored `.md` (playbook + kit, excluding baseline) | 57,481 links · 0 broken |
| Named races R1–R58 in `NAMED-RACES.csv` vs baseline `qa/06` | verbatim match, including R54–R58 |
| Invariant-drift grep across 768 authored files (AVAILABLE guard, timeout≠FAILED, no cancel of PROCESSING, fraud≠SUSPENDED, no deposit redirect, no cancel after PAYOUT_CLAIMED, Redis≠truth, ledger-type count) | no contradictions; all hits are preserved source quotes or correctly-negated statements |

**Sampled gap-register claims confirmed against baseline text** (`governance/SOURCE-GAPS-AND-DECISIONS.md` is grounded, not invented):

- Protected reason count: `domains/11` line 46 says "five" while §7 (5) + R-005 addendum (1) + CHG-0005 addendum (2) = 8. Confirmed.
- Funding lock order: `domains/29` §5 (line 63) locks the account then re-reads the request; `backend/04` Flow 17 (line 574) mandates request at position 1 before account at position 2. Confirmed discrepancy.
- `max_reassignments` SaaS default 2 ⇒ at most 3 distinct assignees (`domains/10` line 103) — matches E7.04-AC04.

**Not verifiable in this session**

- The source ZIP `5b7430e6…` named in `BASELINE-IDENTITY.json` and `SESSION-CONTRACT.md` was not uploaded; I can confirm the extracted baseline is internally consistent with its own manifest, not that it came from that ZIP.
- Nothing about application behaviour — no application exists yet, as both verification companions state.

## 2. Findings

### F-001 · Material · Source allocation is document-level but presented as section/unit traceability

**Observed.** `registers/SOURCE-SECTIONS.csv` and `SOURCE-UNITS.csv` carry `mapping_basis = "document-source allocation; semantic review pending"` on all 2,700 sections and 12,418 units. Every section and unit of a document inherits one identical `candidate_work_packages` set. 160 of 160 documents show zero section-level variation.

**Root cause.** `authoring/build_library.py`, `generate_sources()`:

```python
tasks=[t['id'] for s in stages for t in s['substages'] if id in t['sources']]
allocated=tasks or [owner_stage['substages'][0]['id']]
```

`allocated` is computed once per document and stamped onto every section row and unit row. The source guides' intro line ("Allocation is at source-document level") is honest; `README.md` ("indexes 2700 source sections and 12418 source-text units … Source allocation is a review queue") and the verification counts are not wrong but invite a section-level reading the data does not support.

**Worst case.** The authoritative V4.4 spec — 420 sections, 3,174 units, 26 % of all units — has `primary_stage = E0`, `consumer_stages = E0;U3`, `candidate_work_packages = U3.05` on **every** section, because U3.05 (*Manual commission credit and commission history*) is the only substage whose catalog `sources` list names the spec (via UI-GAP-009). So "§12.2 Agent eligibility", "§23.1 Main Deposit Report rule" and "§37A.1 Highest-risk attack classes" all sit in the commission-UI review queue. 24 of 160 documents (9 NORMATIVE, e.g. `database/05` → E7.01 only, `backend/01` → E0.02 only, `api/10` → E14.04 only) collapse to a single substage the same way. `primary_stage = E0` holds 5,875 units (47 %).

**Why it matters.** The playbook tells implementers to "Map relevant source units to implementation and tests" and to track source review in `SOURCE-UNITS.csv`. For the spec that queue is unusable: an E7 session finds no spec §16 units; a U3.05 session inherits 3,174 units it cannot own. The register that is supposed to make "every sentence is reviewed" auditable cannot do so for the one document everything else derives from.

**Mitigation already present.** All 265 kit prompts list `00-README`, `ERRATA-V4.4` and the spec as global required reading, so sessions *reading prompts* do get the spec. The defect is confined to the registers and the source guides' "Consuming work packages" line — i.e. to traceability, not to instructions. Only 1 of 227 playbook substage READMEs lists the spec under "Governing source documents" (see F-004).

**Validator blind spot.** `source_section_unit_allocation_and_complete_text_retention` checks that every unit has *an* allocation and that text is retained; it does not check plausibility. A 420-section document routed to one UI substage passes.

**Recommended fix (builder-level, before live tracking starts).**

1. Add a section→work-package mapping table for at least the SPEC and NORMATIVE documents, keyed by section heading range (the spec's ~50 top-level § headings are a tractable first pass: §12 routing → E10, §16 withdrawals → E7, §24 float/ledger → E3, §37A security → E16, etc.). Sections without a table entry fall back to the document set, with `mapping_basis` distinguishing `section-level` from `document-level fallback`.
2. Add a validator check that flags any document with > N sections whose sections all share one single-substage queue, and reports the count of `document-level fallback` rows per NORMATIVE/SPEC doc.
3. Reword `README.md` "What the completeness checks establish" so the granularity claim matches the data until (1) lands.

Because a register rebuild resets planning state (as `authoring/README.md` and the kit README warn), this is cheapest now, while every register is still at its initial PLANNED / NOT_RUN values.

### F-002 · Medium · Substage prompts carry parent-stage material under "scope-specific" headings

**Observed.** In all 227 substage `CLAUDE-REVIEW-PROMPT.md` (and the matching Codex prompts), the sections *Stage-specific review focus*, *Failure probes that must be considered*, *Scope-specific repair boundaries* and *Required evidence and continuity emphasis* have exactly 38 distinct bodies across 227 files — i.e. one body per stage, identical for every sibling substage. Measured on `E7.04`: 34 % kit boilerplate, 19 % stage-level text, 47 % substage-specific.

**Why it matters.** The same prompt says "Work on **E7.04 — Assignment, start processing and redirect chains** only", then instructs the session to probe FROZEN_FOR_REVIEW exits, Flow 24 exception exclusivity and emergency mass-cancel fixtures — none of which E7.04 owns. A conscientious session will spend context and file findings outside its assignment, or worse, treat "Scope-specific repair boundaries" as its own boundaries when they are E7's.

**Recommended fix.** In the kit builder, either (a) retitle those four sections "Parent-stage … (apply only where it intersects this substage)", or (b) filter probes/focus items per substage by tagging each catalog probe with the substages it touches. (a) is a one-line renderer change; (b) is better but needs catalog edits.

### F-003 · Low · Counts are correct but overstate distinct content

- The 265 Codex prompts differ from the 265 Claude prompts by exactly three lines each (title, target name, one mode paragraph). Model-agnostic by design, but "codex_prompts: 265" in the verification companion reads as 265 additional artifacts.
- 204 of 1,244 acceptance scenarios are two UI templates stamped onto each of the 102 UI substages: `AC04` (loading/empty/error/not-found/permission/API-loss/stale coverage) and `AC05` (keyboard + screen reader at three widths). Distinct scenario texts: 1,042. Reasonable as a per-screen floor, but each could enumerate the substage's own screens (318 screen contracts exist), which would also make them individually evidence-able.

Suggest the verification companions and README state both facts plainly.

### F-004 · Low · Playbook substage READMEs almost never cite the spec as a governing source

Only 1 of 227 substage `README.md` files lists `spec/agent_payment_platform_authoritative_v4_4_Final` in its "Governing source documents" table. The kit compensates by injecting it into every prompt, but a playbook-only consumer (tracker import, a human reading the stage description) sees domain/API/QA owners and never the spec. Same catalog gap as F-001; fixing the catalog `sources` (or adding the spec/ERRATA/00-README as an always-present global row in the renderer) fixes both.

## 3. Observations (no action required)

- `SESSION-CONTRACT.md`, `REVIEW-AND-FIX-WORKFLOW.md` and the status-vocabulary discipline (Implementation / Presence / Test / Review / Acceptance / Enablement / UI maturity kept separate; "unknown ≠ absent"; "implemented ≠ enabled") are rigorous and consistent with the library's audit lineage. I would run under them without amendment.
- `governance/FINANCIAL-CONTRACT.md` correctly carries the 2.0.0/2.1.0 extensions (writer/capture admission, statement revisions, DEC-025 write-off with no ledger posting, DEC-026 transfers as atomic equal legs with Flow 25 correction, 12 ledger types, R54–R58) without regressing the V4.4 invariants.
- Dependency graph is plausible for the late financial extensions: E13 → {E8, E12}; E8 → E6; E13.03 (write-off) → E3; every U-stage → its paired E-stage.
- Kit live records (`CONTINUITY-REGISTER.md`, `FINDINGS-REGISTER.md`, `SUGGESTIONS-AND-DECISIONS.md`, all 265 `SESSION-HANDOFF.md`) start honestly at UNKNOWN / NOT_REVIEWED / NOT_RUN / NOT_ASSESSED.

## 4. Baseline delta since my last known state (for the record)

My last verified library state was 1.5.1 (CHG-0006). The frozen baseline here is 2.1.0: CHG-0007 (2.0.0, integrated six-item update, 120 changed files, `domains/30` write-off and `domains/31` parent/sub-agent transfers added, reconciliation v2, 12 ledger types, Flow 25) and CHG-0008 (2.1.0, independent-review follow-up: capture bounds, per-tier ceilings, 23 front-matter classification corrections, RW-003 metadata-only annotation). I have not reviewed those two releases themselves; nothing in this review should be read as a verdict on them.

## 5. Recommended next action

Decide F-001's fix path (section→work-package table + validator check + README wording) and F-002's (a) or (b). Both are builder changes followed by a regenerate + revalidate + repackage to Playbook 1.0.1 / Kit 1.0.1 — do them before any stage session writes to the live registers, since a rebuild afterwards would have to be merged rather than replaced. I can implement either in `authoring/` and produce the versioned zips with fresh manifests on your instruction.
