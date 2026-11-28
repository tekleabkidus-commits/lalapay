# Debt-workbench field and action overlay

All46 existing field identities and19 action identities in six inventory concepts have source annotations. This is not a generated wire schema, effective permission map or full-workbench acceptance. Original inventory records remain included verbatim as JSON values and their source file stays byte-exact.

Two contract details remain explicit: opening a proposal has no mutation route, and policy collection/configuration read is distinct from policy metadata in a permitted case read. No inferred binding closes either gap.

## UIINV-BO-051 — Debt Write-offs list

| Field | Presentation | Source constraint |
| --- | --- | --- |
| original obligation/entry | READ_ONLY | Preserve original linkage/history; public resource reference is navigation only, never authorization. |
| agent | READ_ONLY | No cross-tenant or unauthorized-to-know detail; exact summary DTO remains open. |
| original amount | READ_ONLY | Exact server decimal/currency display; never overwrite original or infer recovered amount. |
| full remaining amount | READ_ONLY | No partial support; source equality to immutable obligation amount is enforced by server, not frontend arithmetic. |
| age | READ_ONLY | Use authoritative age; no invented timer, threshold, client-derived eligibility or ageing-alert suppression. |
| recovery efforts | READ_ONLY | Past notes/evidence remain immutable; appending new evidence is a separately authorized action. |
| immutable evidence | PROTECTED_READ | Case read does not grant file read/preview; actual E2 Files contract and sandboxed rendering required. No client scan/digest attestation. |
| policy version | READ_ONLY | Display source-required policy version; policy payload/hash and concurrency plumbing remain private. Retired history is retained. |
| loss bearer | READ_ONLY | Selecting or displaying a party never establishes its consent/liability. |
| maker/checker | READ_ONLY | Two distinct eligible people, not two role names; exact display identity fields remain unratified. |
| timeline | READ_ONLY | Append facts without rewriting original entries or treating a generic case event as a balance change. |
| state | READ_ONLY | Do not collapse APPROVED into EXECUTED or WRITTEN_OFF into recovered; preserve terminal reasons. |

| Action | Source authority | Authoritative outcome |
| --- | --- | --- |
| debt read | debt_writeoffs.view; masked evidence authorized separately | Current case/history projection only; no mutation. |
| open debt proposal | OPEN_AFFORDANCE_MAPPING: frontend proposal owner is debt_writeoffs.propose; exact allowed-action projection remains unratified | Only local form/navigation state; create is a separate source command. |

## UIINV-BO-052 — Debt case / approval / retry

| Field | Presentation | Source constraint |
| --- | --- | --- |
| full remaining amount NO_PARTIAL | READ_ONLY | Create does not accept client-overwritten amount/currency/original linkage; no partial amount control. |
| original source | READ_ONLY | Preserve immutable source, tenant and currency identity; public links require current scope. |
| recovery efforts/evidence | APPEND_DRAFT_AND_IMMUTABLE_HISTORY | Creation/notes require current propose/MFA scope; post-seal notes never change approved payload or substitute for current clean evidence. |
| reason | DRAFT_BEFORE_SEAL | Seal the submitted reason; changing a material approved fact requires withdrawal/rejection and new proposal. Exact validation vocabulary remains open. |
| policy/loss bearer | SELECT_FROM_CURRENT_AUTHORIZED_POLICY | Read current policy and authority evidence; missing/retired/unconsented policy refuses dependent creation/execution, with existing-case visibility retained. |
| sealed payload PRIVATE | PRIVATE_COMMAND_METADATA_NOT_RENDERED | Not an editable or visible field. API client carries exact current version/hash machinery; safe consequence summary restates amount/target and source-required public policy version only. |
| checker | READ_ONLY | No self-approval or third-person requirement. UI selection never grants eligibility; backend checks both approvers at execution. |
| execution state | READ_ONLY | APPROVED is not success. POSTED recovery winner yields SUPERSEDED case; EXECUTED write-off creates no float/risk-release effect. |

| Action | Source authority | Authoritative outcome |
| --- | --- | --- |
| debt create | debt_writeoffs.propose + source-required MFA | 201 OPEN case, not approval or write-off. |
| debt notes | debt_writeoffs.propose with source MFA/current role scope | Append immutable note/evidence only; no financial effect. |
| debt submit | debt_writeoffs.propose + debt_writeoffs.approve as first approver; MFA | 202 pending approval; no execution or float change. |
| debt withdraw | Own proposer OR debt_writeoffs.approve, within permitted unexecuted state and current scope | WITHDRAWN with history/obligation unchanged; never withdraw EXECUTED history. |
| debt execute | debt_writeoffs.approve + fresh MFA and existing exact approved hash | EXECUTED/WRITTEN_OFF only from server; POSTED recovery winner means SUPERSEDED, not write-off success. No float/risk release. |
| approval approve | Exact bound subject dangerous permission; distinct checker + MFA | Bound command executes in same transaction with settled approval; render returned resource, not optimistic success. |
| approval reject | Exact subject permission and permitted actor/state; reason per owner | Closed approval and atomically settled subject per owner; original history retained. |

## UIINV-BO-053 — Debt policies

| Field | Presentation | Source constraint |
| --- | --- | --- |
| immutable policy version | READ_ONLY_OR_NEW_VERSION_PROPOSAL | Never edit or erase an activated/retired historical version; a new proposal/retirement has its own exact-version independent approval. |
| loss-bearing party | DRAFT_IN_NEW_POLICY_PROPOSAL | Source TENANT/LALAPAY/OTHER classification and party reference are policy concepts, not ratified wire fields. Another party liability requires its authorized consent; LalaPay needs SaaS review. |
| authority evidence | PROTECTED_DRAFT_AND_READ | No tenant checkbox alone creates liability. Persisted evidence/history remains immutable and separately Files-authorized. |
| enablement | DRAFT_IN_NEW_POLICY_PROPOSAL | Both default false; independently approved effective policy required. Partial collections remain constrained false; this is not a new feature-catalog key. |
| distinct holders | READ_ONLY_AUTHORITY_PROJECTION | Two different people with current policy permission/MFA; no inferred grants, role promotion or self-approval. |

| Action | Source authority | Authoritative outcome |
| --- | --- | --- |
| debt policy read | Catalog policy collection uses policy.manage; case policy metadata can be visible through debt_writeoffs.view; exact read binding remains qualified | Permitted immutable policy/version metadata only. |
| debt policy create | debt_writeoffs.policy.manage + source MFA | Policy proposal only; no effective write-off/recovery enablement until independent approval. |
| debt policy submit | debt_writeoffs.policy.manage + MFA; mandatory distinct eligible second holder | Pending approval, then effective policy only from authoritative independent result. |
| debt policy retire | debt_writeoffs.policy.manage + MFA; mandatory distinct approval | 202 retirement approval, no history deletion; dependent old-policy execution must recheck/refuse as appropriate. |

## UIINV-BO-054 — Evaluate outstanding obligations

| Field | Presentation | Source constraint |
| --- | --- | --- |
| agent ref | AUTHORIZED_TARGET_INPUT | No obligation selector or arbitrary amount. Current ledger.reverse+MFA and exact ownership still required. |
| operation ref | INTENT_BOUND_REFERENCE | Fresh staff intent gets a fresh operation_reference; unchanged retry returns same receipt including NO_OP. Do not present an arbitrary editable replacement for uncertainty. |
| reason | DRAFT_BEFORE_INTENT | Bind reason to actor/account/canonical intent; changed input cannot reuse existing operation_reference. |
| outcome | READ_ONLY | Neither outcome creates a credit or unfreezes the agent; a prior NO_OP is still a permanent retry result. |
| posted items | READ_ONLY | Only authorized public obligation/ledger references and full decimal-string amounts; no frontend FIFO selection, partial arithmetic or synthetic top-up. |
| stopped obligation ref | READ_ONLY | Source explicitly permits null when no unpaid obligation remains. Public ref/nullable source concept does not ratify a generated DTO or permit arbitrary obligation selection. |
| AVAILABLE before/after | READ_ONLY | Render exact supplied amounts/currency; never calculate a client balance delta or infer risk-release eligibility. |
| currency | READ_ONLY | Keep server amount/currency pairing; no conversion, mixed-currency sum or reformatted submission. |
| executed time | READ_ONLY | Show source-owned receipt time; retries do not replace it with browser time. Timezone/format DTO details remain open. |

| Action | Source authority | Authoritative outcome |
| --- | --- | --- |
| evaluate obligations | ledger.reverse + MFA; not implied by debt permissions | Permanent POSTED or NO_OP receipt, ordered posted items/stopped reference/before-after values. No synthetic credit or auto-unfreeze. |

## UIINV-BO-055 — External recovery proposal / review

| Field | Presentation | Source constraint |
| --- | --- | --- |
| full external receipt amount | DRAFT_SUBJECT_TO_FULL_EQUALITY | Server must verify equality to full write-off amount; partial collection is observation/escalation only. No frontend recovery calculation or float credit. |
| evidence | PROTECTED_DRAFT_AND_READ | Clean evidence hashes, actual receipt date, recipient party/type/reference and external reference/scope must be sealed as source requires; exact wire fields remain open. A promise/slip is not proof of receipt. |
| separate approved recovery policy | SELECT_FROM_CURRENT_AUTHORIZED_POLICY | Write-off approval alone does not enable receipt recording; consented policy must explicitly permit full external recovery. |
| reason | DRAFT_BEFORE_SEAL | Seal reason with full receipt tuple; no material edits after submission and no original receipt edits after recording. |
| maker/checker | READ_ONLY | Two distinct approvers and MFA required for recording; do not misapply this as a new dual requirement on a later dispute annotation. |
| receipt state | READ_ONLY | Recorded receipt remains separate from WRITTEN_OFF obligation and live verification. No new receipt/reopening/float effect from a state badge. |

| Action | Source authority | Authoritative outcome |
| --- | --- | --- |
| recovery create | debt_writeoffs.record_recovery + MFA and separate approved full-recovery policy | OPEN full receipt proposal, no ledger/float/reopening. |
| recovery submit | debt_writeoffs.record_recovery + MFA; two distinct eligible approvers | Approval pending/approved remains separate from RECORDED; actual recording from owner result only. |
| recovery withdraw | Own proposer OR debt_writeoffs.record_recovery, current permitted unrecorded state | Settled unrecorded proposal/approval, no money effect. |
| recovery execute | debt_writeoffs.record_recovery + fresh MFA + existing exact approved hash | One RECORDED external evidence record; obligation remains WRITTEN_OFF; no float/ledger/reversal/reopening. |

## UIINV-BO-056 — Recovery receipt / mark disputed

| Field | Presentation | Source constraint |
| --- | --- | --- |
| original RECORDED receipt | READ_ONLY_IMMUTABLE | No editing/deleting/replacement/second receipt; external cash return is outside this workflow. |
| live verification badge | READ_ONLY | DISPUTED leaves original receipt RECORDED and excludes its amount from verified totals. Never infer restoration from local dismissal or notes. |
| immutable dispute evidence | PROTECTED_APPEND_AND_READ | Current record_recovery/MFA/version required; preserve immutable prior receipt and dispute evidence with separate Files scope. |
| reason | DRAFT_FOR_NEW_DISPUTE_INTENT | Reason/evidence attach a new immutable dispute fact; they do not edit the original receipt. Bound to Idempotency-Key and current projection CAS. |
| current version | PRIVATE_COMMAND_METADATA_NOT_RENDERED | Read current cache version at submit and carry privately in API DTO;409 refresh requires reconfirmation, not auto-resubmit. |
| verified totals | READ_ONLY | Exclude disputed receipt only through authoritative projection; no client arithmetic, optimistic totals or rewriting published artifacts. |

| Action | Source authority | Authoritative outcome |
| --- | --- | --- |
| recovery dispute | debt_writeoffs.record_recovery + fresh MFA + current receipt/projection version; no NEW dual approval | Immutable dispute fact; original receipt remains RECORDED, live verification DISPUTED, excluded from verified totals. No replacement/restore/resolve action. |

## Verification and limits

Exact source/identity checks cover81 newly read contexts plus222 inherited contexts,303 unique identities. All original field/action objects and raw compound routes/permissions are retained. Source-only structural joins do not prove semantic correctness or a backend contract. ERROR-GUIDANCE preserves seven catalog rows; CONTRACT-GAPS retains current authority, API/Files/policy/privacy and runtime gaps.

No frontend/dependency/runtime changes or software tests for these annotations. Current036 software and037 journeys are unchanged. Original source2.1.0/adopted1.0.1/82814720861/967195124/SEM004 and all real integration/AT/device/U0 gates remain.
