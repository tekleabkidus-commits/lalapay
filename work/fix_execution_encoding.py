"""Repair only confirmed mojibake bytes; preserve prior immutable snapshots."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
changed=[]
for rel in ['delivery/engineering/E00/EXECUTION.md','delivery/engineering/E00/E0.02/EXECUTION.md']:
    path=ROOT/rel;before=path.read_bytes();after=before
    for good in ['—','§','–']:
        bad=good.encode('utf-8').decode('cp1252').encode('utf-8')
        after=after.replace(bad,good.encode('utf-8'))
    assert after!=before
    path.write_bytes(after)
    changed.append({'path':rel,'before_sha256':sha(before),'repaired_sha256':sha(after),
        'rule':'Replace only UTF-8 bytes of cp1252-misdecoded em dash, section sign and en dash; all other bytes identical.'})
entry='''\n\n## EXEC-20260909-A04 — SUP-R001 encoding repair and combined documentation retest

Confirmed P3 SUP-R001 from supervision/reviews/LEAD/SUP-R001-execution-encoding.md affects REQ-003 documentation only. Python snapshot_e002.py read UTF-8 entry text with the Windows default encoding; the source entry itself was correct. Writer now specifies encoding='utf-8'; related catalog readers also specify UTF-8. Only the exact malformed em dash, section-sign and en-dash byte sequences in the E0/E0.02 A02 entries were corrected. Prior REQ-003 and REQ-004 snapshot bytes retain the original text and identities; no historical test result changed.

This same retest includes the A03 repairs for S1B-DOC-002-F01 (all12 exact UI handoff obligations with ownership and closure evidence) and S1B-DOC-002-F02 (item-level partial/proposal qualifications). REQ-004 was frozen before the lead finding arrived and was not dispatched; it remains a retained intermediate documentation snapshot. Current combined repair snapshot is S1A-REQ-005. All three findings are FIXED_PENDING_B_RETEST. Application behavior/tests are unchanged by this text repair; no redundant application test run is claimed. UTF-8, exact handoff text, prior snapshots and archive identities are checked in execution-doc-repair-validation.json.

Next action: B independently checks this documentation snapshot while REQ-003 application review continues; S1A continues E0.03 outside both fixed scopes. Current application state and remaining stage gates remain as documented, with acceptance NOT_GRANTED.
'''
for path in (ROOT/'delivery/engineering/E00').rglob('EXECUTION.md'):
    with path.open('a',encoding='utf-8') as f:f.write(entry)
catalog=json.loads((ROOT/'implementation-playbook-1.0.1/registers/CATALOG.json').read_text(encoding='utf-8'))
e0=next(s for s in catalog['stages'] if s['id']=='E0')
checks=[]
for sub in e0['substages']:
    path=ROOT/'delivery/engineering/E00'/sub['id']/'EXECUTION.md';text=path.read_text(encoding='utf-8')
    for i,expected in enumerate(sub['ui_handoff']):
        assert expected in text,(sub['id'],i)
        checks.append({'obligation':sub['id']+'.ui_handoff['+str(i)+']','exact_text_present':True})
for path in (ROOT/'delivery/engineering/E00').rglob('EXECUTION.md'):
    text=path.read_text(encoding='utf-8')
    assert not any(g.encode('utf-8').decode('cp1252') in text for g in ['—','§','–'])
assert '§§3–4,7' in (ROOT/'delivery/engineering/E00/E0.02/EXECUTION.md').read_text(encoding='utf-8')
old=[]
for request in ['S1A-REQ-002','S1A-REQ-003','S1A-REQ-004']:
    directory=ROOT/'supervision/requests/S1A'/request
    manifest=json.loads((directory/'files-manifest.json').read_text(encoding='utf-8'))
    for row in manifest['files']: assert sha((directory/row['path']).read_bytes())==row['sha256']
    old.append({'request':request,'files':len(manifest['files']),'preserved':True})
archives=[]
for name,expected in [('LalaPay-Implementation-Playbook-1.0.1.zip','add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b'),('LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip','b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d')]:
    actual=sha((ROOT/'outputs'/name).read_bytes());assert actual==expected
    archives.append({'path':'outputs/'+name,'sha256':actual})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'result':'PASS','changes':changed,
    'ui_obligations':checks,'prior_snapshots':old,'held_archives':archives,'application_retest':'NOT_REQUIRED_TEXT_ONLY'}
report=ROOT/'evidence/documentation-1.0.1/execution-doc-repair-validation.json'
assert not report.exists();report.write_bytes((json.dumps(result,indent=2)+'\n').encode())
target=ROOT/'supervision/requests/S1A/S1A-REQ-005';target.mkdir(exist_ok=False)
paths=list((ROOT/'delivery/engineering/E00').rglob('EXECUTION.md'))+[
    ROOT/'delivery/engineering/E00/source-identity.json',ROOT/'implementation-playbook-1.0.1/registers/CATALOG.json',report,
    ROOT/'work/snapshot_e002.py',ROOT/'work/e002_checkpoint.md',ROOT/'work/reconcile_execution_review.py',
    ROOT/'work/record_e0_execution.py',Path(__file__)]
rows=[]
for path in paths:
    rel=path.relative_to(ROOT).as_posix();dst=target/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dst)
    rows.append({'path':rel,'bytes':dst.stat().st_size,'sha256':sha(dst.read_bytes())})
manifest={'request':'S1A-REQ-005','scope':'Execution-only combined retest; no application changes','files':rows}
(target/'files-manifest.json').write_bytes((json.dumps(manifest,indent=2)+'\n').encode())
print(len(rows),sha((target/'files-manifest.json').read_bytes()))
