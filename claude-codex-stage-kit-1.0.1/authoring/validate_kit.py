"""Verify authored inventories, context, navigation and preserved source bytes."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PLAYBOOK = ROOT / 'playbook'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return path.read_text(encoding='utf-8')


def main():
    checks = []
    def check(name, errors, details=None):
        checks.append({'check': name, 'status': 'FAIL' if errors else 'PASS', 'errors': errors, 'details': details or {}})
    (ROOT / 'VALIDATION-REPORT.md').write_text('# Validation in progress\n', encoding='utf-8')
    identity = json.loads(read(ROOT / 'KIT-IDENTITY.json'))
    stages = json.loads(read(PLAYBOOK / 'registers/CATALOG.json'))['stages']
    expected = {}
    for s in stages:
        d = ROOT / ('engineering' if s['id'][0] == 'E' else 'ui') / f"{s['id'][0]}{int(s['id'][1:]):02d}"
        expected[s['id']] = (d, s, None)
        for t in s['substages']:
            expected[t['id']] = (d / t['id'], s, t)
    errors = []
    for prefix, total in [('E', 19), ('U', 19)]:
        ids = [s['id'] for s in stages if s['id'].startswith(prefix)]
        if set(ids) != {prefix + str(n) for n in range(total)}:
            errors.append('Wrong stage IDs: ' + prefix)
    if len(expected) != 265:
        errors.append('Expected 265 scopes')
    if sha(PLAYBOOK / 'registers/CATALOG.json') != identity['catalog_sha256']:
        errors.append('Pinned catalog identity mismatch')
    check('complete_38_stage_227_substage_inventory', errors, {'scopes': len(expected)})

    lensmap = {}
    errors = []
    for name in ['engineering-review-lenses.json', 'ui-review-lenses.json']:
        for lens in json.loads(read(ROOT / 'authoring' / name))['stages']:
            if lens['id'] in lensmap:
                errors.append('Duplicate lens: ' + lens['id'])
            lensmap[lens['id']] = lens
            for key, minimum in [('review_focus', 5), ('failure_probes', 4), ('fix_boundaries', 3), ('handoff_emphasis', 3), ('evidence_expected', 3)]:
                if len(lens[key]) < minimum or any(not isinstance(x, str) or len(x) < 30 for x in lens[key]):
                    errors.append('Insufficient lens detail: ' + lens['id'] + ':' + key)
    if set(lensmap) != {s['id'] for s in stages}:
        errors.append('Lens stage coverage mismatch')
    check('stage_specific_review_lenses', errors, {'stages': len(lensmap)})

    errors = []
    hashes = {'CLAUDE-REVIEW-PROMPT.md': set(), 'CODEX-IMPLEMENTATION-PROMPT.md': set()}
    scenario_count = screen_count = 0
    required = ['CLAUDE-REVIEW-PROMPT.md', 'CODEX-IMPLEMENTATION-PROMPT.md', 'SESSION-HANDOFF.md', 'CONTEXT-CHECKLIST.md', 'CONTEXT-MANIFEST.json']
    for ident, (d, stage, task) in expected.items():
        for name in required:
            if not (d / name).is_file():
                errors.append('Missing ' + (d / name).relative_to(ROOT).as_posix())
        for name in hashes:
            if not (d / name).is_file():
                continue
            value = read(d / name)
            hashes[name].add(sha(d / name))
            if not value.startswith('# ' + ident + ' —'):
                errors.append('Wrong scope header: ' + ident + '/' + name)
            for key in ['review_focus', 'failure_probes', 'fix_boundaries', 'evidence_expected', 'handoff_emphasis']:
                if any(item not in value for item in lensmap[stage['id']][key]):
                    errors.append('Lens text lost: ' + ident + '/' + name + ':' + key)
            for phrase in ['NOT_RUN', 'NOT_APPLIED', 'NOT_SAVED', 'demo UI', 'Both Claude and Codex', 'SESSION-HANDOFF.md', 'actual application repository']:
                if phrase not in value:
                    errors.append('Prompt contract lost: ' + ident + '/' + name + ':' + phrase)
            if task:
                for heading in ['Parent-stage review context', 'Parent-stage failure probes', 'Parent-stage repair boundaries', 'Parent-stage evidence and continuity context']:
                    if '## '+heading+' (apply only where it intersects this substage)' not in value:
                        errors.append('Unscoped parent-stage material: '+ident+'/'+name+':'+heading)
                if 'Parent-stage context does not expand this assignment.' not in value:
                    errors.append('Missing substage boundary explanation: '+ident+'/'+name)
                for field in ['deliverables', 'steps', 'tests', 'ui_handoff']:
                    for item in task.get(field, []):
                        if item not in value and item.replace('|', '\\|').replace('\n', ' ') not in value:
                            errors.append('Task text lost: ' + ident + '/' + name + ':' + field)
                for i, s in enumerate(task.get('screens', []), 1):
                    if f'{ident}-SC{i:02d}' not in value:
                        errors.append('Screen ID lost: ' + ident)
                    for field, item in s.items():
                        values = item if isinstance(item, list) else [item]
                        if any(str(v) not in value for v in values):
                            errors.append('Screen content lost: ' + ident + ':' + s['name'] + ':' + field)
            else:
                for child in stage['substages']:
                    if child['id'] not in value or child['summary'] not in value:
                        errors.append('Stage child inventory lost: ' + ident)
        handoff = read(d / 'SESSION-HANDOFF.md')
        for i in range(1, 23):
            if f'## {i}. ' not in handoff:
                errors.append('Handoff section lost: ' + ident + ':' + str(i))
        if task:
            scenario_count += len(task['tests'])
            screen_count += len(task.get('screens', []))
            for i, value in enumerate(task['tests'], 1):
                if f'{ident}-AC{i:02d}' not in handoff or value.replace('|', '\\|').replace('\n', ' ') not in handoff:
                    errors.append('Handoff acceptance scenario lost: ' + ident + ':' + str(i))
            for i in range(1, len(task.get('screens', [])) + 1):
                if f'{ident}-SC{i:02d}' not in handoff:
                    errors.append('Handoff screen lost: ' + ident)
    for name, values in hashes.items():
        if len(values) != len(expected):
            errors.append('Duplicate or missing prompts: ' + name)
    check('dedicated_prompts_detailed_handoffs_and_exact_task_content', errors,
          {'prompts_per_agent': len(expected), 'handoffs': len(expected), 'acceptance_scenarios': scenario_count, 'screen_contracts': screen_count})

    errors = []
    with (PLAYBOOK / 'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig', newline='') as f:
        sources = {r['doc_id']: r for r in csv.DictReader(f)}
    for ident, (d, s, task) in expected.items():
        manifest = json.loads(read(d / 'CONTEXT-MANIFEST.json'))
        if manifest['scope_id'] != ident or manifest['demo_inputs_used']:
            errors.append('Wrong context identity: ' + ident)
        ids = set(s['sources']) | {'00-README', 'spec/ERRATA-V4.4', 'spec/agent_payment_platform_authoritative_v4_4_Final'}
        ids.update((task or s).get('mapped_source_ids', []))
        for t in ([task] if task else s['substages']):
            ids.update(t['sources'])
        if ids != {x['doc_id'] for x in manifest['sources']}:
            errors.append('Source set mismatch: ' + ident)
        for item in manifest['sources']:
            actual = (d / item['path']).resolve()
            expected_path = (PLAYBOOK / 'reference/baseline-2.1.0' / sources[item['doc_id']]['source_path']).resolve()
            if actual != expected_path or not actual.is_file() or sha(actual) != item['sha256']:
                errors.append('Invalid source context: ' + ident + ':' + item['doc_id'])
        for value in manifest['required_context']:
            p = (d / value).resolve()
            if not p.is_relative_to(ROOT.resolve()) or not p.is_file():
                errors.append('Invalid context file: ' + ident + ':' + value)
        if not any(x.endswith('LIVE-RECORDS-GUIDE.md') for x in manifest['required_context']):
            errors.append('Missing live vocabulary: ' + ident)
        if not any(x.endswith('/PROMPT.md') for x in manifest['required_context']):
            errors.append('Missing original work prompt: ' + ident)
    check('all_context_manifests_and_source_hashes', errors, {'contexts': len(expected), 'source_documents': len(sources)})

    errors = []
    with (PLAYBOOK / 'PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig', newline='') as f:
        reference_files = list(csv.DictReader(f))
    for row in reference_files:
        p = PLAYBOOK / row['path']
        if not p.is_file() or p.stat().st_size != int(row['bytes']) or sha(p) != row['sha256']:
            errors.append('Reference drift: ' + row['path'])
    for ident, row in sources.items():
        p = PLAYBOOK / 'reference/baseline-2.1.0' / row['source_path']
        if not p.is_file() or sha(p) != row['sha256']:
            errors.append('Baseline drift: ' + ident)
    check('pinned_playbook_and_160_original_sources_preserved', errors, {'playbook_manifest_files_excluding_self': len(reference_files), 'live_source_documents': len(sources)})

    errors = []
    links = 0
    files = [p for p in ROOT.rglob('*.md') if PLAYBOOK not in p.parents and 'execution-evidence' not in p.relative_to(ROOT).parts]
    for p in files:
        value = read(p)
        if '\ufffd' in value:
            errors.append('Replacement character: ' + p.relative_to(ROOT).as_posix())
        for target in re.findall(r'(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)', value):
            target = target.strip('<>')
            if target.startswith(('http://', 'https://', 'mailto:', '#')):
                continue
            links += 1
            base = unquote(target.split('#', 1)[0])
            dest = (p.parent / base).resolve()
            if not dest.is_relative_to(ROOT.resolve()) or not dest.exists():
                errors.append(p.relative_to(ROOT).as_posix() + ' -> ' + target)
            if 'interactive-demo' in dest.parts:
                errors.append('Rejected demo dependency: ' + target)
    check('authored_markdown_links_and_encoding', errors, {'authored_markdown_files': len(files), 'local_links_checked': links})

    errors = []
    continuity = read(ROOT / 'CONTINUITY-REGISTER.md')
    for ident in expected:
        if f'| {ident} |' not in continuity:
            errors.append('Continuity row absent: ' + ident)
    if identity['application_implementation_audited'] or identity['application_tests_executed'] or identity['demo_inputs_used']:
        errors.append('False identity assertion')
    preservation_path = ROOT / 'LIVE-RECORDS-PRESERVATION.json'
    if not preservation_path.exists():
        errors.append('Live-record rebuild-preservation check not performed')
    else:
        preservation = json.loads(read(preservation_path))
        if preservation.get('result') != 'PASS' or preservation.get('existing_live_files') != 268:
            errors.append('Live-record preservation failed/incomplete')
        if preservation.get('builder_sha256') != sha(ROOT/'authoring/build_kit.py'):
            errors.append('Preservation evidence is stale for this builder')
        for name,digest in (preservation.get('live_sha256',{}) | preservation.get('additional_sha256',{})).items():
            if not (ROOT/name).is_file() or sha(ROOT/name)!=digest:
                errors.append('Preservation evidence needs rerun: '+name)
    check('continuity_inventory_and_live_record_preservation_evidence', errors,
          {'runtime_claims_audited': False, 'application_tests_run_by_validator': False})

    report = {'kit_version': '1.0.1', 'checked_at_utc': datetime.now(timezone.utc).isoformat(),
              'result': 'FAIL' if any(c['status'] == 'FAIL' for c in checks) else 'PASS',
              'checks': checks, 'counts': identity['counts'],
              'limitations': ['Structural, context, content-retention and byte-integrity checks only.',
                              'No application code, runtime behavior, provider integration or actual stage completion was audited.',
                              'This validator runs no application tests; retained live records carry their own execution evidence and limits.',
                              'Prompts and multi-model agreement cannot prove semantic completeness or software correctness.',
                              'Existing playbook internal links and prose are preserved source material; authored kit links are checked separately.',
                              'Live status truth and evidence freshness require review at the actual application revision.']}
    (ROOT / 'VALIDATION-RESULTS.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    content = '# Session kit validation\n\n**' + report['result'] + '** — mechanical documentation checks only.\n\n'
    content += '| Check | Result |\n| --- | --- |\n' + '\n'.join('| ' + c['check'] + ' | ' + c['status'] + ' |' for c in checks)
    content += '\n\n## Limits\n\n' + '\n'.join('- ' + x for x in report['limitations'])
    content += '\n\nDetailed diagnostics: [VALIDATION-RESULTS.json](VALIDATION-RESULTS.json).\n'
    (ROOT / 'VALIDATION-REPORT.md').write_text(content, encoding='utf-8')
    print(json.dumps({'result': report['result'], 'checks': len(checks), 'failed': [c for c in checks if c['status'] == 'FAIL'], 'counts': identity['counts']}, indent=2))
    if report['result'] != 'PASS':
        sys.exit(1)


if __name__ == '__main__':
    main()
