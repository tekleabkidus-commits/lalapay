"""Record the reviewed migration and prepare package-local review evidence."""
from pathlib import Path
from datetime import datetime,timezone
import json
import shutil

ROOT=Path(__file__).resolve().parents[2]
PLAY=ROOT/'implementation-playbook-1.0.1'
KIT=ROOT/'claude-codex-stage-kit-1.0.1'
EVIDENCE=ROOT/'evidence/documentation-1.0.1'
now=datetime.now(timezone.utc).isoformat()

for dest in [PLAY/'validation-evidence',KIT/'execution-evidence/documentation-1.0.1']:
    dest.mkdir(parents=True,exist_ok=True)
    for name in ['baseline-verification.json','preservation-before-reconciliation.json']:
        shutil.copy2(EVIDENCE/name,dest/name)
    shutil.copytree(EVIDENCE/'commands',dest/'commands',dirs_exist_ok=True)
shutil.copytree(ROOT/'reviews',PLAY/'reviews',dirs_exist_ok=True)

review={
 'session':'DOCS-1.0.1-20260908','timestamp_utc':now,'agent':'Codex root; read-only source/preservation subagents',
 'findings_source':'reviews/claude/LalaPay-Playbook-and-StageKit-1.0.0-Review-Findings.md',
 'source_scope':'Frozen 2.1.0 unchanged; derived Playbook and Stage Kit corrections only',
 'results':{'F-001':'VERIFIED_FIXED for mapping mechanism, complete spec routing and selected normative mappings; unreviewed fallback is explicitly reported',
            'F-002':'IMPLEMENTED_PENDING_KIT_VALIDATION: intersection-only parent context',
            'F-003':'CLARIFIED: 1244 instances/1042 texts; 204 repeated UI floor instances; 265 paired scope templates',
            'F-004':'VERIFIED_FIXED: global source authorities on 265 Playbook descriptions and prompts'},
 'mapping_audit':{'explicit_rules':483,'mapped_documents':10,'spec_sections':420,'spec_units':3174,
                  'spec_task_queues':314,'normative_spec_section_level':515,'normative_spec_fallback':1752,
                  'independent_codex_check':'All 368 explicit specification rules, 52 inherited headings, 3174 units and 38 destination reading lists checked; no mismatch found. This is Codex subagent review, not Claude re-review or owner acceptance.'},
 'correction_regressions':'8 passed; command logs retained including earlier failures/warnings',
 'prior_failures':[{'check':'authoring syntax','outcome':'FAILED initially on an unescaped prose apostrophe; fixed and syntax retested'},
                   {'check':'PowerShell edit command','outcome':'FAILED before Python execution due quoting; intended edit applied through apply_patch and syntax retested'},
                   {'check':'initial correction tests','outcome':'7 passed with an unclosed-file ResourceWarning; files now closed and 8 tests pass without warning'},
                   {'check':'initial Playbook validation','outcome':'FAILED: 38 stage kickoff prompts lacked direct global source references; fixed in generator; subsequent 15 checks passed'}],
 'preservation':'Original 1.0.0 roots/archives, 2.1.0 source, old E0 evidence and review inputs byte-unchanged. 268 kit live files transferred exactly; all ten CSV stable-ID sets and live fields retained; 12418 source units unchanged.',
 'unrun':'No current Claude re-review, owner acceptance, E0 application tests, deployment or provider operations supplied/performed at this documentation checkpoint. Actual prior-release 2.0.0 comparison NOT_RUN.'}
for path in [EVIDENCE/'correction-review.json',PLAY/'validation-evidence/correction-review.json',KIT/'execution-evidence/documentation-1.0.1/correction-review.json']:
    path.write_text(json.dumps(review,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def append_once(path,text,marker):
    content=path.read_text(encoding='utf-8')
    if marker not in content:
        path.write_text(content.rstrip()+'\n\n'+text.strip()+'\n',encoding='utf-8')

history=f'''## DOCS-1.0.1-20260908 — current documentation checkpoint

Recorded {now}; Codex root owns this new 1.0.1 live record. All preceding 1.0.0 history was copied intact and preserved. Original directories and archives remain unchanged. The active kit is C:/Users/Kidus/Documents/ChatGPT/Lapay/claude-codex-stage-kit-1.0.1; the active planning reference is implementation-playbook-1.0.1. Repository remains main with no HEAD; exact dirty-file identities are in package manifests and execution-evidence/documentation-1.0.1 command records. The guide task supplied only the review attachment and retains no implementation ownership.

Claude F-001/F-002/F-004 were checked against source contents and corrected in versioned generators; F-003 reuse is clarified. Spec section 24 is Commission, 12 Deposit Flow, 17 Routing Engine, 8 Agent Digital Float. There are 483 explicit mapping rules across ten documents; all 420 spec sections are mapped with 314 distinct queues. Other documents retain explicit unreviewed fallbacks (1,752 NORMATIVE/SPEC sections); this is not complete semantic coverage. All old source-unit/task/test IDs, execution classifications/status/evidence and 268 handoffs/registers were retained. Definition changes and any needed evidence revalidation are recorded in the Playbook register, without resetting prior history.

Verified at this checkpoint: baseline current integrity/fixture/approval checks PASS_WITH_SKIPS (prior-release comparison absent); all 23 frozen verifier regressions pass; 8 correction regressions pass; 15 Playbook checks pass; original source/history/archives unchanged. Stage Kit final packaging/validation follows this checkpoint. These are documentary results. E0 application remains confirmed missing in the approved application/ directory at this checkpoint. No current Claude application review supplied, no application/runtime/financial/deployment acceptance claimed. The historical RW001–005 review and newly supplied F001–004 review cover documents only.

Exact next action: finalize standalone 1.0.1 package, copy its finalized bytes into the Stage Kit, run current live-record preservation and kit validation/package verification, then resume E0.01 in application/ with CI baseline pinning, exact acceptance probes and evidence rules. Proceed to E0.02 only after that package's readiness evidence is recorded. No deployment/live operation authorized.

Evidence packet: execution-evidence/documentation-1.0.1/; review input: reviews/claude/LalaPay-Playbook-and-StageKit-1.0.0-Review-Findings.md. All earlier failures and unrun limits are retained. Active writer remains Codex root in this dedicated E0 task; no background commands running at this checkpoint.
'''
for path in [KIT/'CONTINUITY-REGISTER.md',KIT/'engineering/E00/SESSION-HANDOFF.md',KIT/'engineering/E00/E0.01/SESSION-HANDOFF.md']:
    append_once(path,history,'## DOCS-1.0.1-20260908')

findings='''## DOCS-1.0.1-20260908 — supplied Claude findings

The initial empty register above is retained as history. Review input is [Claude's report](reviews/claude/LalaPay-Playbook-and-StageKit-1.0.0-Review-Findings.md). Codex validated findings against the frozen baseline and actual generator behavior; this is not a new Claude approval. Source release 2.1.0 is unchanged.

| ID | Classification | Correction and evidence | Current disposition |
| --- | --- | --- | --- |
| F-001 | Confirmed derived traceability defect | section-work-packages.json, section_mapping.py, per-section/unit maps and destination reading queues; 8 correction tests and 15 Playbook checks; source subagent reviewed 420 spec sections and 3174 units | VERIFIED_FIXED for mechanism and explicit coverage; 1752 normative/spec fallback sections remain visibly unreviewed, not accepted |
| F-002 | Confirmed prompt scope ambiguity | Four parent-stage headings now explicitly limited to intersection with selected substage; its own boundary controls work | APPLIED_PENDING_FINAL_KIT_VALIDATION |
| F-003 | Documentation clarity | 1244 instances/1042 texts, two UI templates/204 instances; 265 shared scope templates with two role variants. Separate evidence for each scope/screen retained | CLARIFIED_AND_VERIFIED by measured catalogs |
| F-004 | Confirmed source-visibility defect | All 265 Playbook descriptions and 265 prompts cite the index, specification and errata separately from mapped ownership | VERIFIED_FIXED; 15-check validation |

Review corrections: the old unit CSV had no mapping_basis column; it now has one. Claude's suggested §24 float mapping was rejected: actual §24 is Commission. Neither source authority nor owner approval was changed. Logs, initial failures and retests are in [correction evidence](execution-evidence/documentation-1.0.1/correction-review.json). No application or stage acceptance is inferred.
'''
append_once(KIT/'FINDINGS-REGISTER.md',findings,'## DOCS-1.0.1-20260908')
decisions='''## DOCS-1.0.1-20260908 — implementation choices

| ID | Choice / authority | Tradeoff and disposition |
| --- | --- | --- |
| DOCS-1.0.1-D01 | User explicitly requested the 1.0.1 corrections; Codex chose explicit heading maps plus visible fallbacks | Honest bounded semantic review; no inferred complete coverage; source owners unchanged |
| DOCS-1.0.1-D02 | F002 option (a): label parent-stage context as intersection-only | Preserves all shared controls without pretending each probe belongs to every child; per-probe tagging can be considered later |
| DOCS-1.0.1-D03 | Stable-ID merge of execution columns, preserve custom fields and classifications; fail on orphaned IDs | More careful than resetting registers; changed definitions retain evidence and request revalidation |
| DOCS-1.0.1-D04 | New 1.0.1 directories and archives; previous 1.0.0 assets remain immutable snapshots | Latest live E0 work moves to the 1.0.1 kit. Do not resume from an old packaged handoff over newer work |

These are source-consistent tooling choices, not business-policy decisions, provider capability decisions or stage acceptance. Existing source gaps, DEC025–027 and platform VERIFY items remain unresolved at their owner gates.
'''
append_once(KIT/'SUGGESTIONS-AND-DECISIONS.md',decisions,'## DOCS-1.0.1-20260908')
shutil.copy2(PLAY/'RELEASE-NOTES.md',KIT/'RELEASE-NOTES.md')
print('Recorded correction rationale and preserved migration history; kit final validation pending.')
