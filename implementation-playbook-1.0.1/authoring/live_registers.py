"""Merge generated definitions without resetting execution columns or orphaning IDs."""
import csv
import json
from pathlib import Path

KEYS = {'WORK-PACKAGES.csv': 'task_id', 'ACCEPTANCE-SCENARIOS.csv': 'test_id',
        'SCREEN-INVENTORY.csv': 'screen_id', 'SOURCE-DOCUMENTS.csv': 'doc_id',
        'SOURCE-SECTIONS.csv': 'section_id', 'SOURCE-UNITS.csv': 'unit_id',
        'NAMED-RACES.csv': 'race_id', 'FINANCIAL-FLOWS.csv': 'flow_id',
        'MODULE-OWNERSHIP.csv': 'module', 'DEPENDENCIES.csv': ('node', 'depends_on', 'edge_type')}
LIVE = {'status', 'review_status', 'requirement_classification', 'assigned_person', 'estimate', 'accountable_role',
        'implementation_evidence', 'test_evidence', 'review_evidence', 'enablement_evidence',
        'owner_review', 'implemented_by', 'verified_by', 'disposition_reason', 'test_location',
        'command', 'build_id', 'environment', 'result_artifact', 'reviewer', 'implementation_owner',
        'command_handler', 'migration', 'invariants', 'race_evidence', 'implementation_path'}

def passing_evidence_errors(rows):
    return [row['test_id']+': passing claim lacks evidence identity' for row in rows
            if row.get('status') in {'PASS','PASSED'} and
            not all(row.get(key) for key in ['command','build_id','environment','result_artifact'])]

def merge_rows(name, fields, rows, old_fields, old_rows):
    key = KEYS[name]
    identity = lambda row: tuple(row[k] for k in key) if isinstance(key, tuple) else row[key]
    old = {identity(row): row for row in old_rows}
    if len(old) != len(old_rows):
        raise ValueError('Duplicate live IDs: ' + name)
    current = {identity(row) for row in rows}
    missing = set(old) - current
    if missing:
        raise ValueError(f'Explicit migration required for removed IDs in {name}: {sorted(missing)}')
    merged_fields = list(dict.fromkeys(fields + old_fields))
    changes = []
    for row in rows:
        previous = old.get(identity(row))
        if previous is None:
            continue
        changed = {field: {'before': previous.get(field), 'after': row.get(field)}
                   for field in fields if field not in LIVE and field in previous and previous[field] != str(row[field])}
        for field in old_fields:
            if field in LIVE or field not in fields:
                row[field] = previous[field]
        if changed:
            changes.append({'register': name, 'id': identity(row), 'definition_changes': changed,
                            'execution_fields_preserved': True,
                            'evidence_disposition': 'REVALIDATE_IF_REFERENCED; prior evidence and status retained'})
    return merged_fields, rows, changes

def write_register(path, fields, rows):
    rows = [dict(row) for row in rows]
    old_fields, old_rows = [], []
    if path.exists():
        with path.open(encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream)
            old_fields, old_rows = reader.fieldnames, list(reader)
    fields, rows, changes = merge_rows(path.name, list(fields), rows, old_fields, old_rows)
    if changes:
        report = path.parent / 'DEFINITION-RECONCILIATION.json'
        history = json.loads(report.read_text(encoding='utf-8')) if report.exists() else []
        history.extend(changes)
        report.write_text(json.dumps(history, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    with path.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
