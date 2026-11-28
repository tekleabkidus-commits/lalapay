"""Read fixed ZIP bytes in memory; independently check F002-F004 content only."""
from __future__ import annotations
import csv
import difflib
import hashlib
import io
import json
import posixpath
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
SPEC = 'spec/agent_payment_platform_authoritative_v4_4_Final'
GLOBALS = ['00-README', 'spec/ERRATA-V4.4', SPEC]
OLD_HEADINGS = ['Stage-specific review focus', 'Failure probes that must be considered',
    'Scope-specific repair boundaries', 'Required evidence and continuity emphasis']
NEW_HEADINGS = ['Parent-stage review context (apply only where it intersects this substage)',
    'Parent-stage failure probes (apply only where it intersects this substage)',
    'Parent-stage repair boundaries (apply only where it intersects this substage)',
    'Parent-stage evidence and continuity context (apply only where it intersects this substage)']
OWN_HEADINGS = ['Required deliverables to inspect or produce', 'Required implementation behavior to check',
    'Required acceptance outcomes', 'Work-package boundary', 'UI and integration handoff']
DISCLAIMER = 'Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.'
EXPECTED = {'LalaPay-Implementation-Playbook-1.0.1.zip': 'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b',
    'LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip': 'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d'}
archive_bytes = {}
archive_objects = {}
entry_bytes = {}
old_inputs = {}
started = datetime.now(timezone.utc).isoformat()

def sha(data): return hashlib.sha256(data).hexdigest()
def normalized(text): return '\n'.join(text.splitlines())
def compact(text): return '\n'.join(line.strip() for line in text.splitlines() if line.strip())
def zread(kind, rel):
    key = 'LalaPay-' + ('Implementation-Playbook' if kind == 'PB' else 'Claude-Codex-Stage-Kit') + '-1.0.1'
    entry = key + '/' + rel
    cachekey = key + '.zip::' + entry
    if cachekey not in entry_bytes:
        entry_bytes[cachekey] = archive_objects[key + '.zip'].read(entry)
    return normalized(entry_bytes[cachekey].decode('utf-8-sig'))
def oldread(rel):
    p = ROOT / 'claude-codex-stage-kit-1.0.0' / rel
    if p not in old_inputs: old_inputs[p] = p.read_bytes()
    return normalized(old_inputs[p].decode('utf-8-sig'))
def section(text, title):
    m = re.search(r'^## ' + re.escape(title) + r'\s*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    if not m: raise ValueError('Missing heading: ' + title)
    return m.group(1).strip()
def headings(text): return re.findall(r'^## (.+)$', text, re.M)
def changed_lines(a, b):
    ops = difflib.SequenceMatcher(None, a.splitlines(), b.splitlines()).get_opcodes()
    return sum(i2-i1 for op, i1, i2, j1, j2 in ops if op != 'equal')
def global_rows(kind, rel, heading):
    body = section(zread(kind, rel), heading)
    failures = []
    root = 'LalaPay-' + ('Implementation-Playbook' if kind == 'PB' else 'Claude-Codex-Stage-Kit') + '-1.0.1'
    entries = set(archive_objects[root+'.zip'].namelist())
    for g in GLOBALS:
        rows = [line for line in body.splitlines() if line.startswith('| ' + g + ' |')]
        if len(rows) != 1:
            failures.append([g, 'row_count', len(rows)])
            continue
        links = re.findall(r'\]\(([^)]+)\)', rows[0])
        if not links:
            failures.append([g, 'missing direct link'])
        for target in links:
            target = unquote(urlsplit(target).path)
            resolved = posixpath.normpath(posixpath.join(root, posixpath.dirname(rel), target))
            if resolved not in entries:
                failures.append([g, 'broken global source link', target])
    return failures

for name, expected in EXPECTED.items():
    data = (ROOT/'outputs'/name).read_bytes()
    if sha(data) != expected: raise SystemExit('Wrong snapshot: ' + name)
    archive_bytes[name] = data
    archive_objects[name] = ZipFile(io.BytesIO(data))
catalog = json.loads(zread('PB', 'registers/CATALOG.json'))
scenarios = list(csv.DictReader(io.StringIO(zread('PB','registers/ACCEPTANCE-SCENARIOS.csv'))))
screen_count = len(list(csv.DictReader(io.StringIO(zread('PB','registers/SCREEN-INVENTORY.csv')))))
counts = json.loads(zread('PB', 'registers/LIBRARY-COUNTS.json'))
identity = json.loads(zread('KIT', 'KIT-IDENTITY.json'))
errors = []
role_rows = []
f4_rows = []
stage_scope_headings = Counter()
substage_scope_headings = Counter()
for stage in catalog['stages']:
    base = ('ui' if stage['id'][0] == 'U' else 'engineering') + '/' + stage['id'][0] + stage['id'][1:].zfill(2)
    for node in [stage]+stage['substages']:
        sub = '.' in node['id']
        folder = base + ('/' + node['id'] if sub else '')
        texts = []
        for role in ['CLAUDE-REVIEW-PROMPT.md','CODEX-IMPLEMENTATION-PROMPT.md']:
            rel = folder+'/'+role
            text = zread('KIT', rel)
            texts.append(text)
            heading_list = headings(text)
            if sub:
                for h in NEW_HEADINGS:
                    substage_scope_headings[h] += heading_list.count(h)
                    if heading_list.count(h) != 1: errors.append(['F002', rel, 'new heading count', h])
                if any(h in heading_list for h in OLD_HEADINGS): errors.append(['F002', rel, 'old scope heading remains'])
                if text.count(DISCLAIMER) != 1: errors.append(['F002', rel, 'scope disclaimer count'])
                old = oldread(rel)
                for oldh, newh in zip(OLD_HEADINGS, NEW_HEADINGS):
                    body = section(text, newh).replace(DISCLAIMER, '')
                    if compact(body) != compact(section(old, oldh)): errors.append(['F002', rel, 'parent constraints changed', oldh])
                for h in OWN_HEADINGS:
                    if compact(section(text, h)) != compact(section(old, h)): errors.append(['F002', rel, 'owned scope changed', h])
            else:
                for h in OLD_HEADINGS:
                    stage_scope_headings[h] += heading_list.count(h)
                    if heading_list.count(h) != 1: errors.append(['F002',rel,'stage heading missing',h])
                if any(h in heading_list for h in NEW_HEADINGS) or DISCLAIMER in text:
                    errors.append(['F002', rel, 'substage limitation leaked into stage prompt'])
            failures = global_rows('KIT', rel, 'Required source files')
            if failures: errors.append(['F004', rel, failures])
        raw_diffs = changed_lines(*texts)
        neutral = [t.replace('CLAUDE-REVIEW-PROMPT.md','ROLE-PROMPT.md').replace('CODEX-IMPLEMENTATION-PROMPT.md','ROLE-PROMPT.md') for t in texts]
        role_rows.append({'id': node['id'], 'raw_changed_lines': raw_diffs, 'changed_lines_after_child_link_normalization': changed_lines(*neutral)})
        for filename, h in [('README.md', 'Governing source documents' if sub else 'Detailed source coverage'),
                            ('PROMPT.md', 'Required source reading' if sub else 'Global source authority')]:
            rel = folder+'/'+filename
            failures = global_rows('PB', rel, h)
            f4_rows.append({'id': node['id'], 'file': filename, 'global_source_rows': 3-len({f[0] for f in failures}), 'failures': failures})
            if failures: errors.append(['F004',rel,failures])

scenario_counts = Counter(r['scenario'] for r in scenarios)
duplicate_groups = [{'text': text, 'instances': n} for text,n in scenario_counts.items() if n>1]
ui_tasks = {r['task_id'] for r in scenarios if r['task_id'].startswith('U')}
floor_instances = {suffix: [r for r in scenarios if r['task_id'].startswith('U') and r['test_id'].endswith(suffix)] for suffix in ['-AC04','-AC05']}
f3actual = {'shared_scope_templates': len(role_rows), 'paired_role_variants': 2,
    'acceptance_scenarios': len(scenarios), 'acceptance_unique_texts': len(scenario_counts),
    'repeated_scenario_templates': len(duplicate_groups), 'repeated_template_instances': sum(g['instances'] for g in duplicate_groups),
    'screen_contracts': screen_count}
for key, value in f3actual.items():
    if key in counts and counts[key] != value: errors.append(['F003','LIBRARY-COUNTS.json',key,counts[key],value])
    if identity['counts'].get(key) != value: errors.append(['F003','KIT-IDENTITY.json',key,identity['counts'].get(key),value])
pb_readme = zread('PB','README.md')
kit_readme = zread('KIT','README.md')
claims = {'PB_README_reuse_section': section(pb_readme, 'Reuse and separately recorded evidence'),
    'KIT_README_reuse_section': section(kit_readme, 'Template reuse and evidence granularity'),
    'PB_release_notes': zread('PB', 'RELEASE-NOTES.md'),
    'KIT_release_notes': zread('KIT', 'RELEASE-NOTES.md')}
if not all(w in claims['PB_README_reuse_section'] for w in ['1244 scenario instances','1042 exact distinct scenario texts','102 UI substages','204 instances','own stable test ID']):
    errors.append(['F003','PB_README','disclosure missing expected counts or separate evidence'])
if not all(w in claims['KIT_README_reuse_section'] for w in ['265 shared scope templates','1,244 scenario instances','1,042 exact distinct texts','102 substages (204 instances)','Every stable test ID still needs separate evidence']):
    errors.append(['F003','KIT_README','disclosure missing expected counts or separate evidence'])
anchors = {}
for kind,rel,terms in [('PB','README.md',['## Reuse','scenario instances']),('KIT','README.md',['## Template reuse','paired role variants','scenario instances']),
    ('KIT','engineering/E07/E7.04/CLAUDE-REVIEW-PROMPT.md',NEW_HEADINGS+[DISCLAIMER]),
    ('PB','engineering/E07/E7.04/README.md',['## Governing source documents','## Mapped section review queue']+['| '+g+' |' for g in GLOBALS]),
    ('PB','engineering/E00/PROMPT.md',['## Global source authority']+['| '+g+' |' for g in GLOBALS])]:
    text = zread(kind,rel)
    anchors[kind+'::'+rel] = {term:[i for i,line in enumerate(text.splitlines(),1) if term in line] for term in terms}
stable_archives = all((ROOT/'outputs'/name).read_bytes()==data for name,data in archive_bytes.items())
stable_old = all(p.read_bytes()==data for p,data in old_inputs.items())
if not stable_archives or not stable_old: errors.append(['SNAPSHOT','input changed'])
entry_manifest = ''.join(f'{sha(data)}  {name}\n' for name,data in sorted(entry_bytes.items()))
entry_manifest += ''.join(f'{sha(data)}  {p.relative_to(ROOT).as_posix()}\n' for p,data in sorted(old_inputs.items()))
(OUT/'S1B-F234-001-SHA256.txt').write_text(entry_manifest,encoding='utf-8',newline='\n')
result = {'review_id':'S1B-F234-001','request':'S1A-REQ-001','started_utc':started,'finished_utc':datetime.now(timezone.utc).isoformat(),
    'archive_sha256':EXPECTED,'stable_archives_at_end':stable_archives,'stable_old_prompt_inputs_at_end':stable_old,
    'entry_manifest_sha256':sha(entry_manifest.encode()),'archive_entry_count_inspected':len(entry_bytes),'historical_prompt_count':len(old_inputs),
    'script_sha256':sha(Path(__file__).read_bytes()),'errors':errors,'disposition':'PASS F002-F004 bounded content review' if not errors else 'FAIL',
    'F002':{'substage_count':227,'roles':2,'substage_heading_counts':dict(substage_scope_headings),'stage_heading_counts':dict(stage_scope_headings),
        'parent_lenses_compared_to_1_0_0':227*2*4,'owned_scope_sections_compared_to_1_0_0':227*2*len(OWN_HEADINGS)},
    'F003':{'actual':f3actual,'ui_substages':len(ui_tasks),'ui_floor_counts':{k:len(v) for k,v in floor_instances.items()},
        'ui_floor_distinct_texts':{k:len({r['scenario'] for r in v}) for k,v in floor_instances.items()},'duplicates':duplicate_groups,
        'raw_role_changed_line_distribution':dict(Counter(str(r['raw_changed_lines']) for r in role_rows)),
        'neutral_role_changed_line_distribution':dict(Counter(str(r['changed_lines_after_child_link_normalization']) for r in role_rows)),
        'claims':claims},
    'F004':{'standalone_files_checked':len(f4_rows),'standalone_global_rows_checked':len(f4_rows)*3,'kit_prompt_files_checked':len(role_rows)*2,'kit_prompt_global_rows_checked':len(role_rows)*2*3,'failures':[r for r in f4_rows if r['failures']]},
    'line_anchors':anchors,
    'command':'C:\\Python314\\python.exe -B supervision\\reviews\\S1B\\historical-findings\\verify_f234_snapshot.py',
    'limits':['No ZIP extraction, builder/generator/validator execution, runtime tests, application changes or live-record inspection.',
        'F001 semantic mapping and full package preservation/mechanical review belong to other reviewers.',
        'Global source links are checked for direct presence and target existence, not full baseline semantic correctness.',
        'Historical prompt comparison ignores blank lines and leading/trailing line whitespace; all source requirements text must otherwise match.',
        'Role pairs use legacy archived Claude/Codex filenames; active reviewer role remains current user-authorized Codex B.']}
(OUT/'S1B-F234-001-results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:result[k] for k in ['review_id','disposition','archive_entry_count_inspected','historical_prompt_count','entry_manifest_sha256','errors','F002','F004']},indent=2))
print(json.dumps({'F003_actual':f3actual,'role_diff_distribution':result['F003']['neutral_role_changed_line_distribution']},indent=2))
if errors: raise SystemExit(1)
