import {AgentAdminProfiles, agentAdminProfileCopy, agentRosterAccess} from './AgentAdminProfiles';
import {AgentOpsPresence} from './agent-ops-presence-panel';
import {agentOpsPresenceCopy} from './agent-ops-presence';
import {AgentOpsWork, AgentOpsWorkDestination, agentOpsWorkCopy} from './agent-ops-work-panel';
import {AgentOpsRanking, agentOpsRankingCopy} from './agent-ops-ranking-panel';
import {AgentCapabilities, agentCapabilityCopy} from './AgentCapabilities';
import {AgentHierarchy, agentHierarchyCopy} from './AgentHierarchy';
import {agentLifecycleCopy} from './agent-lifecycle-copy';
import {AgentLifecycle} from './AgentLifecycle';
import {AgentPaymentAccounts, paymentAccountCopy} from './AgentPaymentAccounts';
import {agentAdminContexts, canReadAgentAdmin, sameAgentAdminScope, type AgentAdminContext} from './agent-admin-scope';
import {StaffTransfers,staffTransferCopy} from './StaffTransfers';
import {transferAccess} from './staff-transfers';
import {RecoveryLookup} from './RecoveryLookup';
import {StaffDeposits} from './StaffDeposits';
import {StaffAgentFloat} from './StaffAgentFloat';
import {StaffPostedLedger} from './StaffPostedLedger';
import {StaffFundingRequests} from './StaffFundingRequests';
import {StaffWithdrawals} from './StaffWithdrawals';
import {WithdrawalReasons} from './WithdrawalReasons';
import './reasons.css';
import {StatementExamples} from './StatementExamples';
import {statementCopy} from './statement-copy';
import type {StatementDisplayFixture} from './statement-fixtures';
import {OnBehalfExamples} from './OnBehalfExamples';
import {DocumentTitle} from '@lalapay/design-system';
import {FrozenReviewExamples} from './FrozenReviewExamples';
import {frozenCopy} from './frozen-copy';
import type {FrozenReviewFixture} from './frozen-fixtures';
import {createTranslator} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';
import React,{useLayoutEffect,useRef,useState,useSyncExternalStore} from 'react';
import {AppFrame,Tabs,Button,DangerousDialog,Notice,StatusBadge,Timeline,ResponsiveTable} from '@lalapay/design-system';
import '@lalapay/design-system/styles.css';
import {confirmationCopy} from './confirmation-copy';
import {ConfirmationExamples} from './ConfirmationExamples';
interface AgentAdministrationCopy {
  presence?: React.ComponentProps<typeof AgentOpsPresence>['copyPack'];
  work?: React.ComponentProps<typeof AgentOpsWork>['copyPack'];
  ranking?: React.ComponentProps<typeof AgentOpsRanking>['copyPack'];
  profiles?: React.ComponentProps<typeof AgentAdminProfiles>['copyPack'];
  capabilities?: React.ComponentProps<typeof AgentCapabilities>['copyPack'];
  hierarchy?: React.ComponentProps<typeof AgentHierarchy>['copyPack'];
  lifecycle?: React.ComponentProps<typeof AgentLifecycle>['copyPack'];
  accounts?: React.ComponentProps<typeof AgentPaymentAccounts>['copyPack'];
}

const adminHash = '#agent-administration';

function subscribeToNavigation(update: () => void) {
  window.addEventListener('hashchange', update);
  window.addEventListener('popstate', update);
  window.addEventListener('agent-admin-navigation', update);
  return () => {
    window.removeEventListener('hashchange', update);
    window.removeEventListener('popstate', update);
    window.removeEventListener('agent-admin-navigation', update);
  };
}

// Preserve the live staff context while following ordinary same-document roster/worklist links.
function navigateAgentView(event: React.MouseEvent) {
  if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const link = event.target instanceof Element ? event.target.closest<HTMLAnchorElement>('a[href]') : null;
  if (!link || link.target || link.hasAttribute('download')) return;
  const url = new URL(link.href);
  if (url.origin !== window.location.origin || url.pathname !== window.location.pathname || url.hash !== adminHash) return;
  event.preventDefault();
  if (url.href !== window.location.href) {
    window.history.pushState(null, '', url.href);
    window.dispatchEvent(new Event('agent-admin-navigation'));
  }
}

function BoundWorklist(props: React.ComponentProps<typeof AgentOpsWorkDestination> & {context: AgentAdminContext | null}) {
  // A peer row may be opened from the roster. A later staff selection starts a different observation.
  const [entry] = useState(props.context);
  const current = entry && props.context && sameAgentAdminScope(entry, props.context) ? props.context : null;
  return <AgentOpsWorkDestination {...props} context={current}/>;
}

export function App({agentAdminContext,agentAdminCopy,onSelectAgent,transferView,transferUnpostedRead,staffTransferCopyPack,fundingView,staffFundingCopyPack,ledgerView,staffLedgerCopyPack,floatView,staffFloatCopyPack,supportView,supportCopyPack,depositView,staffDepositCopyPack,withdrawalView,staffWithdrawalCopyPack,reasonView,reasonCopyPack,statementFixture,statementCopyPack,copyPack={},confirmationCopyPack,frozenCopyPack,frozenFixture,onBehalfCopyPack,onBehalfFixture,onBehalfProblemCopy}:{agentAdminContext?:AgentAdminContext|null;agentAdminCopy?:AgentAdministrationCopy;onSelectAgent?:(context:AgentAdminContext)=>void;transferView?:React.ComponentProps<typeof StaffTransfers>['view'];transferUnpostedRead?:React.ComponentProps<typeof StaffTransfers>['unpostedRead'];staffTransferCopyPack?:React.ComponentProps<typeof StaffTransfers>['copyPack'];fundingView?:React.ComponentProps<typeof StaffFundingRequests>['view'];staffFundingCopyPack?:React.ComponentProps<typeof StaffFundingRequests>['copyPack'];ledgerView?:React.ComponentProps<typeof StaffPostedLedger>['view'];staffLedgerCopyPack?:React.ComponentProps<typeof StaffPostedLedger>['copyPack'];floatView?:React.ComponentProps<typeof StaffAgentFloat>['view'];staffFloatCopyPack?:React.ComponentProps<typeof StaffAgentFloat>['copyPack'];supportView?:React.ComponentProps<typeof RecoveryLookup>['view'];supportCopyPack?:React.ComponentProps<typeof RecoveryLookup>['copyPack'];depositView?:React.ComponentProps<typeof StaffDeposits>['view'];staffDepositCopyPack?:React.ComponentProps<typeof StaffDeposits>['copyPack'];withdrawalView?:React.ComponentProps<typeof StaffWithdrawals>['view'];staffWithdrawalCopyPack?:React.ComponentProps<typeof StaffWithdrawals>['copyPack'];reasonView?:React.ComponentProps<typeof WithdrawalReasons>['view'];reasonCopyPack?:React.ComponentProps<typeof WithdrawalReasons>['copyPack'];statementFixture?:StatementDisplayFixture;statementCopyPack?:Partial<Record<keyof typeof statementCopy,string>>;copyPack?:Partial<Record<keyof typeof appCopy,string>>;confirmationCopyPack?:Partial<Record<keyof typeof confirmationCopy,string>>;frozenCopyPack?:Partial<Record<keyof typeof frozenCopy,string>>;frozenFixture?:FrozenReviewFixture;onBehalfCopyPack?:React.ComponentProps<typeof OnBehalfExamples>['copyPack'];onBehalfFixture?:React.ComponentProps<typeof OnBehalfExamples>['fixture'];onBehalfProblemCopy?:React.ComponentProps<typeof OnBehalfExamples>['problemCopy']}){const t=createTranslator(appCopy,copyPack);
 const profileText = createTranslator(agentAdminProfileCopy, agentAdminCopy?.profiles);
 const address = useSyncExternalStore(subscribeToNavigation, () => window.location.search + window.location.hash, () => '');
 const [localAgent, setLocalAgent] = useState(agentAdminContexts.current);
 const activeAgent = agentAdminContext === undefined ? localAgent : agentAdminContext;
 const [search, hash] = address.split('#');
 const adminPage = hash === adminHash.slice(1);
 const query = new URLSearchParams(search);
 const workPage = adminPage && query.has('agent-work');
 const pageHeading = profileText(workPage ? 'worklist' : 'heading');
 let agentPageHref = adminHash;
 if (query.has('agent-work') || query.has('agent-ref')) {
   query.delete('agent-work');
   query.delete('agent-ref');
   agentPageHref = window.location.pathname + (query.size ? '?' + query : '') + adminHash;
 }
 const previousPage = useRef(adminPage);
 useLayoutEffect(() => {
   if (adminPage) {
     previousPage.current = true;
     document.getElementById('agent-admin-heading')?.focus();
     // The shell's native #main link skips within this hash-routed page.
     const skipLink = document.querySelector<HTMLAnchorElement>('.skip-link[href="#main"]');
     const skipToContent = (event: MouseEvent) => {
       if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
       event.preventDefault();
       document.getElementById('main')?.focus();
     };
     skipLink?.addEventListener('click', skipToContent);
     return () => skipLink?.removeEventListener('click', skipToContent);
   } else if (previousPage.current) {
     const destination = document.getElementById(window.location.hash.slice(1));
     destination?.scrollIntoView();
     destination?.setAttribute('tabindex', '-1');
     destination?.focus({preventScroll: true});
   }
   previousPage.current = adminPage;
 }, [adminPage, workPage, search]);
 const [open,setOpen]=useState(false),[reviewed,setReviewed]=useState(false),[density,setDensity]=useState('comfortable');return <AppFrame appName={t('tenantBackoffice')} environmentLabel={t('u0ContractFixtures')} nav={<>{canReadAgentAdmin(activeAgent, 'agents.view') &&
   <a href={agentPageHref} onClick={navigateAgentView} aria-current={adminPage && !workPage ? 'page' : undefined}>{profileText('heading')}</a>}{(transferView===undefined || transferAccess(transferView)) && <a href="#staff-transfers">{createTranslator(staffTransferCopy,staffTransferCopyPack)('title')}</a>}<a href="#staff-funding-requests">{t('fundingRequests')}</a><a href="#staff-posted-ledger">{t('postedLedger')}</a><a href="#staff-agent-float">{t('agentFloat')}</a><a href="#staff-deposits">{t('deposits')}</a><a href="#staff-withdrawals">{t('withdrawals')}</a><a href="#withdrawal-reasons">{t('withdrawalReasons')}</a><a href="#support-lookup">{t('supportLookup')}</a><a href="#review" aria-current={adminPage ? undefined : "page"}>{t('reviewWorkbench')}</a><a href="#history">{t('historyPattern')}</a></>}>
 <DocumentTitle title={adminPage ? pageHeading + ' · ' + t('tenantBackoffice') : t('documentTitle')}/>
 {adminPage ? <>
   <h1 id="agent-admin-heading" tabIndex={-1}>{pageHeading}</h1>
 <div onClick={navigateAgentView}>
 {workPage ? <BoundWorklist key={search} context={activeAgent} copyPack={agentAdminCopy?.work}
   depositCopyPack={staffDepositCopyPack} withdrawalCopyPack={staffWithdrawalCopyPack}/> :
 <AgentAdminProfiles copyPack={{...agentAdminCopy?.profiles, heading: profileText('roster')}} context={activeAgent}
   presenceCopy={agentAdminCopy?.presence} rankingCopy={agentAdminCopy?.ranking}
   onSelect={agentAdminContext === undefined ? next => {setLocalAgent(next); onSelectAgent?.(next);} : onSelectAgent}>
   {(context, profile) => {
     const access = agentRosterAccess(context);
     return <Tabs label={t('agentDetails')} items={[
     {id: 'lifecycle', label: createTranslator(agentLifecycleCopy, agentAdminCopy?.lifecycle)('heading'), content: <AgentLifecycle context={context} copyPack={agentAdminCopy?.lifecycle}/>},
     {id: 'capabilities', label: createTranslator(agentCapabilityCopy, agentAdminCopy?.capabilities)('title'), content: <AgentCapabilities context={context} copyPack={agentAdminCopy?.capabilities}/>},
     {id: 'hierarchy', label: createTranslator(agentHierarchyCopy, agentAdminCopy?.hierarchy)('title'), content: <AgentHierarchy context={context} copyPack={agentAdminCopy?.hierarchy}/>},
     ...(access.presence ? [{id: 'presence', label: createTranslator(agentOpsPresenceCopy, agentAdminCopy?.presence)('heading'),
       content: <AgentOpsPresence context={context} profile={profile} copyPack={agentAdminCopy?.presence}/>}]: []),
     ...(access.deposits || access.withdrawals ? [{id: 'work', label: createTranslator(agentOpsWorkCopy, agentAdminCopy?.work)('heading'),
       content: <AgentOpsWork context={context} publicRef={profile.publicRef} copyPack={agentAdminCopy?.work}/>}]: []),
     ...(access.rank && canReadAgentAdmin(context, 'agents.view_performance')
       ? [{id: 'performance', label: createTranslator(agentOpsRankingCopy, agentAdminCopy?.ranking)('title'),
         content: <AgentOpsRanking context={context} publicRef={profile.publicRef} copyPack={agentAdminCopy?.ranking}/>}]: []),
     ...(canReadAgentAdmin(context, 'agent_payment_accounts.view')
       ? [{id: 'accounts', label: createTranslator(paymentAccountCopy, agentAdminCopy?.accounts)('heading'), content: <AgentPaymentAccounts context={context} copyPack={agentAdminCopy?.accounts}/>}]
       : [])
   ]}/>;}}
 </AgentAdminProfiles>}
 </div>
 </> : <><div className="page-heading"><div><p className="eyebrow">{t('foundationReviewTenantStaff')}</p><h1>{t('consequencesBeforeConfirmation')}</h1><p className="lead">{t('aFocusedReviewPatternForSensitiveStaff')}</p></div><StatusBadge label={t('contractReview')}/></div>
 <Notice title={t('localComponentReview')}>{t('noStaffSessionPermissionOrApprovedLoss')}</Notice>
 <StaffTransfers view={transferView} unpostedRead={transferUnpostedRead} copyPack={staffTransferCopyPack}/>
 <StaffFundingRequests view={fundingView} copyPack={staffFundingCopyPack}/>
 <StaffPostedLedger view={ledgerView} copyPack={staffLedgerCopyPack}/>
 <StaffAgentFloat view={floatView} copyPack={staffFloatCopyPack}/>
 <StaffDeposits view={depositView} copyPack={staffDepositCopyPack}/>
 <RecoveryLookup view={supportView} copyPack={supportCopyPack}/>
 <StaffWithdrawals view={withdrawalView} copyPack={staffWithdrawalCopyPack}/>
 <WithdrawalReasons view={reasonView} copyPack={reasonCopyPack}/>
 <section id="review" className="grid"><div className="panel"><p className="eyebrow">{t('severeConfirmationPattern')}</p><h2>{t('debtWriteOffReview')}</h2><p>{t('theConfirmationMustExplainTheEffectOn')}</p><Notice title={t('accessAndFloatDoNotChange')}>{t('writingOffDebtDoesNotRecordRecovered')}</Notice><Button onClick={()=>setOpen(true)}>{t('reviewSevereConfirmation')}</Button><p className="hint" role="status">{reviewed?t('confirmationInteractionReviewedNoApprovalOrWrite'):''}</p></div><div className="panel"><h2>{t('authorityAndApproval')}</h2><Timeline label={t('requiredLiveGates')} entries={[{label:t('permissionAndCurrentMfa'),detail:t('serverAuthorizationRequiredForTheExactCommand')},{label:t('distinctMakerAndChecker'),detail:t('approvalsMustBindTheSealedPayload')},{label:t('approvedPolicy'),detail:t('requiredBeforeTheMechanismCanBeEnabled')}]}/><StatusBadge label={t('notEnabled')} tone="warning"/></div></section>
 <section id="history" data-density={density}><div className="section-heading"><h2>{t('historyAndDensity')}</h2><Button onClick={()=>setDensity(density==='comfortable'?'compact':'comfortable')}>{density==='comfortable'?t('useCompactRows'):t('useComfortableRows')}</Button></div><ResponsiveTable caption={t('obligationDisplayStatesFixture')} columns={[t('disposition'),t('meaning'),t('floatEffect')]} rows={[{key:'writtenoff',cells:[<StatusBadge label={t('writtenOff')}/>,t('policyApprovedLossResolution'),t('noFloatChange')]},{key:'recovered',cells:[<StatusBadge label={t('recovered')} tone="positive"/>,t('separatelyVerifiedExternalReceipt'),t('noFloatCredit')]}]}/></section>
 <DangerousDialog reviewedContextId={JSON.stringify(['fixture-writeoff-01-preview-1',t('thisResolvesTheSelectedObligationAsWritten'),t('selectedObligationContractOnlyExample'),t('iUnderstandThatAccessAndFloatDo')])} severe open={open} title={t('reviewFullDebtWriteOff')} consequence={t('thisResolvesTheSelectedObligationAsWritten')} context={<p>{t('selectedObligationContractOnlyExample')}</p>} affirmation={t('iUnderstandThatAccessAndFloatDo')} auditNotice={t('aLiveRequestRequiresApprovedPolicyCurrent')} cancelLabel={t('cancel')} confirmLabel={t('reviewAffirmation')} onClose={()=>setOpen(false)} onConfirm={()=>{setOpen(false);setReviewed(true);}}/>
 <StatementExamples fixture={statementFixture} copyPack={statementCopyPack}/><ConfirmationExamples copyPack={confirmationCopyPack}/><FrozenReviewExamples copyPack={frozenCopyPack} fixture={frozenFixture}/><OnBehalfExamples copyPack={onBehalfCopyPack} fixture={onBehalfFixture} problemCopy={onBehalfProblemCopy}/></>}</AppFrame>;}
