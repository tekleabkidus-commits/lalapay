"""Reviewed navigation mappings, separate from universal source authority and evidence."""
import json
import re
from collections import Counter
from pathlib import Path

GLOBAL_SOURCES = ['00-README', 'spec/ERRATA-V4.4', 'spec/agent_payment_platform_authoritative_v4_4_Final']

def global_sources(ids):
    return list(dict.fromkeys(GLOBAL_SOURCES + list(ids)))

def map_sections(doc_id, sections, fallback, nodes, rules):
    entries = rules.get(doc_id, [])
    by_heading = {entry['heading']: entry for entry in entries}
    if len(by_heading) != len(entries):
        raise ValueError('Duplicate mapping heading in ' + doc_id)
    seen = set()
    stack = []
    numbered_rules = {}
    if doc_id == GLOBAL_SOURCES[2]:
        for entry in entries:
            match = re.match(r'^(\d+[A-Z]?(?:\.\d+)*)(?:[.\s]|$)', entry['heading'])
            if match:
                numbered_rules[match[1]] = entry
    current_number = None
    result = []
    for start, end, title, chunk in sections:
        first = chunk.splitlines()[0] if chunk else ''
        match = re.match(r'^(#{1,6})\s', first)
        level = len(match[1]) if match else 0
        while stack and stack[-1][0] >= level:
            stack.pop()
        if title in by_heading:
            rule = by_heading[title]
            seen.add(title)
            if not rule.get('rationale') or not rule.get('tasks'):
                raise ValueError('Unexplained/empty mapping: ' + title)
            if any(task not in nodes or '.' not in task for task in rule['tasks']):
                raise ValueError('Unknown or non-substage target: ' + title)
            stack.append((level, rule))
        rule = stack[-1][1] if stack else None
        if numbered_rules:
            match = re.match(r'^(\d+[A-Z]?(?:\.\d+)*)(?:[.\s]|$)', title)
            if match:
                current_number = match[1]
            matches = [key for key in numbered_rules if current_number == key or (current_number or '').startswith(key + '.')]
            if matches and title not in by_heading and not (rule and not re.match(r'^\d+[A-Z]?(?:\.\d+)*(?:[.\s]|$)',rule['heading'])):
                rule = numbered_rules[max(matches, key=len)]
        tasks = rule['tasks'] if rule else fallback
        result.append({'tasks': tasks, 'basis': 'section-level' if rule else 'document-level fallback',
                       'origin': rule['heading'] if rule else '',
                       'rationale': rule['rationale'] if rule else 'Unreviewed document candidate set; establish precise applicability before acceptance.'})
    if seen != set(by_heading):
        raise ValueError(f'Mapping headings absent from actual source {doc_id}: {set(by_heading) - seen}')
    return result

def mapping_diagnostics(docrows, secrows):
    details = []
    suspicious = []
    for doc in docrows:
        if doc['classification'] not in {'SPEC', 'NORMATIVE'}:
            continue
        rows = [row for row in secrows if row['doc_id'] == doc['doc_id']]
        queues = {row['candidate_work_packages'] for row in rows}
        fallback = sum(row['mapping_basis'] == 'document-level fallback' for row in rows)
        details.append({'doc_id': doc['doc_id'], 'sections': len(rows), 'section_level': len(rows) - fallback,
                        'document_level_fallback': fallback, 'distinct_queues': len(queues)})
        if len(rows) > 20 and len(queues) == 1 and ';' not in next(iter(queues), ''):
            suspicious.append(doc['doc_id'])
    return {'threshold_sections': 20, 'suspicious_single_substage_documents': suspicious,
            'normative_spec_documents': details,
            'limitation': 'Navigation mappings are reviewed against headings/content; they do not establish implementation or complete requirement coverage. All fallback rows require applicability review.'}

def scenario_counts(stages):
    texts = [text for stage in stages for task in stage['substages'] for text in task['tests']]
    counts = Counter(texts)
    repeated = {text: count for text, count in counts.items() if count > 1}
    return {'acceptance_unique_texts': len(counts), 'repeated_scenario_templates': len(repeated),
            'repeated_template_instances': sum(repeated.values())}
