import {TransferHistory,transferCopy} from './TransferHistory';
import {transferExample,type TransferObservation} from './transfer-examples';
import type {AgentTransferRead} from './transfer-history';
import {FloatComponentDetails,componentCopy} from './FloatComponentDetails';
import {agentComponentExamples,type AgentComponents} from './float-components';
import {FundingHistory,fundingHistoryCopy} from './FundingHistory';
import type {AgentFundingRead} from './funding-history';
import {PostedLedger,ledgerCopy,type LedgerCopyPack} from './PostedLedger';
import {agentLedgerExamples,type AgentLedgerRead} from './agent-ledger';
import {FloatOverview,floatCopy} from './FloatOverview';
import {agentFloatExamples,canReadAgentFloat,type AgentFloatView} from './agent-float';
import {RelatedDepositReview,relatedCopy} from './RelatedDepositReview';
import {relatedWindows} from './related-deposit-fixtures';
import {allowsRelated,type RelatedWindow} from './related-deposit-projection';
import {AssignedWork} from './AssignedWork';
import type {AssignedWorkFixture} from './assignment-fixtures';
import {assignedWorkCopy} from './assigned-work-copy';
import {ProofExample} from './ProofExample';
import {proofCopy} from './proof-copy';
import type {ProofFixture} from './proof-fixtures';
import {RevealExample} from './RevealExample';
import {revealCopy} from './reveal-copy';
import type {RevealFixture,RequestLocalReveal} from './reveal-fixtures';
import {DocumentTitle} from '@lalapay/design-system';
import type {ProblemCopyPack,StateCopyPack} from '@lalapay/api-client';
import {appCopy} from './app-copy';
import {interactionCopy} from './interaction-copy';
import React, {useState} from 'react';
import {AppFrame,Button,ChoiceField,DangerousDialog,AmountField,Field,ErrorSummary,MaskedValue,Metric,Notice,ResponsiveTable,RevisionNotice,Skeleton,StatusBadge,Tabs,Timeline,UploadRow,Drawer} from '@lalapay/design-system';
import {createTranslator,formatMoney} from '@lalapay/shared-utils';
import '@lalapay/design-system/styles.css';
import {InteractionGallery} from './InteractionGallery';
import {foundationCopy} from './foundation-copy';
import {collectionCopy} from './collection-copy';
import {FoundationInputs} from './FoundationInputs';
import {WithdrawalExamples} from './WithdrawalExamples';
import {withdrawalCopy} from './withdrawal-copy';
import type {WithdrawalReviewFixture} from './withdrawal-fixtures';
import {DepositExamples} from './DepositExamples';
import {depositCopy} from './deposit-copy';
import type {DepositReviewFixture} from './deposit-fixtures';
import {CollectionExample} from './CollectionExample';


export function App({transferRead,transferCopyPack,componentRead,componentCopyPack,fundingRead,fundingCopyPack,floatView,floatCopyPack,ledgerRead,ledgerCopyPack,relatedDepositFixture,relatedDepositCopyPack,assignedWorkFixture,assignedWorkCopyPack,copyPack={},interactionCopyPack={},problemCopy={},stateCopy={},foundationCopyPack,collectionCopyPack,depositCopyPack,depositFixture,withdrawalCopyPack,withdrawalFixture,revealFixture,revealCopyPack,requestLocalReveal,proofFixture,proofCopyPack}:{transferRead?:AgentTransferRead|null;transferCopyPack?:Partial<typeof transferCopy>;componentRead?:AgentComponents|null;componentCopyPack?:Partial<typeof componentCopy>;fundingRead?:AgentFundingRead|null;fundingCopyPack?:Partial<typeof fundingHistoryCopy>;ledgerRead?:AgentLedgerRead|null;ledgerCopyPack?:LedgerCopyPack;floatView?: AgentFloatView|null;floatCopyPack?:Partial<typeof floatCopy>;relatedDepositFixture?:RelatedWindow|null;relatedDepositCopyPack?:Partial<typeof relatedCopy>;assignedWorkFixture?:AssignedWorkFixture|null;assignedWorkCopyPack?:Partial<typeof assignedWorkCopy>;copyPack?:Partial<Record<keyof typeof appCopy,string>>;interactionCopyPack?:Partial<Record<keyof typeof interactionCopy,string>>;problemCopy?:ProblemCopyPack;stateCopy?:StateCopyPack;foundationCopyPack?:Partial<Record<keyof typeof foundationCopy,string>>;collectionCopyPack?:Partial<Record<keyof typeof collectionCopy,string>>;depositCopyPack?:Partial<Record<keyof typeof depositCopy,string>>;depositFixture?:DepositReviewFixture;withdrawalCopyPack?:Partial<Record<keyof typeof withdrawalCopy,string>>;withdrawalFixture?:WithdrawalReviewFixture;revealFixture?:RevealFixture;revealCopyPack?:Partial<Record<keyof typeof revealCopy,string>>;requestLocalReveal?:RequestLocalReveal;proofFixture?:ProofFixture;proofCopyPack?:Partial<Record<keyof typeof proofCopy,string>>}){const t=createTranslator(appCopy,copyPack);
 const [floatExample,setFloatExample]=useState<keyof typeof agentFloatExamples>('current');
 const accountView=floatView===undefined?agentFloatExamples[floatExample]:floatView;
 const accountExample=floatExample==='missingHold'?'current':floatExample;
 const [historyObservation,setHistoryObservation]=useState<TransferObservation>('earlier');
 const chooseObservation=floatView===undefined && transferRead===undefined && accountExample==='current';
 const observation=chooseObservation?historyObservation:'earlier';
 const transfers=transferRead===undefined?(floatView===undefined?transferExample(accountExample,observation):null):transferRead;
 const components=componentRead===undefined?(floatView===undefined?agentComponentExamples[floatExample]??null:null):componentRead;
 const ledger=ledgerRead===undefined?(floatView===undefined?agentLedgerExamples[accountExample]??null:null):ledgerRead;
 const [dialog,setDialog]=useState(false),[drawer,setDrawer]=useState(false),[notice,setNotice]=useState<'updated'|'confirmationInteractionReviewedNoPaymentWasSubmitted'|null>(null),[state,setState]=useState('ready'),[amount,setAmount]=useState('1000.00'),[error,setError]=useState(false),[revision,setRevision]=useState('1');
 const stateLabels={ready:t('stateReady'),loading:t('stateLoading'),empty:t('stateEmpty'),stale:t('stateStale'),notfound:t('stateNotfound'),denied:t('stateDenied')};
 const recordRows=[{key:'fixture-1',cells:[<strong>DP-FIXTURE-01</strong>,formatMoney('1000.00','ETB'),<StatusBadge label={t('paymentSubmitted')} tone="warning"/>,<Button onClick={()=>setDialog(true)}>{t('reviewExactAmount')}</Button>]}];
 return <AppFrame appName={t('app')} environmentLabel={t('environment')} nav={<>{(floatView===undefined || canReadAgentFloat(floatView)) && <a href="#float-overview">{createTranslator(floatCopy,floatCopyPack)('title')}</a>}{canReadAgentFloat(accountView) && <a href="#float-components">{createTranslator(componentCopy,componentCopyPack)('title')}</a>}{canReadAgentFloat(accountView) && <a href="#posted-ledger">{createTranslator(ledgerCopy,ledgerCopyPack)('title')}</a>}{canReadAgentFloat(accountView) && <a href="#funding-history">{createTranslator(fundingHistoryCopy,fundingCopyPack)('title')}</a>}{canReadAgentFloat(accountView) && <a href="#transfer-history">{createTranslator(transferCopy,transferCopyPack)('title')}</a>}<a href="#assigned-work">{createTranslator(assignedWorkCopy,assignedWorkCopyPack)('heading')}</a>{allowsRelated(relatedDepositFixture===undefined?relatedWindows.first:relatedDepositFixture)&&<a href="#late-payment-support">{createTranslator(relatedCopy,relatedDepositCopyPack)('title')}</a>}<a href="#components" aria-current="page">{t('components')}</a><a href="#financial-dialogs">{t('dialogs')}</a><a href="#data-states">{t('states')}</a></>}>
  <DocumentTitle title={t('documentTitle')}/><div className="page-heading"><div><p className="eyebrow">{t('eyebrow')}</p><h1>{t('title')}</h1><p className="lead">{t('lead')}</p></div><Button onClick={()=>setNotice('updated')}>{t('refresh')}</Button></div>
  <Notice title={t('localComponentReview')}><p>{t('allRecordsAreContractOnlyFixturesNo')}</p></Notice>
  <p className="hint" role="status">{notice?t(notice):''}</p>
  <FloatOverview view={floatView} copyPack={floatCopyPack} example={floatExample} setExample={setFloatExample}/>
  <FloatComponentDetails key={floatView===undefined?'components-'+floatExample:undefined} view={accountView} read={components} copyPack={componentCopyPack}/>
  <PostedLedger key={floatView===undefined?floatExample:undefined} view={accountView} read={ledger} copyPack={ledgerCopyPack}/>
  <FundingHistory view={accountView} read={fundingRead} account={floatView===undefined?accountExample:undefined} copyPack={fundingCopyPack}/>
  <TransferHistory key={floatView===undefined?'transfers-'+floatExample+'-'+observation:undefined} view={accountView} read={transfers} copyPack={transferCopyPack} observation={chooseObservation?observation:undefined} setObservation={setHistoryObservation}/>
  <AssignedWork fixture={assignedWorkFixture} copyPack={assignedWorkCopyPack} collectionPack={collectionCopyPack}/>
  <RelatedDepositReview fixture={relatedDepositFixture} copyPack={relatedDepositCopyPack}/>
  <div className="grid"><Metric label={t('trueZeroDisplayFixture')} amount="0.00" currency="ETB" state="AVAILABLE" basis={t('aSuppliedZeroRemainsAZero')}/><Metric label={t('statementRevision')} amount={null} currency="ETB" state="UNAVAILABLE" basis={t('viewingSavedRevision',{revision})}/></div>
  <section id="components"><div className="section-heading"><h2>{t('sharedComponents')}</h2><span className="micro">{t('visibleLabelsExactDecimalDisplay')}</span></div>
  <Tabs label={t('componentExamples')} items={[{id:'forms',label:t('formsValidation'),content:<div className="grid"><div className="panel"><h3>{t('paymentInformation')}</h3>{error&&<ErrorSummary title={t('reviewTheAmount')} errors={[{id:'amount',text:t('useADecimalAmountForExample1000')}]}/>}<AmountField id="amount" label={t('amountEtb')} hint={t('exactDecimalTextNoFinancialCalculationIs')} value={amount} onChange={e=>{setAmount(e.target.value);setError(false);}} error={error?t('enterADecimalAmount'):undefined}/><ChoiceField label={t('paymentMethod')} value="fixture-bank" options={[{value:'fixture-bank',label:t('bankTransferFixture')}]} onChange={()=>{}}/><Button onClick={()=>setError(!/^\d+(\.\d+)?$/.test(amount))}>{t('checkInputFormat')}</Button></div><div className="panel"><h3>{t('proofAndProtectedData')}</h3><p className="hint">{t('attachedProofMustFinishUploadingBeforeFunding')}</p><UploadRow filename={t('fundingProofFixture')} state="SCAN_PENDING"/><MaskedValue masked="•••• 1234" label={t('revealAccount')}/><p className="hint">{t('revealNeedsTheAuthorizedServerProjectionAnd')}</p><Button onClick={()=>setDrawer(true)}>{t('openNotificationDrawer')}</Button></div></div>},{id:'status',label:t('statusHistory'),content:<div className="grid"><div className="panel"><h3>{t('statementPublication')}</h3><div className="inline"><StatusBadge label={t('open')}/><StatusBadge label={t('closing')} tone="warning"/><StatusBadge label={t('final')} tone="positive"/></div><p className="hint">{t('theDayHasEndedWeAreChecking')}</p><RevisionNotice current="1" newer="2" onViewCurrent={()=>setRevision('1')} onViewNewer={()=>setRevision('2')}/></div><section className="panel" aria-labelledby="funding-example-title"><h3 id="funding-example-title">{t('fundingRequestTimeline')}</h3><Timeline label={t('fundingRequestFixture')} entries={[{label:t('submitted'),detail:t('theRequestHasBeenRecorded')},{label:t('underReview'),detail:t('financeReviewIsPendingFloatHasNot')}]}/></section><section className="panel" aria-labelledby="debt-example-title"><h3 id="debt-example-title">{t('debtDispositionExamples')}</h3><StatusBadge label={t('writtenOff')}/><p>{t('writeOffMeaning')}</p><StatusBadge label={t('externalRecoveryRecorded')}/><p>{t('externalRecoveryMeaning')}</p><p className="hint">{t('disputedRecoveryMeaning')}</p></section></div>}]} />
  </section>
  <section id="financial-dialogs"><div className="section-heading"><h2>{t('financialConfirmation')}</h2><span className="micro">{t('frontend024Fixture')}</span></div><ResponsiveTable caption={t('depositReview')} columns={[t('reference'),t('requestedAmount'),t('status'),t('action')]} rows={recordRows}/></section>
  <section id="data-states"><div className="section-heading"><h2>{t('dataAndRecoveryStates')}</h2></div><div className="panel"><ChoiceField label={t('reviewDataState')} value={state} options={['ready','loading','empty','stale','notfound','denied'].map(value=>({value,label:stateLabels[value as keyof typeof stateLabels]}))} onChange={setState}/>
    {state==='loading'?<Skeleton label={t('loadingAuthorizedInformation')}/>:state==='empty'?<Notice title={t('empty')}>{t('emptyBody')}</Notice>:state==='stale'?<Notice title={t('stale')} tone="warning">{t('staleBody')}</Notice>:state==='notfound'?<Notice title={t('notfound')}>{t('notfoundBody')}</Notice>:state==='denied'?<Notice title={t('denied')}>{t('deniedBody')}</Notice>:<Notice title={t('readyForReview')}>{t('thisFixtureContainsNoAuthenticatedFinancialData')}</Notice>}
    <Button disabled>{t('financialActionUnavailable')}</Button></div></section>
  <DangerousDialog reviewedContextId={JSON.stringify(['fixture-deposit-01-preview-1',t('confirmOnlyAfterVerifyingThatThisExact'),t('playerMethod',{player:'•••• 4321',method:t('bankTransfer')}),t('iVerifiedThisExactAmountArrivedIn')])} open={dialog} title={t('confirmTheExactAmount')} consequence={t('confirmOnlyAfterVerifyingThatThisExact')} context={<><p><strong>{formatMoney('1000.00','ETB')}</strong></p><p>{t('playerMethod',{player:'•••• 4321',method:t('bankTransfer')})}</p></>} affirmation={t('iVerifiedThisExactAmountArrivedIn')} auditNotice={t('aLiveConfirmationMustBeAuthorizedAnd')} cancelLabel={t('cancel')} confirmLabel={t('reviewConfirmation')} onClose={()=>setDialog(false)} onConfirm={()=>{setDialog(false);setNotice('confirmationInteractionReviewedNoPaymentWasSubmitted');}}/>
  <Drawer open={drawer} title={t('notifications')} description={t('contractOnlyNotificationCenterNoRealtimeConnection')} onClose={()=>setDrawer(false)}><Notice title={t('noNewNotifications')}>{t('newAssignmentsAndUpdatesAppearHere')}</Notice></Drawer>
 <ProofExample fixture={proofFixture} copyPack={proofCopyPack}/><RevealExample fixture={revealFixture} copyPack={revealCopyPack} requestLocalReveal={requestLocalReveal}/><InteractionGallery copyPack={interactionCopyPack} problemCopy={problemCopy} stateCopy={stateCopy}/><FoundationInputs copyPack={foundationCopyPack}/><CollectionExample copyPack={collectionCopyPack}/><DepositExamples copyPack={depositCopyPack} fixture={depositFixture} problemCopy={problemCopy}/><WithdrawalExamples copyPack={withdrawalCopyPack} fixture={withdrawalFixture} problemCopy={problemCopy}/></AppFrame>;
}
