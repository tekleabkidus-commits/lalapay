import {AssignmentFacts} from './AssignmentFacts';
import {useEffect,useId,useRef,useState} from 'react';
import {Button,ChoiceField,DangerousDialog,ErrorSummary,Field,MaskedValue,Notice,StatusBadge} from '@lalapay/design-system';
import {mapProblem,type ProblemCopyPack} from '@lalapay/api-client';
import {createTranslator,formatMoney} from '@lalapay/shared-utils';
import {withdrawalCopy} from './withdrawal-copy';
import {selectableReason,withdrawalFixtures,withdrawalReviewActions,type WithdrawalReviewFixture,type WithdrawalReviewKind} from './withdrawal-fixtures';
type DialogKind='issue'|'claim';
export function WithdrawalExamples({copyPack,fixture,problemCopy}:{copyPack?:Partial<Record<keyof typeof withdrawalCopy,string>>;fixture?:WithdrawalReviewFixture;problemCopy?:ProblemCopyPack}){
 const t=createTranslator(withdrawalCopy,copyPack),[choice,setChoice]=useState<keyof typeof withdrawalFixtures>('processing');const record:WithdrawalReviewFixture=fixture??withdrawalFixtures[choice];
 const [kind,setKind]=useState<DialogKind|null>(null),[selected,setSelected]=useState<string|null>(null),[reference,setReference]=useState(''),[note,setNote]=useState(''),[result,setResult]=useState<{kind:WithdrawalReviewKind;reference:string}|null>(null);const heading=useRef<HTMLHeadingElement>(null),fieldId=useId(),reasonName=useId();
 const scoped=record.scope==='available',actions=withdrawalReviewActions[record.status],actionable=scoped&&actions.length>0;
 useEffect(()=>{setSelected(null);setReference('');setNote('');setResult(null);},[record.reference]);
 useEffect(()=>{if(kind&&(!actionable||!actions.includes(kind))){setKind(null);queueMicrotask(()=>heading.current?.focus());}if(!scoped){setResult(null);setSelected(null);setReference('');setNote('');}},[kind,actionable,actions,scoped]);
 const reasons=record.reasons.filter(selectableReason),reason=reasons.find(value=>value.id===selected),processing=record.status==='PROCESSING';
 const categories=[...new Set(reasons.map(value=>value.categoryKey))];
 const outcome=reason?t(reason.action==='CANCEL'?'cancelConsequence':'redirectConsequence'):t('selectReason');
 const consequence=kind==='claim'?t('claimConsequence'):processing?`${t('unpaidWarning')} ${outcome}`:outcome;
 const affirmation=t(kind==='claim'?'claimAffirmation':processing?'unpaidAffirmation':'issueAffirmation');
 const problem=record.problem?mapProblem({code:record.problem,correlation_id:'fixture-withdrawal-support'},[],problemCopy):null;
 const blockedReason=record.problem==='REASON_CONFIGURATION_CHANGED',blockedClaim=record.problem==='EXTERNAL_REFERENCE_ALREADY_USED'||blockedReason||record.proofRequired;
 const canReview=actionable&&kind!==null&&actions.includes(kind)&&record.fresh&&(kind==='issue'?!!reason&&!blockedReason:kind==='claim'?reference.trim().length>0&&!blockedClaim:false);
 const stateLabel=t(record.status==='AGENT_ASSIGNED'?'assignedState':record.status==='PROCESSING'?'processingState':record.status==='PAYOUT_CLAIMED'?'claimedState':'frozenState');
 const complete=(action:WithdrawalReviewKind)=>{setResult({kind:action,reference:record.reference});setKind(null);};
 const ownerContext=JSON.stringify([record,kind,t('bank'),t('cancelConsequence'),t('redirectConsequence'),t('selectReason'),t('unpaidWarning'),t('claimConsequence'),affirmation,...record.reasons.map(value=>[value.id,value.label??t(value.labelKey),t(value.categoryKey)])]);
 return <section id="withdrawal-dialog-examples" className="panel spaced-panel"><h2 ref={heading} tabIndex={-1}>{t('heading')}</h2>
  {!scoped?<Notice title={t('removedTitle')}>{t('removedBody')}</Notice>:<><p>{t('intro')}</p>{!fixture&&<ChoiceField label={t('scenario')} value={choice} onChange={value=>setChoice(value as keyof typeof withdrawalFixtures)} options={(Object.keys(withdrawalFixtures) as (keyof typeof withdrawalFixtures)[]).map(value=>({value,label:t(value)}))}/>}
   <AssignmentFacts status={stateLabel} fields={[[t('reference'),record.reference],[t('amount'),formatMoney(record.amount,record.currency)],[t('method'),t('bank')]]}/>
   {actions.length>0&&<><p>{t('destination')}</p><MaskedValue masked={record.maskedDestination} label={t('reveal')}/><p className="hint">{t('revealGate')}</p></>}
   {!record.fresh&&<Notice title={t('staleTitle')} tone="warning">{t('staleBody')}</Notice>}
   {actions.length>0?<div className="inline">{actions.map(action=><Button key={action} disabled={!record.fresh} onClick={()=>{if(action==='start'){if(scoped&&record.fresh&&actions.includes('start'))complete('start');}else setKind(action);}}>{t(`${action}Action`)}</Button>)}</div>:<Notice title={stateLabel}>{t('lockedBody')}</Notice>}
   <p role="status" aria-label={t('resultLabel')}>{result?t('result',{kind:t(`${result.kind}Kind`),reference:result.reference}):''}</p>
  </>}
  <DangerousDialog open={kind!==null&&actionable&&actions.includes(kind)} reviewedContextId={ownerContext} editableContextId={JSON.stringify([selected,reference,note,consequence])} title={t(kind==='claim'?'claimTitle':'issueTitle')} consequence={consequence} affirmation={affirmation} auditNotice={t('audit')} cancelLabel={t('cancel')} confirmLabel={t('confirm')} confirmDisabled={!canReview}
   context={scoped?<><p><strong>{record.reference} · {formatMoney(record.amount,record.currency)}</strong></p><p>{record.maskedDestination} · {t('bank')}</p>
    {kind==='issue'?<>{processing&&<Button onClick={()=>setKind('claim')}>{t('instead')}</Button>}<fieldset style={{minInlineSize:0}}><legend>{t('reasonLabel')}</legend>{categories.map(category=><fieldset key={category} style={{minInlineSize:0}}><legend>{t(category)}</legend>{reasons.filter(value=>value.categoryKey===category).map(value=><label className="check-label" key={value.id}><input type="radio" name={reasonName} value={value.id} checked={selected===value.id} onChange={()=>setSelected(value.id)}/><span>{value.label??t(value.labelKey)} <StatusBadge label={t(value.action==='CANCEL'?'cancelOutcome':'redirectOutcome')}/></span></label>)}</fieldset>)}</fieldset>{selected&&!reason&&<Notice title={t('missingReason')} tone="warning"/>}<Field label={t('note')} hint={t('noteHint')} value={note} onChange={event=>setNote(event.target.value)}/></>:<>{reference.length>0&&!reference.trim()&&<ErrorSummary title={t('referenceErrorTitle')} errors={[{id:fieldId,text:t('referenceRequired')}]}/>}<Field id={fieldId} label={t('referenceLabel')} hint={t('referenceHint')} required value={reference} onChange={event=>setReference(event.target.value)} error={reference.length>0&&!reference.trim()?t('referenceRequired'):record.problem==='EXTERNAL_REFERENCE_ALREADY_USED'?problem?.title:undefined}/><p>{t('realReference')}</p><p>{t(record.proofRequired?'proofRequired':'proofOptional')}</p></>}
    {problem&&(kind==='claim'||blockedReason)&&<Notice title={problem.title} tone="warning"><p>{problem.guidance}</p><details><summary>{t('supportDetails')}</summary><p>{problem.supportCorrelationId}</p></details></Notice>}
    {!record.fresh&&<Notice title={t('staleTitle')} tone="warning">{t('staleBody')}</Notice>}
   </>:null}
   onClose={()=>setKind(null)} onConfirm={()=>{if(canReview&&kind)complete(kind);}}/>
 </section>;
}
