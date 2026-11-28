from pathlib import Path
import json
import re
import sys

ROOT=Path(__file__).resolve().parents[2]
PLAY=ROOT/'implementation-playbook-1.0.1'
sys.path.insert(0,str(PLAY/'authoring'))
from build_library import sections_of,load_catalogs
stages,nodes=load_catalogs()
manifest=json.loads((PLAY/'reference/baseline-2.1.0/docs-manifest.json').read_text(encoding='utf-8'))
docs={d['doc_id']:d for d in manifest['documents']}
maps={}
for path in ['C:/Users/Kidus/AppData/Local/Temp/lalapay-spec-mappings-1.0.1.json',
             'C:/Users/Kidus/AppData/Local/Temp/lalapay-normative-mappings-1.0.1.json']:
    maps.update(json.loads(Path(path).read_text(encoding='utf-8')))

def exact(doc,prefix,tasks,rationale):
    text=(PLAY/'reference/baseline-2.1.0'/docs[doc]['path']).read_text(encoding='utf-8-sig')
    found=[title for _,_,title,_ in sections_of(text) if title.startswith(prefix)]
    if len(found)!=1: raise ValueError((doc,prefix,found))
    maps.setdefault(doc,[]).append({'heading':found[0],'tasks':tasks,'rationale':rationale})

for prefix,tasks,reason in [
    ('3. `withdrawal_requests`',['E7.01','E7.02','E7.04','E7.06','E7.07'],'Column write timeline covers creation, provider hold, assignment, payout claim and frozen entry.'),
    ('3.1 Status',['E7.01','E7.06','E7.07','E15.01'],'Status-to-side-effect reconciliation includes finality, holds, assignment and frozen posture.'),
    ('4. `withdrawal_assignments`',['E7.04','E4.03'],'Assignment uniqueness, redirect history and immutable effective-parent snapshots.'),
    ('5. `withdrawal_payout',['E7.01','E7.03'],'Immutable payout destination plus cancellation for mismatch; redirects never change destination.'),
    ('6. `withdrawal_reason',['E7.03','E12.01'],'Append-only reason facts feed snapshot-based ranking; no historical reclassification.'),
    ('6.1 `tenant_withdrawal',['E7.03'],'Version handshake, permanent codes and protected reason administration.'),
    ('8. Authorization',['E7.04','E7.08','E2.05'],'Current assignment authority and distinct-person staff approvals.'),
    ('9. Concurrency',['E7.10','E16.03'],'Named withdrawal races require actual CAS/unique/registry verification.'),
    ('10. Audit',['E0.05','E7.04','E7.07','E7.08','E13.01'],'State/audit/outbox coupling and unpaid-attestation fraud linkage.'),
    ('12. Edge cases',['E7.04','E7.06','E7.07','E7.09'],'Blocked-agent dispositions, post-payout ambiguity, exception credit and redirect exhaustion.'),
    ('13. Tests',['E7.10','E16.03'],'Withdrawal matrix, deterministic races, reason handshake, snapshot-only ranking and reconciliation.'),
    ('14. Open decisions',['E18.01','E7.09'],'Commercial default, handover visibility and exception-governance decisions remain unresolved.'),
    ('Addendum (CHG-0005)',['E7.01','E7.03','E7.04','E3.08','E14.02'],'Finality, immutable assignment cap day, player cancellation and provider hold-revocation vocabulary.'),
    ('Release 2.0 consumption',['E7.04','E7.09','E3.08','E14.03'],'Historical assignment windows and late-finality replacement without duplicate exception credit.')]:
    exact('database/05',prefix,tasks,reason)

# The source roadmap's named epic sections are explicit stage scopes, not ranking-only ownership.
for stage in stages:
    if stage['id'].startswith('E'):
        exact('implementation/01',stage['id']+' —',[t['id'] for t in stage['substages']],
              'The actual source epic describes '+stage['title']+'; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.')
exact('implementation/01','Release-2.1 review follow-up',['E0.01','E14.02','E14.03','E16.03','E16.05','E18.01'],
      'The actual addendum names E0 documentary regressions, bounded E14 capture, E16 R54–R58/load qualification and E18 gates.')

for doc,entries in maps.items():
    if doc not in docs: raise ValueError('Unknown document '+doc)
    text=(PLAY/'reference/baseline-2.1.0'/docs[doc]['path']).read_text(encoding='utf-8-sig')
    headings={title for _,_,title,_ in sections_of(text)}
    for entry in entries:
        if entry['heading'] not in headings: raise ValueError((doc,entry['heading']))
        if any(t not in nodes for t in entry['tasks']): raise ValueError(entry)
record={'version':'1.0.1','source_release':'2.1.0','reviewed_by':'Codex root with read-only source_audit and normative_mappings subagents',
        'review_scope':'Explicit heading/content navigation mappings; not owner approval, complete semantic coverage or application evidence. Unmapped sections retain document-level fallback.',
        'precedence':'V4.4 as amended by ERRATA, then index-listed normative owner. Global authority references do not imply task ownership.',
        'source_sha256':{doc:docs[doc]['sha256'] for doc in maps},'documents':maps}
(PLAY/'authoring/section-work-packages.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print('Audited mapping entries:',sum(len(v) for v in maps.values()),'documents:',len(maps))
