import {useEffect,useReducer,useRef,useState} from 'react';
import {Button,ChoiceField,ErrorSummary,Field,Metric,Notice,Skeleton,StatusBadge} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {interactionCopy} from './interaction-copy';
import {lifecycleCopy} from './lifecycle-copy';
import {INITIAL_FIXTURE_AUTHORITY,LifecycleFixture} from './lifecycle-fixture';
import type {JsonValue} from '@lalapay/api-client';

function amount(data:JsonValue|undefined):string|null{
  return data&&typeof data==='object'&&!Array.isArray(data)&&'amount' in data&&typeof data.amount==='string'?data.amount:null;
}
function savedRow(data:JsonValue|undefined):string{
  if(!data||typeof data!=='object'||Array.isArray(data)||!('rows' in data)||!Array.isArray(data.rows))return '';
  const row=data.rows[0];return row&&typeof row==='object'&&!Array.isArray(row)&&'reference' in row&&typeof row.reference==='string'?row.reference:'';
}
export function LifecyclePanel({copyPack={},lifecycleCopyPack={}}:{copyPack?:Partial<Record<keyof typeof interactionCopy,string>>;lifecycleCopyPack?:Partial<Record<keyof typeof lifecycleCopy,string>>}){
  const t=createTranslator(interactionCopy,copyPack),l=createTranslator(lifecycleCopy,lifecycleCopyPack);
  const [fixture,setFixture]=useState<LifecycleFixture>(),[,render]=useReducer(n=>n+1,0),[switchKind,setSwitchKind]=useState('logout');
  const [queued,setQueued]=useState(0),[announcement,setAnnouncement]=useState(''),[refreshCount,setRefreshCount]=useState(0),[submitError,setSubmitError]=useState(false);
  const detailsRef=useRef<HTMLDetailsElement>(null);
  const updateSummary=l('updateSummary',{count:String(queued)});
  useEffect(()=>{const owner=new LifecycleFixture();setFixture(owner);return ()=>owner.dispose();},[]);
  useEffect(()=>{
    if(!queued){setAnnouncement('');return;}
    const timer=setTimeout(()=>setAnnouncement(updateSummary),300);
    return ()=>clearTimeout(timer);
  },[queued,updateSummary]);
  if(!fixture)return <Skeleton label={l('loading')}/>;
  const apply=(operation:()=>unknown)=>{
    operation();
    if(!fixture.resource){setQueued(0);setAnnouncement('');setRefreshCount(0);setSubmitError(false);}
    if(fixture.state!=='field-error')setSubmitError(false);
    render();
  };
  const refresh=()=>apply(()=>{if(fixture.refresh())setRefreshCount(n=>n+1);});
  const view=fixture.intent.snapshot(),phase=view.phase,reachable=fixture.store.reachable,hasAuthority=!!fixture.store.identity;
  const labels={'idle':t('phaseIdle'),'confirming':t('phaseConfirming'),'in-flight':t('phaseInFlight'),'checking-result':t('phaseCheckingResult'),'mfa-required':t('phaseMfaRequired'),'conflict':t('phaseConflict'),'terminal':t('phaseTerminal')};
  const first=fixture.resource,second=fixture.resource;
  const canStart=!['in-flight','checking-result','mfa-required','conflict'].includes(phase);
  const changeAuthority=()=>{
    if(switchKind==='logout')fixture.clear();
    else fixture.establish({...INITIAL_FIXTURE_AUTHORITY,...(switchKind==='session'?{sessionInstance:'replacement-session'}:switchKind==='tenant'?{tenant:'different-fixture-tenant'}:{subject:'different-fixture-subject'})});
  };
  return <div className="panel" id="lifecycle-fixture"><h3>{t('oneUnchangedIntent')}</h3>
    <p role="status" aria-label={t('fixtureIntentPhase')}><StatusBadge label={labels[phase]}/></p>
    <div className="inline">
      <Button disabled={!canStart} onClick={()=>apply(()=>fixture.start())}>{t('startFixtureIntent')}</Button>
      <Button disabled={phase!=='confirming'||!reachable||!['ready','field-error'].includes(fixture.state)} onClick={()=>fixture.state==='field-error'?(()=>{setSubmitError(true);if(detailsRef.current)detailsRef.current.open=true;})():apply(()=>fixture.submit())}>{t('submitFixture')}</Button>
      <Button disabled={phase!=='in-flight'} onClick={()=>apply(()=>fixture.uncertain())}>{t('simulateResponseLoss')}</Button>
      <Button disabled={phase!=='checking-result'||!reachable} onClick={()=>apply(()=>fixture.retry())}>{t('retryUnchangedFixture')}</Button>
      <Button disabled={phase!=='in-flight'} onClick={()=>apply(()=>fixture.requireMfa())}>{t('simulateMfaRequirement')}</Button>
      <Button disabled={phase!=='mfa-required'||!reachable} onClick={()=>apply(()=>fixture.continueMfa())}>{t('simulateMfaContinuation')}</Button>
      <Button disabled={phase!=='in-flight'} onClick={()=>apply(()=>fixture.conflict())}>{t('simulateVersionConflict')}</Button>
      <Button disabled={phase!=='conflict'||!reachable} onClick={()=>apply(()=>fixture.reconfirm())}>{t('reconfirmRefreshedFixture')}</Button>
      <Button onClick={()=>apply(()=>fixture.clear())}>{t('purgeFixtureSession')}</Button>
    </div>
    <p className="hint">{t('requestKeysAndVersionsRemainPrivateA')}</p>
    {view.outcome&&<Notice title={view.outcome==='confirmed-success'?l('finalNotice'):view.outcome==='rejected'?l('rejectedNotice'):l('cancelledNotice')}/>}
    <details ref={detailsRef}><summary>{l('details')}</summary>
      {submitError&&<ErrorSummary title={l('submitError')} errors={[{id:'lifecycle-draft',text:l('draftError')}]}/>}
      <Field id="lifecycle-draft" label={l('draft')} hint={l('draftHint')} value={fixture.draft} disabled={phase!=='confirming'} onChange={e=>apply(()=>fixture.edit(e.target.value))} error={fixture.state==='field-error'?l('draftError'):undefined}/>
      <div className="inline">
        <Button disabled={phase!=='confirming'} onClick={()=>apply(()=>fixture.cancelDraft())}>{l('cancelDraft')}</Button>
        <Button disabled={phase!=='in-flight'} onClick={()=>apply(()=>fixture.processing())}>{l('simulateProcessing')}</Button>
        <Button disabled={phase!=='in-flight'} onClick={()=>apply(()=>fixture.reject())}>{l('reject')}</Button>
        <Button disabled={phase!=='in-flight'} onClick={()=>apply(()=>fixture.finalResult())}>{l('finalResult')}</Button>
      </div>
      <ChoiceField label={l('switchLabel')} value={switchKind} onChange={setSwitchKind} options={['logout','session','tenant','subject'].map(value=>({value,label:l(value as 'logout'|'session'|'tenant'|'subject')}))}/>
      <Button onClick={()=>apply(changeAuthority)}>{l('switchAction')}</Button>
      <div className="inline">
        <Button disabled={!hasAuthority} onClick={()=>apply(()=>fixture.offline())}>{l('offline')}</Button>
        <Button disabled={!hasAuthority} onClick={refresh}>{l('refresh')}</Button>
        <Button disabled={!hasAuthority||!canStart} onClick={()=>apply(()=>fixture.refresh(true))}>{l('empty')}</Button>
        <Button onClick={()=>apply(()=>fixture.clear('not-found'))}>{l('unavailable')}</Button>
        <Button onClick={()=>apply(()=>fixture.clear('denied'))}>{l('denied')}</Button>
      </div>
      <div aria-label={l('state')}>
        {fixture.state==='denied'?<Notice title={l('deniedTitle')}>{l('deniedBody')}</Notice>:fixture.state==='not-found'?<Notice title={l('notFoundTitle')}>{l('notFoundBody')}</Notice>:fixture.state==='loading'?<Notice title={l('loadingTitle')}>{l('loadingBody')}</Notice>:fixture.state==='empty'?<Notice title={l('emptyTitle')}>{l('emptyBody')}</Notice>:fixture.state==='stale'?<Notice title={l('staleTitle')} tone="warning">{l('staleBody')}</Notice>:null}
        {first&&<><Metric label={l('firstView')} amount={amount(first.data)} currency="ETB" state={first.stale?'STALE':'AVAILABLE'} asOf={first.fetchedAt} basis={l('basis')}/><Metric label={l('secondView')} amount={amount(second?.data)} currency="ETB" state={second?.stale?'STALE':'AVAILABLE'} asOf={second?.fetchedAt} basis={l('basis')}/></>}
      </div>
      <section aria-label={l('statement')}><h4>{l('statement')}</h4>
        {fixture.statement?<><p>{l('savedRevision',{revision:String(fixture.revision)})}</p><p>{savedRow(fixture.statement)}</p></>:<p>{l('statementEmpty')}</p>}
        {fixture.notice&&<Notice title={l('notice')}/>}
        <div className="inline"><Button disabled={!hasAuthority} onClick={()=>apply(()=>fixture.newerRevision())}>{l('newer')}</Button><Button disabled={!fixture.notice||!reachable} onClick={()=>apply(()=>fixture.viewNewRevision())}>{l('viewNewer')}</Button></div>
      </section>
      <p>{fixture.hasUpdate?l('updatePending'):l('noUpdate')}</p>
      <p role="status" aria-live="polite" aria-atomic="true" aria-label={l('updateAnnouncement')}>{announcement}</p>
      <p role="status" aria-live="polite" aria-atomic="true" aria-label={l('refreshAnnouncement')}>{refreshCount?l('refreshed',{count:String(refreshCount)}):''}</p>
      <div className="inline"><Button disabled={!hasAuthority} onClick={()=>apply(()=>{if(fixture.queueUpdate())setQueued(n=>n+1);})}>{l('update')}</Button><Button disabled={!hasAuthority||!fixture.hasUpdate} onClick={()=>apply(()=>{if(fixture.reconcile())setRefreshCount(n=>n+1);setQueued(0);setAnnouncement('');})}>{l('reconcile')}</Button></div>
    </details>
  </div>;
}
