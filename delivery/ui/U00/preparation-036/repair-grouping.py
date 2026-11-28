from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'REPAIR.json').exists()
app=FRONT/'apps/agent-portal/src/App.tsx';copy=FRONT/'apps/agent-portal/src/app-copy.ts'
old='''<div className="panel"><h3>{t('fundingRequestTimeline')}</h3><Timeline label={t('fundingRequestFixture')} entries={[{label:t('submitted'),detail:t('theRequestHasBeenRecorded')},{label:t('underReview'),detail:t('financeReviewIsPendingFloatHasNot')}]}/><div className="inline"><StatusBadge label={t('writtenOff')}/><StatusBadge label={t('recovered')} tone="positive"/></div></div>'''
new='''<section className="panel" aria-labelledby="funding-example-title"><h3 id="funding-example-title">{t('fundingRequestTimeline')}</h3><Timeline label={t('fundingRequestFixture')} entries={[{label:t('submitted'),detail:t('theRequestHasBeenRecorded')},{label:t('underReview'),detail:t('financeReviewIsPendingFloatHasNot')}]}/></section><section className="panel" aria-labelledby="debt-example-title"><h3 id="debt-example-title">{t('debtDispositionExamples')}</h3><StatusBadge label={t('writtenOff')}/><p>{t('writeOffMeaning')}</p><StatusBadge label={t('externalRecoveryRecorded')}/><p>{t('externalRecoveryMeaning')}</p><p className="hint">{t('disputedRecoveryMeaning')}</p></section>'''
txt=app.read_text(encoding='utf-8');assert txt.count(old)==1
addition='''  "debtDispositionExamples": "Debt disposition examples",
  "writeOffMeaning": "Writing off debt does not recover money, change float or release a risk freeze.",
  "externalRecoveryRecorded": "External recovery recorded",
  "externalRecoveryMeaning": "A separately verified full external receipt requires an approved policy. The obligation remains written off; recording the receipt does not change float or reopen the obligation.",
  "disputedRecoveryMeaning": "A disputed receipt remains recorded and is excluded from verified recovery totals.",
'''
ct=copy.read_text(encoding='utf-8');anchor='  "writtenOff": "Written off",';assert ct.count(anchor)==1
rows=[]
for p,content in [(app,txt.replace(old,new)),(copy,ct.replace(anchor,addition+anchor))]:
 dest=OUT/'draft'/p.relative_to(FRONT);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(content,encoding='utf-8');rows.append({'path':p.relative_to(ROOT).as_posix(),'beforeSha256':sha(p),'afterSha256':sha(dest)})
(OUT/'REPAIR.json').write_text(json.dumps({'files':rows,'appLiteralOld':old,'appLiteralNew':new,'copyInsertion':addition,'qualification':'Python text IO serializes existing line endings; compare exact archived bytes. Existing recovered copy key retained for compatibility but no longer rendered in agent gallery. Receipt badge neutral: recorded alone does not imply verified status. No actions or shared primitive changes.'},indent=2)+'\n',encoding='utf-8')
print('Draft repair: two labeled financial entities, five keyed source meanings; frontend remains035.')
