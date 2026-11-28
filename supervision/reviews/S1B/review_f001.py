"""Independent immutable-archive navigation checks; writes only beside this script."""
import csv
import hashlib
import io
import json
import re
import stat
import zipfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

OUT = Path(__file__).resolve().parent / 'f001'
OUT.mkdir(exist_ok=True)
PROJECT = Path(__file__).resolve().parents[3]
ARCHIVE = PROJECT / 'outputs/LalaPay-Implementation-Playbook-1.0.1.zip'
EXPECTED = 'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b'
assert hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() == EXPECTED
with zipfile.ZipFile(ARCHIVE) as z:
    top = z.namelist()[0].split('/')[0] + '/'
    def read(name):
        return z.read(top + name).decode('utf-8-sig')
    def rows(name):
        return list(csv.DictReader(io.StringIO(read('registers/' + name + '.csv'))))
    catalog = json.loads(read('registers/CATALOG.json'))
    tasks = {t['id']: t for s in catalog['stages'] for t in s['substages']}
    stages = {s['id']: s for s in catalog['stages']}
    sections = rows('SOURCE-SECTIONS')
    units = rows('SOURCE-UNITS')
    docs = rows('SOURCE-DOCUMENTS')
    rules = json.loads(read('authoring/section-work-packages.json'))
    diagnostics = json.loads(read('registers/MAPPING-DIAGNOSTICS.json'))
    doc_by_id = {d['doc_id']: d for d in docs}
    source_lines = {}
    errors = []
    checks = Counter()
    for docid, digest in rules['source_sha256'].items():
        source_path = doc_by_id[docid]['source_path']
        raw = z.read(top + 'reference/baseline-2.1.0/' + source_path)
        if hashlib.sha256(raw).hexdigest() != digest:
            errors.append(['source_hash', docid])
        source_lines[docid] = raw.decode('utf-8-sig').splitlines()
        checks['source_hashes'] += 1
    mapped = []
    for section in sections:
        queue = section['candidate_work_packages'].split(';')
        if any(t not in tasks for t in queue):
            errors.append(['unknown_task', section['section_id']])
        if section['mapping_basis'] == 'section-level':
            docid = section['doc_id']
            origin = section['mapping_origin']
            candidates = [r for r in rules['documents'][docid] if r['heading'] == origin]
            if len(candidates) != 1 or candidates[0]['tasks'] != queue:
                errors.append(['rule_queue', section['section_id']])
            if not section['mapping_rationale']:
                errors.append(['no_rationale', section['section_id']])
            source = source_lines[docid]
            start, end = int(section['start_line']), int(section['end_line'])
            excerpt = '\n'.join(source[start - 1:end])
            mapped.append({**section, 'tasks': {t: tasks[t]['title'] for t in queue}, 'source_excerpt': excerpt})
            checks['mapped_sections'] += 1
    sec_by_id = {s['section_id']: s for s in sections}
    for unit in units:
        section = sec_by_id[unit['section_id']]
        if unit['candidate_work_packages'] != section['candidate_work_packages']:
            errors.append(['unit_queue', unit['unit_id']])
        checks['unit_section_queue_parity'] += 1
    for docid, entries in rules['documents'].items():
        headings = {s['title'] for s in sections if s['doc_id'] == docid}
        for rule in entries:
            if rule['heading'] not in headings:
                errors.append(['missing_heading', docid, rule['heading']])
            checks['exact_heading_rules'] += 1
    for section in mapped:
        for task in section['candidate_work_packages'].split(';'):
            stageid = task.split('.')[0]
            folder = ('ui/' if stageid.startswith('U') else 'engineering/') + stageid[0] + stageid[1:].zfill(2)
            reading = read(folder + '/SOURCE-READING-LIST.md')
            if section['section_id'] not in reading:
                errors.append(['missing_destination_reading_list', task, section['section_id']])
            checks['destination_reading_entries'] += 1
    specid = 'spec/agent_payment_platform_authoritative_v4_4_Final'
    spec = [s for s in sections if s['doc_id'] == specid]
    independent_diag = []
    for doc in docs:
        if doc['classification'] not in {'NORMATIVE', 'SPEC'}:
            continue
        ss = [s for s in sections if s['doc_id'] == doc['doc_id']]
        fallback = sum(s['mapping_basis'] == 'document-level fallback' for s in ss)
        independent_diag.append(dict(doc_id=doc['doc_id'], sections=len(ss), section_level=len(ss)-fallback,
                                     document_level_fallback=fallback, distinct_queues=len({s['candidate_work_packages'] for s in ss})))
    if independent_diag != diagnostics['normative_spec_documents']:
        errors.append(['diagnostics_mismatch'])
    summary = dict(archive_sha256=EXPECTED, checks=dict(checks), errors=errors, section_count=len(sections),
                   unit_count=len(units), rule_counts={k: len(v) for k,v in rules['documents'].items()},
                   spec_sections=len(spec), spec_section_level=sum(s['mapping_basis']=='section-level' for s in spec),
                   spec_distinct_queues=len({s['candidate_work_packages'] for s in spec}),
                   normative_spec_fallback=sum(d['document_level_fallback'] for d in independent_diag),
                   normative_spec_section_level=sum(d['section_level'] for d in independent_diag))
    (OUT / 'mechanical-results.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    (OUT / 'mapped-source-review.json').write_text(json.dumps(mapped, ensure_ascii=False, indent=2), encoding='utf-8')
    (OUT / 'queue-review.txt').write_text('\n'.join(f"{s['section_id']} {s['doc_id']} {s['title']} => " + '; '.join(f'{k} {v}' for k,v in s['tasks'].items()) for s in mapped), encoding='utf-8')
    dest = OUT / 'isolated'
    for info in z.infolist():
        name = PurePosixPath(info.filename)
        target = (dest / info.filename).resolve()
        if name.is_absolute() or '..' in name.parts or ':' in info.filename or '\\' in info.filename or not target.is_relative_to(dest.resolve()) or stat.S_ISLNK(info.external_attr >> 16):
            raise ValueError('Unsafe archive member ' + info.filename)
    z.extractall(dest)
    summary['isolated_root'] = str(dest / top.rstrip('/'))
    print(json.dumps(summary, indent=2))
assert hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() == EXPECTED
assert not errors, errors
