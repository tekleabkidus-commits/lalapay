"""Verify planning structure/traceability. This does not test the LalaPay application."""
from __future__ import annotations
import csv
import hashlib
import json
import re
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import unquote,urlsplit

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'reference'/'baseline-2.1.0'
REG=ROOT/'registers'
checks=[]

def sha(data): return hashlib.sha256(data).hexdigest()
def readcsv(name):
    with (REG/name).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def check(name,condition,details): checks.append(dict(check=name,status='PASS' if condition else 'FAIL',details=details))
def nodepath(id):
    head=id.split('.')[0]
    return ROOT/('ui' if head[0]=='U' else 'engineering')/(head[0]+head[1:].zfill(2))/(id if '.' in id else '')/'README.md'
def find_cycles(graph):
    state={}; stack=[]; cycles=[]
    def visit(k):
        if state.get(k)==2: return
        if state.get(k)==1:
            cycles.append(stack[stack.index(k):]+[k]); return
        state[k]=1; stack.append(k)
        for x in graph.get(k,[]): visit(x)
        stack.pop(); state[k]=2
    for k in list(graph): visit(k)
    return cycles

def main():
    (ROOT/'VALIDATION-REPORT.md').write_text('# Planning library validation\n\nValidation is running.\n',encoding='utf-8')
    (ROOT/'VALIDATION-RESULTS.json').write_text('{"result":"RUNNING"}\n',encoding='utf-8')
    catalog=json.loads((REG/'CATALOG.json').read_text(encoding='utf-8'))
    counts=json.loads((REG/'LIBRARY-COUNTS.json').read_text(encoding='utf-8'))
    manifest=json.loads((BASE/'docs-manifest.json').read_text(encoding='utf-8'))
    docs={d['doc_id']:d for d in manifest['documents']}
    stages=catalog['stages']; nodes={}; duplicates=[]; field_errors=[]; ref_errors=[]; prompt_errors=[]
    graph={}
    for s in stages:
        for n in [s]+s['substages']:
            id=n['id']
            if id in nodes: duplicates.append(id)
            nodes[id]=n
            graph[id]=list(n.get('dependencies',[]))
            for sid in n['sources']:
                if sid not in docs: ref_errors.append([id,sid])
        # A stage completion includes its substages. Test this effective hierarchy, not only flat edges.
        graph[s['id']]+= [t['id'] for t in s['substages']]
        for t in s['substages']:
            if not t['id'].startswith(s['id']+'.'): field_errors.append([t['id'],'wrong parent ID'])
            for key,count in [('deliverables',4),('steps',6),('tests',5)]:
                if len(t.get(key,[]))<count: field_errors.append([t['id'],key,'too few entries'])
            for key in ['title','summary','sources','ui_handoff','boundary']:
                if not t.get(key): field_errors.append([t['id'],key,'missing'])
            if t['id'].startswith('U'):
                if not t.get('screens'): field_errors.append([t['id'],'screens','missing'])
                for sc in t.get('screens',[]):
                    for key in ['name','actors','fields','actions','states','validation','permissions','api','responsive','accessibility']:
                        if not sc.get(key): field_errors.append([t['id'],sc.get('name'),key,'missing'])
    expected={f'{p}{n}' for p in ['E','U'] for n in range(19)}
    check('stage_inventory_19_engineering_19_ui',{s['id'] for s in stages}==expected and len(stages)==38,dict(actual=len(stages),expected=38))
    check('unique_ids_and_required_detailed_fields',not duplicates and not field_errors,dict(duplicates=duplicates,errors=field_errors,nodes=len(nodes)))
    check('source_ids_resolve',not ref_errors,dict(errors=ref_errors,baseline_documents=len(docs)))
    missing_deps=[(k,d) for k,ds in graph.items() for d in ds if d not in nodes]
    cycles=find_cycles(graph) if not missing_deps else []
    check('dependency_references_and_effective_hierarchy_acyclic',not missing_deps and not cycles,dict(missing=missing_deps,cycles=cycles,
       interpretation='Includes stage-to-substage completion; UI integration consumes engineering backend-ready checkpoints. Full legacy epic acceptance additionally requires paired UI.'))
    for id,n in nodes.items():
        p=nodepath(id); prompt=p.with_name('PROMPT.md')
        if not p.exists() or not prompt.exists(): prompt_errors.append([id,'missing pair']); continue
        description=p.read_text(encoding='utf-8'); instructions=prompt.read_text(encoding='utf-8')
        if n['title'] not in description or n['title'] not in instructions: prompt_errors.append([id,'wrong title'])
        if '.' in id:
            for step in n['steps']:
                if step not in description or step not in instructions: prompt_errors.append([id,'missing procedure step'])
            for i,test in enumerate(n['tests'],1):
                if test.replace('|','\\|') not in description and test not in description: prompt_errors.append([id,'missing test in description',i])
                if test not in instructions: prompt_errors.append([id,'missing test in prompt',i])
    check('dedicated_description_and_prompt_for_every_stage_substage',not prompt_errors,dict(pairs=len(nodes),errors=prompt_errors))

    errors=[]
    for id,d in docs.items():
        p=BASE/d['path']
        if not p.exists() or sha(p.read_bytes())!=d['sha256']: errors.append(id)
    check('all_160_live_baseline_hashes_preserved',len(docs)==160 and not errors,dict(count=len(docs),mismatches=errors))
    with (BASE/'PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig',newline='') as f: inventory=list(csv.DictReader(f))
    package_errors=[]
    for entry in inventory:
        p=BASE/entry['path']
        if not p.exists() or p.stat().st_size!=int(entry['bytes']) or sha(p.read_bytes())!=entry['sha256']: package_errors.append(entry['path'])
    check('baseline_packaging_companions_and_history_preserved',not package_errors,dict(files_excluding_inventory_self=len(inventory),mismatches=package_errors))
    docrows=readcsv('SOURCE-DOCUMENTS.csv'); secrows=readcsv('SOURCE-SECTIONS.csv'); units=readcsv('SOURCE-UNITS.csv')
    coverage_errors=[]
    if {r['doc_id'] for r in docrows}!=set(docs): coverage_errors.append('source document allocation differs from manifest')
    for row in docrows:
        if row['primary_stage'] not in nodes: coverage_errors.append([row['doc_id'],'missing primary stage'])
        if not row['candidate_work_packages']: coverage_errors.append([row['doc_id'],'no candidate task'])
        for task in row['candidate_work_packages'].split(';'):
            if task not in nodes: coverage_errors.append([row['doc_id'],'unknown task',task])
    bydoc={id:[] for id in docs}
    for r in units: bydoc[r['doc_id']].append(r)
    for id,d in docs.items():
        ls=(BASE/d['path']).read_text(encoding='utf-8-sig').splitlines(); seen=set(); overlap=[]
        for row in bydoc[id]:
            start,end=int(row['start_line']),int(row['end_line'])
            text='\n'.join(ls[start-1:end])
            if text!=row['text'] or sha(text.encode())!=row['text_sha256']: coverage_errors.append([id,row['unit_id'],'unit differs from original line range'])
            for n in range(start,end+1):
                if ls[n-1].strip():
                    if n in seen: overlap.append(n)
                    seen.add(n)
        expected_lines={i for i,v in enumerate(ls,1) if v.strip()}
        if seen!=expected_lines or overlap: coverage_errors.append([id,'source line coverage',sorted(expected_lines-seen),overlap])
        secs=[r for r in secrows if r['doc_id']==id]
        allranges=[n for r in secs for n in range(int(r['start_line']),int(r['end_line'])+1)]
        if allranges!=list(range(1,len(ls)+1)): coverage_errors.append([id,'section ranges not contiguous complete document'])
    check('source_section_unit_allocation_and_complete_text_retention',not coverage_errors,
          dict(documents=len(docrows),sections=len(secrows),units=len(units),errors=coverage_errors,
               limit='All nonblank source lines preserved and allocated; semantic applicability/implementation mapping remains SOURCE_REVIEW_REQUIRED.'))

    # Validate authored navigation; frozen original links and verbatim source excerpts retain source defects.
    files=[ROOT/'README.md',ROOT/'MASTER-ROADMAP.md']
    for folder in ['engineering','ui','governance','templates']:
        files+=list((ROOT/folder).rglob('*.md'))
    files+=[ROOT/'authoring'/'README.md']
    link_errors=[]; checked_links=0
    for file in files:
        body=file.read_text(encoding='utf-8')
        # Do not inspect code fences as Markdown navigation.
        body=re.sub(r'(?ms)^```.*?^```\s*','',body)
        for value in re.findall(r'\]\(([^\n)]+)\)',body):
            value=value.strip().split(' "',1)[0].strip('<>')
            parts=urlsplit(value)
            if parts.scheme or value.startswith('//'): continue
            raw=unquote(parts.path); target=(file.parent/raw).resolve() if raw else file
            checked_links+=1
            if not target.is_relative_to(ROOT.resolve()): link_errors.append([str(file.relative_to(ROOT)),value,'outside package']); continue
            if not target.exists(): link_errors.append([str(file.relative_to(ROOT)),value,'missing'])
    guide_errors=[]
    for id,d in docs.items():
        name=re.sub(r'[^a-z0-9]+','-',id.lower()).strip('-')+'.md'
        p=ROOT/'reference'/'source-guides'/name
        if not p.exists(): guide_errors.append(id); continue
        body=p.read_text(encoding='utf-8')
        for r in [r for r in secrows if r['doc_id']==id]:
            if f'id="{r["section_id"].lower()}"' not in body: guide_errors.append(r['section_id'])
    check('authored_local_links_and_source_guide_anchors',not link_errors and not guide_errors,
          dict(authored_markdown_files=len(files),authored_links_checked=checked_links,link_errors=link_errors,guide_errors=guide_errors,
               excluded='Unmodified baseline links and verbatim source-excerpt links are inherited source material, not newly certified navigation.'))

    works=readcsv('WORK-PACKAGES.csv'); tests=readcsv('ACCEPTANCE-SCENARIOS.csv'); screens=readcsv('SCREEN-INVENTORY.csv')
    check('work_test_screen_register_parity',len(works)==sum(len(s['substages']) for s in stages)
          and len(tests)==sum(len(t['tests']) for s in stages for t in s['substages'])
          and len(screens)==sum(len(t.get('screens',[])) for s in stages for t in s['substages']),
          dict(work_packages=len(works),acceptance_scenarios=len(tests),screen_contracts=len(screens)))
    status_errors=[]
    for r in works:
        if not r['status']: status_errors.append(r['task_id'])
    for r in tests:
        if not r['status']: status_errors.append(r['test_id'])
    from live_registers import passing_evidence_errors
    status_errors.extend(passing_evidence_errors(tests))
    for r in units:
        if not r['review_status']: status_errors.append(r['unit_id'])
    check('live_statuses_retained_and_pass_evidence_fields_present',not status_errors,dict(errors=status_errors,application_tests_run_by_this_validator=False,limitation='Field presence does not verify truth; review actual evidence.'))
    races=readcsv('NAMED-RACES.csv'); flows=readcsv('FINANCIAL-FLOWS.csv')
    check('named_races_R1_R58_and_all_25_flows',set(r['race_id'] for r in races)=={f'R{n}' for n in range(1,59)} and len(races)==58
          and set(r['flow_id'] for r in flows)=={f'Flow {n}' for n in range(1,26)} and len(flows)==25
          and next(r for r in flows if r['flow_id']=='Flow 24')['primary_implementation_stage']=='E7',
          dict(named_races=len(races),financial_flows=len(flows),flow_24='withdrawal post-payout exception only'))
    source_paths=[r['source_path'] for r in docrows]
    references=json.dumps([n['sources'] for n in nodes.values()]).lower()
    check('no_prototype_source_dependency',not any('interactive-demo' in p.lower() for p in source_paths) and 'interactive-demo' not in references,
          dict(source_inputs='Frozen 2.1.0 manifest plus authored planning catalogs; no prototype source, component or screenshot input.'))
    utf_errors=[]
    for p in files:
        if '\ufffd' in p.read_text(encoding='utf-8'): utf_errors.append(p.relative_to(ROOT).as_posix())
    check('authored_text_encoding',not utf_errors,dict(replacement_character_files=utf_errors))

    from release_checks import verify_release
    mapping_errors,mapping_report=verify_release(ROOT,docs,stages,nodes,secrows,units)
    check('reviewed_section_mappings_global_authority_and_reuse_counts',not mapping_errors,dict(errors=mapping_errors,coverage=mapping_report))
    results=dict(library_version='1.0.1',source_release='2.1.0',generated_at_utc=datetime.now(timezone.utc).isoformat(),
          result='PASS' if all(c['status']=='PASS' for c in checks) else 'FAIL',checks=checks,counts=counts,
          limitations=['Mechanical planning/package verification only; no LalaPay application was implemented or tested.',
          'Source allocation and complete text retention do not prove semantic completeness or correct implementation.',
          'Live statuses are retained; this validator does not execute application acceptance scenarios or certify their truth. Source applicability requires qualified review.',
          'No provider certification, business approval, production deployment, live transaction or capacity measurement was performed.',
          'Unmodified source/internal-reference defects are retained and identified separately from authored navigation.'])
    (ROOT/'VALIDATION-RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    report='# Planning library validation\n\n**Result: '+results['result']+'** · '+results['generated_at_utc']+'\n\n'
    report+='| Check | Result |\n| --- | --- |\n'+'\n'.join(f'| {c["check"]} | {c["status"]} |' for c in checks)+'\n\n'
    report+='Full counts and diagnostics: [VALIDATION-RESULTS.json](VALIDATION-RESULTS.json).\n\n## Limits\n\n'+'\n'.join('- '+x for x in results['limitations'])+'\n'
    (ROOT/'VALIDATION-REPORT.md').write_text(report,encoding='utf-8')
    print(json.dumps(dict(result=results['result'],checks=len(checks),failed=[c for c in checks if c['status']=='FAIL'],counts=counts),ensure_ascii=False,indent=2))
    raise SystemExit(0 if results['result']=='PASS' else 1)

if __name__=='__main__': main()
