from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;DRAFT=OUT/'draft'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=DRAFT/'apps/backoffice/src/OnBehalfExamples.tsx';s=p.read_text(encoding='utf-8')
edits=[
 ("const exact=!!approval&&!!payload&&", "const exact=!!approval&&!!payload&&!!approval.reference.trim()&&!!approval.initiatorReference.trim()&&!!approval.viewerReference.trim()&&"),
 ("'sealedReason','initiator','viewer'", "'sealedReason','approvalExpires','initiator','viewer'"),
 ("<dt>{t('initiator')}</dt><dd>{approval.initiatorReference}</dd>","<dt>{t('approvalExpires')}</dt><dd>{formatTimestamp(approval.expiresAt,record.timeZone)}</dd><dt>{t('initiator')}</dt><dd>{approval.initiatorReference}</dd>"),
 ("hint={t('amountHint')}", "hint={t('amountHint',{amounts:record.reviews.map(item=>money(item.amount)).join('; ')})}")
]
for before,after in edits:assert s.count(before)==1,before;s=s.replace(before,after)
p.write_text(s,encoding='utf-8')
p=DRAFT/'tests/browser/on-behalf-dialogs.spec.ts';s=p.read_text(encoding='utf-8');before="await expect(section.getByText('Sealed confirmation proposal',{exact:true})).toBeVisible();";assert s.count(before)==1;s=s.replace(before,before+"await expect(section.getByText('Supplied approval expires',{exact:true})).toBeVisible();")
before="for(const patch of [{subjectVersion:'private-stale-24'},";assert s.count(before)==1;s=s.replace(before,"for(const patch of [{reference:''},{initiatorReference:' '},{viewerReference:''},{subjectVersion:'private-stale-24'},")
p.write_text(s,encoding='utf-8')
old=json.loads((OUT/'DRAFT-IDENTITY-BEFORE-REFINEMENT.json').read_text())['files'];rows=[{'path':r['path'],'beforeSha256':r['draftSha256'],'afterSha256':sha(DRAFT/r['path'])} for r in old]
(OUT/'REFINEMENT.json').write_text(json.dumps({'afterPrototype':'prototype-20260909T080112Z','changes':'Add supplied approval expiry field from api05§4, reject absent actor/approval identifiers, derive amount hint examples from supplied review currency/amounts; add corresponding field/identifier checks. Preserve prior19pass and first16pass3selector-failure histories.','files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'changedExistingDraftFiles':sum(r['beforeSha256']!=r['afterSha256'] for r in rows)}))
