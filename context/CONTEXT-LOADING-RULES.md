# Progressive context loading

## Load by need, not by directory
| Layer | Read | Scope |
| --- | --- | --- |
| 0 | AGENTS, START-HERE | Always; small. |
| 1 | CURRENT-STATE, ACTIVE-TASKS, relevant NEXT-ACTIONS | Always; read only applicable blockers. |
| 2 | Source pointer, stage/substage plan, relevant role instructions and current handoff | Assigned work only. |
| 3 | Normative source sections, actual code, adjacent contracts and tests | Search by requirement/module/file; line ranges before full files. |
| 4 | Latest independent review, exact checkpoint and failures | When validating or repairing. |
| 5 | Historical evidence, old kits, candidates | Only when resolving a specific discrepancy or when required by source/review. |

Suggested initial navigation budget: 8,000 tokens maximum, ideally 3,000–5,000; reserve the majority of available context for the task, code, tools and tests. No fixed context limit is assumed. The compact Markdown files are limited in characters by the checker as a rough size guard, not a tokenizer.

## Avoid context bloat
- Do not read every Markdown file, entire execution log, entire control record, dependency directory or evidence archive by default. Search for current stage IDs, latest checkpoint headings, exact finding IDs and source sections.
- Prefer `git status --short`, `git log -5 --oneline`, `git show`, `rg -n` or targeted GitHub file reads; do not dump recursive repository trees or giant tool responses into the conversation. Use tail/ranges for append-only records, and inspect earlier sections only when evidence requires it.
- Active docs are the frozen source plus adopted planning reference; older 1.0.0 packages, candidate documentation, historical work and the rejected demo are not routine inputs. The rejected demo must not be used as requirements at all.
- Keep output compact: cite paths, commit/snapshot IDs and evidence; don't repeat raw logs. Preserve full evidence in its existing records.
- If context is tight or the task changes, checkpoint first and start a fresh task/session or compact when supported. Do not depend on prior chat memory. Do not claim automatic compaction or thread access where unavailable.

## Freshness and ownership
The compact layer is derived. If evidence conflicts, normative sources and the supervisor's recorded disposition govern; flag the discrepancy rather than rewriting the past. The compact maintainer must review the affected actual records before updating source pointers or anchor SHAs. Run the checker before checkpoint and after integration. If a scope legitimately changes, update the active tasks, next actions, blockers, source pointers and current state together as applicable.

## Completeness has priority
Use the [dependency-aware retrieval rules](../documentation-management/CONTEXT-RETRIEVAL-RULES.md) and [completeness checklist](../documentation-management/CONTEXT-COMPLETENESS-CHECKLIST.md). No arbitrary budget can cut an applicable rule. Load direct and indirect dependencies, source exceptions and affected contracts; review unclassified/fallback mappings. Split work when necessary and preserve full traceability. Do not replace original source with summaries.
