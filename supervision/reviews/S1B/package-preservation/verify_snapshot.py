"""S1B independent read-only snapshot checks. Writes only beneath this file's directory."""
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone
import csv, difflib, hashlib, io, json, stat, zipfile

ROOT = Path(r'C:\Users\Kidus\Documents\ChatGPT\Lapay')
OUT = Path(__file__).resolve().parent
EXPECTED = {
 'LalaPay-Implementation-Playbook-1.0.1.zip':'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b',
 'LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip':'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d',
 'LalaPay-2.1.0-Updated-Documentation.zip':'5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552'}
KEYS = {'WORK-PACKAGES.csv': ('task_id',), 'ACCEPTANCE-SCENARIOS.csv': ('test_id',),
 'SCREEN-INVENTORY.csv': ('screen_id',), 'SOURCE-DOCUMENTS.csv': ('doc_id',),
 'SOURCE-SECTIONS.csv': ('section_id',), 'SOURCE-UNITS.csv': ('unit_id',),
 'NAMED-RACES.csv': ('race_id',), 'FINANCIAL-FLOWS.csv': ('flow_id',),
 'MODULE-OWNERSHIP.csv': ('module',), 'DEPENDENCIES.csv': ('node','depends_on','edge_type')}
LIVE = {'status','review_status','requirement_classification','assigned_person','estimate','accountable_role',
 'implementation_evidence','test_evidence','review_evidence','enablement_evidence','owner_review','implemented_by',
 'verified_by','disposition_reason','test_location','command','build_id','environment','result_artifact',
 'reviewer','implementation_owner','command_handler','migration','invariants','race_evidence','implementation_path'}
sha = lambda b:hashlib.sha256(b).hexdigest()
inputs, results, errors = {}, {}, []

def read(path):
    data=path.read_bytes()
    inputs[path.relative_to(ROOT).as_posix()]= {'bytes':len(data),'sha256':sha(data)}
    return data

def check(ok, message):
    if not ok: errors.append(message)

def csvrows(data): return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'), newline='')))

archives={}
for name,expected in EXPECTED.items():
    raw=read(ROOT/'outputs'/name)
    check(sha(raw)==expected, 'Archive hash mismatch '+name)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist()
        unsafe=[]
        for info in z.infolist():
            p=PurePosixPath(info.filename)
            mode=(info.external_attr>>16)&0xffff
            if (p.is_absolute() or '..' in p.parts or '\\' in info.filename or ':' in info.filename
                or not p.parts or stat.S_ISLNK(mode)
                or any(part.endswith((' ','.')) for part in p.parts)):
                unsafe.append(info.filename)
        check(not unsafe, 'Unsafe ZIP members '+name+': '+str(unsafe))
        check(len(names)==len(set(names)), 'Duplicate ZIP members '+name)
        check(len(names)==len(set(n.casefold() for n in names)), 'Case-colliding ZIP members '+name)
        check(z.testzip() is None, 'CRC failure '+name)
        prefix='' if name.startswith('LalaPay-2.') else name[:-4]+'/'
        check(all(n.startswith(prefix) for n in names),'Unexpected archive root '+name)
        entries={n[len(prefix):]:z.read(n) for n in names if not n.endswith('/')}
    archives[name]=entries
    detail={'sha256':sha(raw),'member_count':len(entries),'unsafe_members':unsafe,'crc':'PASS', 'hash_matches_request':sha(raw)==expected}
    manifest_name='PACKAGE-CONTENTS-SHA256.csv'
    if manifest_name in entries:
        manifest=csvrows(entries[manifest_name]); paths=[r['path'] for r in manifest]
        check(len(paths)==len(set(paths)), 'Duplicate manifest rows '+name)
        check(set(paths)==set(entries)-{manifest_name},'Manifest set mismatch '+name)
        mismatches=[r['path'] for r in manifest if r['path'] not in entries or sha(entries[r['path']])!=r['sha256'] or len(entries[r['path']])!=int(r['bytes'])]
        check(not mismatches,'Manifest byte/hash mismatch '+name+': '+str(mismatches))
        detail.update(manifest_rows=len(manifest), manifest_mismatches=mismatches)
    results.setdefault('archives',{})[name]=detail

play=archives['LalaPay-Implementation-Playbook-1.0.1.zip']
kit=archives['LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip']
source=archives['LalaPay-2.1.0-Updated-Documentation.zip']
embedded={n[len('playbook/'):]:v for n,v in kit.items() if n.startswith('playbook/')}
check(play==embedded,'Standalone/embedded Playbook difference')
results['embedded_playbook']={'members':len(embedded),'exact_bytes':play==embedded}
for name,entries in [('standalone',play),('embedded',embedded)]:
    frozen={n[len('reference/baseline-2.1.0/'):]:v for n,v in entries.items() if n.startswith('reference/baseline-2.1.0/')}
    check(frozen==source,'Actual source ZIP baseline mismatch '+name)
    results.setdefault('source_baselines',{})[name]={'members':len(frozen),'matches_actual_source_zip':frozen==source}
documentation={p.relative_to(ROOT/'documentation').as_posix():read(p) for p in (ROOT/'documentation').rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'}
check(documentation==source,'Workspace documentation differs from actual source ZIP')
results['source_baselines']['workspace']={'members':len(documentation),'matches_actual_source_zip':documentation==source}

before_raw=read(ROOT/'evidence/documentation-1.0.1/before-sha256.json')
before=json.loads(before_raw)
preservation={}
for root, entries in before['roots'].items():
    mismatch=[]
    for rel,digest in entries.items():
        p=ROOT/root/rel
        if not p.is_file() or sha(read(p))!=digest: mismatch.append(rel)
    check(not mismatch,'Pre-existing files changed '+root+': '+str(mismatch))
    preservation[root]={'files_checked':len(entries),'mismatches':mismatch}
results['preexisting_files']={'baseline_recorded_at_utc':before['recorded_at_utc'],'total_checked':sum(len(e) for e in before['roots'].values()),'roots':preservation}

oldkit=ROOT/'claude-codex-stage-kit-1.0.0'
live=sorted(list(oldkit.glob('engineering/**/SESSION-HANDOFF.md'))+list(oldkit.glob('ui/**/SESSION-HANDOFF.md'))+[oldkit/name for name in ['CONTINUITY-REGISTER.md','FINDINGS-REGISTER.md','SUGGESTIONS-AND-DECISIONS.md']])
history=[]
for path in live:
    key=path.relative_to(oldkit).as_posix(); old=read(path); new=kit.get(key,b'')
    if new==old: kind='EXACT'
    elif new.startswith(old): kind='EXACT_BYTE_PREFIX_APPEND'
    elif new.rstrip().startswith(old.rstrip()): kind='TRAILING_WHITESPACE_NORMALIZED_APPEND'
    elif new.replace(b'\r\n',b'\n').rstrip().startswith(old.replace(b'\r\n',b'\n').rstrip()): kind='NEWLINE_NORMALIZED_APPEND'
    else: kind='HISTORY_CHANGED'; check(False,'Archived kit historical content changed '+key)
    if kind!='EXACT':
        diff=''.join(difflib.unified_diff(old.decode('utf-8').replace('\r\n','\n').splitlines(True),new.decode('utf-8').replace('\r\n','\n').splitlines(True),fromfile='stable-1.0.0/'+key,tofile='archive-1.0.1/'+key))
        (OUT/('history-diff-'+key.replace('/','__')+'.txt')).write_text(diff,encoding='utf-8')
    history.append({'path':key,'old_bytes':len(old),'old_sha256':sha(old),'new_bytes':len(new),'new_sha256':sha(new),'preservation':kind})
results['kit_live_history']={'total':len(history),'counts':{kind:sum(r['preservation']==kind for r in history) for kind in sorted(set(r['preservation'] for r in history))},'records':history}

sets={}
for name,keys in KEYS.items():
    old=csvrows(read(ROOT/'implementation-playbook-1.0.0/registers'/name))
    new=csvrows(play['registers/'+name])
    def index(rows):return {tuple(r[k] for k in keys):r for r in rows}
    a,b=index(old),index(new)
    check(len(a)==len(old) and len(b)==len(new),'Duplicate CSV ID '+name)
    check(set(a)==set(b),'Stable ID set changed '+name)
    mismatches=[]; preserved_fields=set(); cells=0
    for identity,row in a.items():
        for field in LIVE & row.keys():
            cells+=1;preserved_fields.add(field)
            if b.get(identity,{}).get(field)!=row[field]:mismatches.append({'id':identity,'field':field})
    check(not mismatches,'CSV live fields changed '+name+': '+str(mismatches))
    sets[name]={'old_rows':len(old),'new_rows':len(new),'unique_ids':len(a),'live_fields':sorted(preserved_fields),'live_cells_checked':cells,'mismatches':mismatches}
    if name=='SOURCE-UNITS.csv':
        immutable=['text','text_sha256','start_line','end_line','doc_id','section_id']
        mismatch=[{'id':identity,'field':field} for identity,row in a.items() for field in immutable if b.get(identity,{}).get(field)!=row[field]]
        check(not mismatch,'Source units identity/text changed')
        bad_hash=[r['unit_id'] for r in new if sha(r['text'].encode())!=r['text_sha256']]
        check(not bad_hash,'Source unit text hash mismatch')
        results['source_units']={'units':len(new),'identity_and_text_fields':immutable,'changed_fields':mismatch,'bad_text_hashes':bad_hash}
results['stable_csv_sets']=sets

# Bind all supplied reports and request as evidence without treating their verdicts as proof.
for rel in ['supervision/requests/S1A/S1A-REQ-001.md','evidence/documentation-1.0.1/preservation-before-reconciliation.json','evidence/documentation-1.0.1/final-release-verification.json','work/release-1.0.1/check_preservation.py','work/release-1.0.1/reconcile_and_assemble.py','work/release-1.0.1/verify_release.py']:
    read(ROOT/rel)
results['review']={'id':'S1B-PKG-001','timestamp_utc':datetime.now(timezone.utc).isoformat(),'result':'FAIL' if errors else 'PASS','errors':errors,'scope':'Package/preservation checks, not application or semantic stage acceptance','prior_release_2_0_0_comparison':'NOT_RUN'}
(OUT/'snapshot-check-results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
(OUT/'input-hashes.json').write_text(json.dumps(inputs,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in results.items() if k not in ['kit_live_history','stable_csv_sets']},indent=2))
print('Live kit history:',results['kit_live_history']['counts'])
print('Stable register sets:',{k:v['unique_ids'] for k,v in sets.items()})
raise SystemExit(bool(errors))
