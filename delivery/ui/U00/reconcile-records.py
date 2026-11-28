"""S2A owned continuity capture. Preserve all initialized and historical record bytes."""
from pathlib import Path
import hashlib,json,datetime,re
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'delivery/ui/U00'
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
current=ROOT/'implementation-playbook-1.0.1'
old=ROOT/'implementation-playbook-1.0.0'
# Exact frozen-source equality makes historical source citations reusable after SUP-007.
comparison=[]
for path in (old/'reference/baseline-2.1.0/docs-engineering').rglob('*.md'):
    other=current/path.relative_to(old)
    comparison.append({'path':path.relative_to(old).as_posix(),'oldSha256':hashlib.sha256(path.read_bytes()).hexdigest(),'currentSha256':hashlib.sha256(other.read_bytes()).hexdigest() if other.exists() else None})
assert all(x['oldSha256']==x['currentSha256'] for x in comparison)
(OUT/'REFERENCE-TRANSITION.json').write_text(json.dumps({'decision':'SUP-007','checkedAt':now,'prior':'1.0.0','current':'1.0.1','sourceRelease':'2.1.0','frozenMarkdownFiles':comparison,'result':'IDENTICAL_FROZEN_BYTES'},indent=2),encoding='utf-8')
# Missing frontend prose is explicitly source/authority/purpose metadata; preserve it as owned review allocation.
p=OUT/'U0.01/inventory-agent-backoffice.json';data=json.loads(p.read_text(encoding='utf-8'))
for surface,filename in [('AG','02-AGENT-PORTAL-UX.md'),('BO','03-TENANT-BACKOFFICE-UX.md')]:
    source='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/frontend/'+filename
    lines=(ROOT/source).read_text(encoding='utf-8').splitlines()
    for line in [13,14,20,28]:
        identity=f'UIOB-{surface}-META-L{line:03d}'
        if not any(x['id']==identity for x in data['obligations']):
            data['obligations'].append({'id':identity,'sourceRef':{'path':source,'section':'Authority, purpose and catalog convention','lineStart':line,'lineEnd':line},'text':lines[line-1],'disposition':'REFERENCE_ONLY_AUTHORITY_PURPOSE_CONVENTION; applies to all surface inventory entries; normative owner semantics still require review','owner':'S2A + S2B source reconciliation','affectedScreens':[s['id'] for s in data['screens'] if s['id'].startswith('UIINV-'+surface+'-')]})
data.setdefault('changeHistory',[]).append({'at':now,'id':'S2A-DOC-004','change':'Allocated eight authority/purpose/catalog-convention prose rows; no added product route or grant; retained earlier incomplete verification history.'})
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (OUT/'U0.01/AGENT-BACKOFFICE-ANALYSIS.md').open('a',encoding='utf-8') as f:
    f.write(f'\n\n## S2A reconciliation at {now}\n\nThe 102-entry helper inventory is saved and structurally checked. WORK IN PROGRESS above is historical creation status. Eight previously unallocated authority/purpose/catalog-convention lines are explicitly reference-only obligations in S2A-DOC-004. All field/action/role semantic acceptance remains pending S2B. Current planning is 1.0.1 under SUP-007; original 1.0.0 source citations retain identical frozen bytes per ../REFERENCE-TRANSITION.json.\n')
verifier=OUT/'U0.01/verify-inventories.py'
body=verifier.read_text(encoding='utf-8').replace('PLAYBOOK = ROOT / "implementation-playbook-1.0.0"','PLAYBOOK = ROOT / "implementation-playbook-1.0.1"')
verifier.write_text(body,encoding='utf-8')
print(json.dumps({'at':now,'frozenFilesCompared':len(comparison),'addedMetadataObligations':8,'planning':'1.0.1'}))
