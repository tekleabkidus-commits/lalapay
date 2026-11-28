"""Regression guards for F-001, F-003, F-004 and preserved execution records."""
import csv
import json
import hashlib
from collections import Counter
from section_mapping import GLOBAL_SOURCES, map_sections, mapping_diagnostics, scenario_counts

def verify_release(root, docs, stages, nodes, secrows, units):
    from build_library import sections_of, nodepath
    errors = []
    with (root/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig') as stream:
        docrows=list(csv.DictReader(stream))
    by_doc={row['doc_id']:row for row in docrows}
    rules = json.loads((root/'authoring/section-work-packages.json').read_text(encoding='utf-8'))
    for doc, expected in rules['source_sha256'].items():
        if doc not in docs or docs[doc]['sha256'] != expected:
            errors.append('Mapping source identity changed: '+doc)
    for doc, definition in docs.items():
        path=root/'reference/baseline-2.1.0'/definition['path']
        text=path.read_text(encoding='utf-8-sig')
        if path.suffix != '.md':
            continue
        old_doc=by_doc[doc]
        # Fallback is generated from catalog ownership, not aggregate mapped targets.
        tasks=[t['id'] for s in stages for t in s['substages'] if doc in t['sources']]
        fallback=tasks or [nodes[old_doc['primary_stage']]['substages'][0]['id']]
        expected=map_sections(doc,sections_of(text),fallback,nodes,rules['documents'])
        actual=[r for r in secrows if r['doc_id']==doc]
        for row, mapping in zip(actual,expected,strict=True):
            if row['candidate_work_packages']!=';'.join(mapping['tasks']) or row['mapping_basis']!=mapping['basis']:
                errors.append('Generated section mapping mismatch: '+row['section_id'])
    sections={row['section_id']:row for row in secrows}
    for unit in units:
        section=sections[unit['section_id']]
        if any(unit[key]!=section[key] for key in ['candidate_work_packages','mapping_basis','mapping_origin']):
            errors.append('Unit did not inherit section mapping: '+unit['unit_id'])
    diagnostic=mapping_diagnostics(docrows,secrows)
    errors.extend('Suspicious large single-substage queue: '+doc for doc in diagnostic['suspicious_single_substage_documents'])
    for node in nodes:
        path=nodepath(node)
        for candidate in [path,path.with_name('PROMPT.md')]:
            text=candidate.read_text(encoding='utf-8')
            for source in GLOBAL_SOURCES:
                if source not in text:
                    errors.append(f'Missing global authority {source}: {candidate.relative_to(root)}')
    counts=json.loads((root/'registers/LIBRARY-COUNTS.json').read_text(encoding='utf-8'))
    for key,value in scenario_counts(stages).items():
        if counts.get(key)!=value:
            errors.append('Scenario reuse count mismatch: '+key)
    return errors,diagnostic
