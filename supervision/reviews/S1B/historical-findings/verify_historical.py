"""Independent read-only inspection of explicitly scoped 1.0.0 planning artifacts.

Never imports/runs a project builder or validator. Writes only beside this script.
"""
from __future__ import annotations
import csv
import difflib
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
PB = ROOT / 'implementation-playbook-1.0.0'
KIT = ROOT / 'claude-codex-stage-kit-1.0.0'
SPEC = 'spec/agent_payment_platform_authoritative_v4_4_Final'
GLOBALS = ['00-README', 'spec/ERRATA-V4.4', SPEC]
HEADINGS = ['Stage-specific review focus', 'Failure probes that must be considered',
            'Scope-specific repair boundaries', 'Required evidence and continuity emphasis']
inputs: dict[Path, bytes] = {}

def read(p: Path) -> str:
    if p not in inputs:
        inputs[p] = p.read_bytes()
    return inputs[p].decode('utf-8-sig')

def rows(name: str):
    return list(csv.DictReader(io.StringIO(read(PB / 'registers' / name))))

def section(text: str, title: str) -> str:
    match = re.search(r'^## ' + re.escape(title) + r'\s*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    if not match:
        raise ValueError('Missing heading: ' + title)
    return match.group(1).strip()

def locate(p: Path, term: str):
    return [i for i, line in enumerate(read(p).splitlines(), 1) if term in line]

started = datetime.now(timezone.utc).isoformat()
catalog = json.loads(read(PB / 'registers/CATALOG.json'))
docs = rows('SOURCE-DOCUMENTS.csv')
sections = rows('SOURCE-SECTIONS.csv')
units = rows('SOURCE-UNITS.csv')
scenarios = rows('ACCEPTANCE-SCENARIOS.csv')
screens = rows('SCREEN-INVENTORY.csv')
sec_by = defaultdict(list)
unit_by = defaultdict(list)
for row in sections:
    sec_by[row['doc_id']].append(row)
for row in units:
    unit_by[row['doc_id']].append(row)

single_docs = [d for d in docs if len(d['candidate_work_packages'].split(';')) == 1]
unit_fields = list(units[0])
spec_docs = [d for d in docs if d['doc_id'] == SPEC]
f1 = {
    'document_count': len(docs), 'section_count': len(sections), 'unit_count': len(units),
    'section_mapping_basis': dict(Counter(r['mapping_basis'] for r in sections)),
    'unit_columns': unit_fields, 'unit_has_mapping_basis': 'mapping_basis' in unit_fields,
    'documents_with_one_section_queue_set': sum(len({r['candidate_work_packages'] for r in sec_by[d['doc_id']]}) == 1 for d in docs),
    'documents_with_one_unit_queue_set': sum(len({r['candidate_work_packages'] for r in unit_by[d['doc_id']]}) == 1 for d in docs),
    'all_sections_inherit_document_queue': all(r['candidate_work_packages'] == d['candidate_work_packages'] for d in docs for r in sec_by[d['doc_id']]),
    'all_units_inherit_document_queue': all(r['candidate_work_packages'] == d['candidate_work_packages'] for d in docs for r in unit_by[d['doc_id']]),
    'single_substage_documents': len(single_docs),
    'single_substage_classifications': dict(Counter(d['classification'] for d in single_docs)),
    'single_substage_details': single_docs,
    'spec_document': spec_docs,
    'spec_sections': len(sec_by[SPEC]), 'spec_units': len(unit_by[SPEC]),
    'spec_catalog_substages': [t['id'] for s in catalog['stages'] for t in s['substages'] if SPEC in t['sources']],
    'primary_E0_units': sum(r['primary_stage'] == 'E0' for r in units),
    'spec_examples': [r for r in sec_by[SPEC] if any(x in r['title'] for x in ['12.2 Agent eligibility', '23.1 Main Deposit Report', '37A.1 Highest-risk'])],
}

prompt_pairs = []
substage_prompts = {'CLAUDE-REVIEW-PROMPT.md': [], 'CODEX-IMPLEMENTATION-PROMPT.md': []}
f4_rows = []
for stage in catalog['stages']:
    stage_path = Path('ui' if stage['id'].startswith('U') else 'engineering') / f"{stage['id'][0]}{int(stage['id'][1:]):02d}"
    for node in [stage] + stage['substages']:
        node_path = stage_path / (node['id'] if '.' in node['id'] else '')
        claude = KIT / node_path / 'CLAUDE-REVIEW-PROMPT.md'
        codex = KIT / node_path / 'CODEX-IMPLEMENTATION-PROMPT.md'
        texts = [read(claude), read(codex)]
        diff = list(difflib.SequenceMatcher(None, texts[0].splitlines(), texts[1].splitlines()).get_opcodes())
        changes = [{'kind': tag, 'claude_lines': [i1 + 1, i2], 'codex_lines': [j1 + 1, j2],
                    'claude_count': i2 - i1, 'codex_count': j2 - j1}
                   for tag, i1, i2, j1, j2 in diff if tag != 'equal']
        prompt_pairs.append({'id': node['id'], 'changes': changes,
            'global_sources_present_in_both_required_source_sections': all(all(g in section(t, 'Required source files') for g in GLOBALS) for t in texts)})
        if '.' in node['id']:
            for filename, text in zip(substage_prompts, texts):
                substage_prompts[filename].append({'id': node['id'], 'stage': stage['id'],
                    'bodies': {h: section(text, h) for h in HEADINGS}})
            governing = section(read(PB / node_path / 'README.md'), 'Governing source documents')
            f4_rows.append({'id': node['id'], 'sources': [g for g in GLOBALS if g in governing]})

f2 = {}
for name, prompts in substage_prompts.items():
    f2[name] = {
        'substage_count': len(prompts),
        'distinct_bodies_by_heading': {h: len({p['bodies'][h] for p in prompts}) for h in HEADINGS},
        'distinct_combined_bodies': len({tuple(p['bodies'][h] for h in HEADINGS) for p in prompts}),
        'all_siblings_identical_for_each_heading': all(len({p['bodies'][h] for p in prompts if p['stage'] == s['id']}) == 1 for s in catalog['stages'] for h in HEADINGS),
    }
f2['E7.04_bodies'] = next(p['bodies'] for p in substage_prompts['CLAUDE-REVIEW-PROMPT.md'] if p['id'] == 'E7.04')

scenario_counts = Counter(s['scenario'] for s in scenarios)
ui = [s for s in scenarios if s['task_id'].startswith('U')]
ui_04 = [s for s in ui if s['test_id'].endswith('-AC04')]
ui_05 = [s for s in ui if s['test_id'].endswith('-AC05')]
f3 = {
    'prompt_pairs': len(prompt_pairs),
    'pair_changed_line_counts': dict(Counter(str((sum(c['claude_count'] for c in p['changes']), sum(c['codex_count'] for c in p['changes']))) for p in prompt_pairs)),
    'pair_changes_sample': prompt_pairs[:2],
    'all_prompt_pairs_have_global_required_sources': all(p['global_sources_present_in_both_required_source_sections'] for p in prompt_pairs),
    'acceptance_scenarios': len(scenarios), 'distinct_exact_scenario_texts': len(scenario_counts),
    'duplicate_scenario_groups': [{'scenario': text, 'count': count} for text, count in scenario_counts.items() if count > 1],
    'ui_substage_count': len({s['task_id'] for s in ui}),
    'ui_AC04_count': len(ui_04), 'ui_AC04_distinct_texts': len({s['scenario'] for s in ui_04}),
    'ui_AC05_count': len(ui_05), 'ui_AC05_distinct_texts': len({s['scenario'] for s in ui_05}),
    'screen_contracts': len(screens),
}
f4 = {'substage_readmes': len(f4_rows),
      'source_in_governing_table_counts': {g: sum(g in r['sources'] for r in f4_rows) for g in GLOBALS},
      'spec_governing_substages': [r['id'] for r in f4_rows if SPEC in r['sources']]}

anchor_terms = {
    PB / 'authoring/build_library.py': ['def generate_sources', "tasks=[", 'allocated=tasks', 'mapping_basis=', "for n,(start,end,chunk)", 'def sources_block', "desc+='## Governing"],
    PB / 'authoring/validate_library.py': ['coverage_errors=[]', "source_section_unit_allocation_and_complete_text_retention", "All nonblank source lines", "for task in row['candidate_work_packages']"],
    PB / 'README.md': ['What the completeness checks establish', 'indexes **2700', 'Source allocation is a review queue'],
    PB / 'reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md': ['Primary planning allocation:', 'Allocation is at source-document level;'],
    KIT / 'authoring/build_kit.py': ['def source_ids', '## Stage-specific review focus', '## Failure probes that must be considered', '## Scope-specific repair boundaries', '## Required evidence and continuity emphasis', 'def prompt'],
    KIT / 'README.md': ['265 prompts per agent'],
    KIT / 'engineering/E07/E7.04/CLAUDE-REVIEW-PROMPT.md': ['Work on **E7.04', '## Stage-specific review focus', '## Failure probes', '## Scope-specific repair', '## Required evidence', 'Flow 24', 'mass-cancel'],
    PB / 'engineering/E07/E7.04/README.md': ['## Deliverables', '## Acceptance scenarios', '## Governing source documents', 'Map relevant'],
}
anchors = {p.relative_to(ROOT).as_posix(): {term: locate(p, term) for term in terms} for p, terms in anchor_terms.items()}
unchanged = all(p.read_bytes() == body for p, body in inputs.items())
manifest = [{'path': p.relative_to(ROOT).as_posix(), 'bytes': len(body), 'sha256': hashlib.sha256(body).hexdigest()} for p, body in sorted(inputs.items())]
manifest_bytes = ''.join(f"{m['sha256']}  {m['path']}\n" for m in manifest).encode()
(OUT / 'S1B-HIST-001-SHA256.txt').write_bytes(manifest_bytes)
result = {'review_id': 'S1B-HIST-001', 'started_utc': started, 'finished_utc': datetime.now(timezone.utc).isoformat(),
    'input_file_count': len(inputs), 'all_inputs_unchanged_at_end': unchanged,
    'snapshot_manifest_sha256': hashlib.sha256(manifest_bytes).hexdigest(),
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'F-001': f1, 'F-002': f2, 'F-003': f3, 'F-004': f4, 'line_anchors': anchors,
    'command': 'C:\\Python314\\python.exe -B supervision\\reviews\\S1B\\historical-findings\\verify_historical.py',
    'limits': ['Current local 1.0.0 authored artifacts only; no claim of archive-byte provenance.',
               'No changing 1.0.1 artifacts or live handoffs/continuity inspected.',
               'No shipped builders, validators, runtime tests or migrations executed.',
               'No application, baseline correctness, provider behavior or stage acceptance certified.',
               'Historical E7.04 word-percentage measurement not reproduced: denominator/category rules were unspecified.']}
(OUT / 'S1B-HIST-001-results.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(json.dumps({k: result[k] for k in ['review_id', 'input_file_count', 'all_inputs_unchanged_at_end', 'snapshot_manifest_sha256']}, indent=2))
for finding in ['F-001', 'F-002', 'F-003', 'F-004']:
    print(finding + ': ' + json.dumps({k: v for k, v in result[finding].items() if k not in ['single_substage_details', 'E7.04_bodies', 'spec_document', 'spec_examples']}, ensure_ascii=False))
if not unchanged:
    raise SystemExit('INPUT CHANGED: conclusions not stable')
