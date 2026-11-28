from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAY = ROOT / 'implementation-playbook-1.0.1'
KIT = ROOT / 'claude-codex-stage-kit-1.0.1'

def edit(path, old, new):
    text = path.read_text(encoding='utf-8')
    if old not in text:
        raise ValueError(f'Missing replacement in {path}: {old[:100]}')
    path.write_text(text.replace(old, new), encoding='utf-8')

for folder in [PLAY, KIT]:
    for path in (folder / 'authoring').glob('*.py'):
        text = path.read_text(encoding='utf-8')
        if '1.0.0' in text:
            path.write_text(text.replace('1.0.0', '1.0.1'), encoding='utf-8')

p = PLAY / 'authoring/build_library.py'
edit(p, "DATE='2026-09-07'", "DATE='2026-09-08'")
edit(p, "import zipfile", "import zipfile\nfrom live_registers import write_register\nfrom section_mapping import global_sources, map_sections, mapping_diagnostics, scenario_counts")
edit(p, "    with (REG/name).open('w',encoding='utf-8-sig',newline='') as f:\n        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore'); w.writeheader(); w.writerows(rows)",
     "    write_register(REG/name, list(fields), rows)")
edit(p, "    docrows=[]; secrows=[]; unitrows=[]; source_sections={}",
     "    docrows=[]; secrows=[]; unitrows=[]; source_sections={}\n    rules=json.loads((AUTHOR/'section-work-packages.json').read_text(encoding='utf-8'))['documents']")
edit(p, "        source_sections[id]=[]", "        mappings=map_sections(id,secs,allocated,nodes,rules)\n        all_tasks=list(dict.fromkeys(task for mapping in mappings for task in mapping['tasks']))\n        source_sections[id]=[]")
edit(p, "for t in allocated)+'.\\n\\n'", "for t in all_tasks)+'.\\n\\n'")
edit(p, "Allocation is at source-document level; each section/unit remains", "Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains")
edit(p, "sid=f'SRC{index:03d}-S{n:03d}'; source_sections[id].append((sid,title,start,end))",
     "sid=f'SRC{index:03d}-S{n:03d}'; mapping=mappings[n-1]\n            task_set=mapping['tasks']; task_stages=list(dict.fromkeys(t.split('.')[0] for t in task_set))\n            source_sections[id].append((sid,title,start,end,task_set,mapping['basis']))")
edit(p, "primary_stage=primary,consumer_stages=';'.join(consumers),candidate_work_packages=';'.join(allocated),\n                 mapping_basis='document-source allocation; semantic review pending',review_status='SOURCE_REVIEW_REQUIRED',",
     "primary_stage=task_stages[0],consumer_stages=';'.join(task_stages),candidate_work_packages=';'.join(task_set),\n                 mapping_basis=mapping['basis'],mapping_origin=mapping['origin'],mapping_rationale=mapping['rationale'],review_status='SOURCE_REVIEW_REQUIRED',")
edit(p, "Original source lines {start}–{end}.\\n\\n'+shown", "Original source lines {start}–{end}. Mapping: {mapping['basis']}. Review queue: {', '.join(task_set)}. Basis: {mapping['rationale']}\\n\\n'+shown")
edit(p, "            unitrows.append(dict(unit_id=", "            section=next(r for r in reversed(secrows) if r['section_id']==sid)\n            unitrows.append(dict(unit_id=")
edit(p, "text=chunk,text_sha256=digest(chunk.encode()),primary_stage=primary,candidate_work_packages=';'.join(allocated),",
     "text=chunk,text_sha256=digest(chunk.encode()),primary_stage=section['primary_stage'],candidate_work_packages=section['candidate_work_packages'],\n                 mapping_basis=section['mapping_basis'],mapping_origin=section['mapping_origin'],mapping_rationale=section['mapping_rationale'],")
edit(p, "sha256=d['sha256'],primary_stage=primary,consumer_stages=';'.join(consumers),candidate_work_packages=';'.join(allocated),",
     "sha256=d['sha256'],primary_stage=primary,consumer_stages=';'.join(dict.fromkeys(t.split('.')[0] for t in all_tasks)),candidate_work_packages=';'.join(all_tasks),")
edit(p, "    return source_sections,dict(source_documents=", "    dump(REG/'MAPPING-DIAGNOSTICS.json',mapping_diagnostics(docrows,secrows))\n    return source_sections,dict(source_documents=")
edit(p, "for id in dict.fromkeys(ids)])", "for id in global_sources(ids)])")
edit(p, "ids=list(dict.fromkeys(stage['sources']+[x for t in stage['substages'] for x in t['sources']]))", "ids=global_sources(stage['sources']+[x for t in stage['substages'] for x in t['sources']])")
edit(p, "f'{sec}: {title}' for sec,title,_,_ in source_sections[sid]", "f'{sec}: {title} — {basis}; queue {chr(44).join(tasks)}' for sec,title,_,_,tasks,basis in source_sections[sid] if any(t.split('.')[0]==id for t in tasks) or basis=='document-level fallback'")
edit(p, "Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.", "Global authority sources always apply. The section queue below includes this stage's reviewed mappings and explicitly unreviewed document fallbacks; it is navigation, not complete semantic or implementation coverage. Full text remains in the guides.")
edit(p, "The '+link(path,path.with_name('SOURCE-READING-LIST.md'),'stage source reading list')+' allocates every section of these documents.", "The '+link(path,path.with_name('SOURCE-READING-LIST.md'),'stage source reading list')+' distinguishes mapped sections from unreviewed document fallbacks.")
edit(p, "source_ids=';'.join(t['sources'])", "source_ids=';'.join(global_sources(t['sources']))")
edit(p, "counts.update(generate_work(stages,nodes,docs,source_sections)); counts.update(critical_registers(docs))", "counts.update(generate_work(stages,nodes,docs,source_sections)); counts.update(critical_registers(docs)); counts.update(scenario_counts(stages))")

p = PLAY / 'authoring/governance_content.py'
edit(p, '7 September 2026', '8 September 2026')
edit(p, "and checks stage/substage/prompt inventories and authored navigation.", "and checks stage/substage/prompt inventories and authored navigation. Counts describe retained text and document artifacts, not completed semantic mappings. Reviewed section mappings and per-document fallback counts appear in `registers/MAPPING-DIAGNOSTICS.json`.")
edit(p, 'Source allocation is a review queue.', "Section-level allocation is a reviewed navigation queue; document-level fallback is explicitly unreviewed. Neither is requirement-to-code/test traceability or owner acceptance.")
edit(p, 'Each source unit begins SOURCE_REVIEW_REQUIRED; each implementation item begins PLANNED; every acceptance scenario begins NOT_RUN.', 'New source units begin SOURCE_REVIEW_REQUIRED, new work begins PLANNED, and new scenarios begin NOT_RUN. Regeneration preserves existing execution statuses/evidence by stable ID and records definition changes requiring reconciliation.')
edit(p, "**Document-level allocation", "**Document-level fallback allocation")
# Explain instances versus repeated templates without removing any required acceptance floor.
edit(p, "## What the completeness checks establish", "## Reuse and separately recorded evidence\n\nThere are **{counts['acceptance_scenarios']} scenario instances** and **{counts['acceptance_unique_texts']} exact distinct scenario texts**. Two shared UI acceptance floors occur on all 102 UI substages (**204 instances**). Each instance retains its own stable test ID and needs evidence for the specific substage and its listed screen contracts. Reusing text never transfers a PASS between screens or substages.\n\n## What the completeness checks establish")

p = KIT / 'authoring/build_kit.py'
edit(p, "    dep_links =", "    parent_scope = ' (apply only where it intersects this substage)' if task else ''\n    focus_heading = 'Parent-stage review context' + parent_scope if task else 'Stage-specific review focus'\n    probes_heading = 'Parent-stage failure probes' + parent_scope if task else 'Failure probes that must be considered'\n    boundaries_heading = 'Parent-stage repair boundaries' + parent_scope if task else 'Scope-specific repair boundaries'\n    evidence_heading = 'Parent-stage evidence and continuity context' + parent_scope if task else 'Required evidence and continuity emphasis'\n    dep_links =")
edit(p, '## Stage-specific review focus\n\n{numbered', '## {focus_heading}\n\n{numbered')
edit(p, '## Failure probes that must be considered\n\n{numbered', '## {probes_heading}\n\n{numbered')
edit(p, '## Scope-specific repair boundaries\n\n{bullets', '## {boundaries_heading}\n\n{bullets')
edit(p, '## Required evidence and continuity emphasis\n', '## {evidence_heading}\n')
edit(p, "    if task:\n        text += f'''", "    if task:\n        text += '\\nParent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.\\n'\n        text += f'''")
edit(p, "    root_docs(stages, nodes)", "    root_docs(stages, nodes)\n    counts=json.loads((PLAYBOOK/'registers/LIBRARY-COUNTS.json').read_text(encoding='utf-8'))\n    readme=ROOT/'README.md'\n    with readme.open('a',encoding='utf-8') as f:\n        f.write('\\n## Template reuse and evidence granularity\\n\\nThe 265 Claude files and 265 Codex files are paired role variants of 265 shared scope templates. Their title, target name and mode paragraph differ; the source controls and scope content are shared. Counts measure files, not 530 independently authored implementations.\\n\\nThere are 1,244 scenario instances and 1,042 exact distinct texts. Two UI acceptance floors are repeated across 102 substages (204 instances). Every stable test ID still needs separate evidence for its own substage and screen contracts. Shared text or a passing sibling never proves that instance.\\n')")
edit(p, "'counts': {'engineering_stages': 19", "'counts': {'shared_scope_templates': len(nodes), 'paired_role_variants': 2,\n                           'acceptance_unique_texts': counts['acceptance_unique_texts'], 'repeated_scenario_templates': counts['repeated_scenario_templates'],\n                           'repeated_template_instances': counts['repeated_template_instances'], 'engineering_stages': 19")
edit(p, "'application_implementation_audited': False, 'application_tests_executed': False,", "'application_implementation_audited': False, 'application_tests_executed': False,\n                'claim_scope': 'Documentation builder only; these flags do not override live application records.',")

# Validation must accept preserved actual progress, rather than insist it be reset.
p = PLAY / 'authoring/validate_library.py'
text = p.read_text(encoding='utf-8')
start = text.index('    status_errors=[]')
end = text.index("    races=readcsv", start)
text = text[:start] + '''    status_errors=[]
    for r in works:
        if not r['status']: status_errors.append(r['task_id'])
    for r in tests:
        if not r['status']: status_errors.append(r['test_id'])
        if r['status']=='PASS' and not all(r[k] for k in ['command','build_id','environment','result_artifact']): status_errors.append(r['test_id']+': PASS lacks evidence identity')
    for r in units:
        if not r['review_status']: status_errors.append(r['unit_id'])
    check('live_statuses_retained_and_pass_evidence_fields_present',not status_errors,dict(errors=status_errors,application_tests_run_by_this_validator=False,limitation='Field presence does not verify truth; review actual evidence.'))
''' + text[end:]
text = text.replace('Every work-package acceptance scenario remains NOT_RUN and source applicability requires qualified review.', 'Live statuses are retained; this validator does not execute application acceptance scenarios or certify their truth. Source applicability requires qualified review.')
p.write_text(text,encoding='utf-8')

p = KIT / 'authoring/validate_kit.py'
edit(p, "files = [p for p in ROOT.rglob('*.md') if PLAYBOOK not in p.parents]", "files = [p for p in ROOT.rglob('*.md') if PLAYBOOK not in p.parents and 'execution-evidence' not in p.relative_to(ROOT).parts]")
edit(p, 'No application test was run; all initial application evidence states remain unverified.', 'This validator runs no application tests; retained live records carry their own execution evidence and limits.')
print('Revised versioned builders; source baseline and old releases untouched.')
