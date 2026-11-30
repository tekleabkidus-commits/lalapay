import React, {useEffect, useLayoutEffect, useRef, useState} from 'react';
import {Button, ChoiceField, DocumentTitle, Notice, Skeleton, StatusBadge} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';
import {depositPreviews, type DepositPreview} from './deposit-preview';
import {DepositStatus, depositObservationTimes, formatReceiptAmounts} from './DepositStatus';
import {DepositInstructions} from './DepositInstructions';
import {DestinationReview} from './DestinationReview';
import {playerWithdrawalOutcome} from './withdrawal-outcomes';
import {WithdrawalStatus, withdrawalPreviews, type WithdrawalPreview} from './WithdrawalStatus';
import '@lalapay/design-system/styles.css';
import './checkout.css';

const scenarios = {
  loading: 'loadingSession',
  depositInstructions: 'depositInstructionsTitle',
  withdrawalConfirmed: 'withdrawalPaid',
  withdrawalCancelled: 'withdrawalCancelled',
  withdrawalDestination: 'reviewDestinationPreview',
  withdrawalHoldPending: 'holdPendingChoice',
  withdrawalHoldBalance: 'holdBalanceChoice',
  withdrawalHoldProvider: 'holdProviderChoice',
  withdrawalFindingAgent: 'findingAgentPreview',
  withdrawalProcessing: 'processingPreview',
  submitted: 'submittedPreview',
  confirming: 'confirmingPreview',
  confirmedExact: 'exactPreview',
  confirmedDownward: 'downwardPreview',
  confirmedUpward: 'upwardPreview',
  missingObservation: 'missingObservationPreview',
  missingReceipt: 'missingReceiptPreview',
  paymentNotFound: 'paymentNotFoundPreview',
  paymentWindowExpired: 'paymentWindowExpiredPreview',
  expired: 'sessionEnded',
  revoked: 'accessRemoved',
  offline: 'connectionUnavailable',
  notfound: 'recordUnavailable',
} as const;

type Scenario = keyof typeof scenarios;

type BoundObservation =
  | {direction: 'deposit'; value: DepositPreview}
  | {direction: 'withdrawal'; value: WithdrawalPreview};
type View = {scenario: Scenario; observation: BoundObservation | null};

function previewFor(scenario: Scenario): BoundObservation | null {
  if (Object.hasOwn(withdrawalPreviews, scenario)) {
    return {direction: 'withdrawal', value: withdrawalPreviews[scenario as keyof typeof withdrawalPreviews]};
  }
  if (Object.hasOwn(depositPreviews, scenario)) {
    return {direction: 'deposit', value: depositPreviews[scenario as keyof typeof depositPreviews]};
  }
  return null;
}
const refreshCopy = {
  submitted: 'submittedRefresh', confirming: 'confirmingRefresh', confirmed: 'confirmedRefresh',
  paymentNotFound: 'paymentNotFoundRefresh', paymentWindowExpired: 'paymentWindowExpiredRefresh',
} as const;

export function Checkout({copyPack = {}}: {copyPack?: Partial<Record<keyof typeof appCopy, string>>}) {
  const t = createTranslator(appCopy, copyPack);
  const [view, setView] = useState<View>({scenario: 'loading', observation: null});
  const [refreshCount, setRefreshCount] = useState(0);

  useEffect(() => {
    // A restored preview has no freshly authorized bootstrap. Discard its prior observation.
    function clear() {
      setView({scenario: 'loading', observation: null});
      setRefreshCount(0);
    }
    function hide() { if (document.visibilityState === 'hidden') clear(); }
    function restore(event: PageTransitionEvent) { if (event.persisted) clear(); }
    document.addEventListener('visibilitychange', hide);
    window.addEventListener('pagehide', clear);
    window.addEventListener('pageshow', restore);
    return () => {
      document.removeEventListener('visibilitychange', hide);
      window.removeEventListener('pagehide', clear);
      window.removeEventListener('pageshow', restore);
    };
  }, []);

  function choose(value: string) {
    const scenario = Object.hasOwn(scenarios, value) ? value as Scenario : 'notfound';
    setView(previous => ({
      scenario,
      observation: scenario === 'offline' ? previous.observation : previewFor(scenario),
    }));
    setRefreshCount(0);
  }

  const card = useRef<HTMLDivElement>(null);
  const focusNextHeading = useRef(false);
  function openSample(scenario: Scenario) {
    focusNextHeading.current = true;
    choose(scenario);
  }
  const {scenario, observation} = view;
  useLayoutEffect(() => {
    if (focusNextHeading.current) card.current?.querySelector<HTMLElement>('[data-journey-heading]')?.focus();
    focusNextHeading.current = false;
  }, [scenario]);
  const deposit = observation?.direction === 'deposit' ? observation.value : null;
  const withdrawal = observation?.direction === 'withdrawal' ? observation.value : null;
  const canRefresh = observation !== null || scenario === 'offline';
  const reviewingDestination = scenario === 'withdrawalDestination';
  const showingInstructions = scenario === 'depositInstructions';
  const canSwitchDirection = showingInstructions || reviewingDestination || (observation !== null && scenario !== 'offline');
  function refreshMessage() {
    if (scenario === 'offline') return t('offlineRefresh');
    if (withdrawal) {
      const outcome = playerWithdrawalOutcome(withdrawal);
      if (outcome.status === 'unavailable') return t('withdrawalOutcomeUnavailable');
      if (outcome.status === 'holdPending') return t('refreshHoldPending');
      if (outcome.status === 'holdFailed') return t('refreshHoldFailed');
      if (outcome.status === 'confirmed' || outcome.status === 'cancelled') return t('terminalPreviewChecked');
      return t(outcome.status === 'findingAgent' ? 'refreshFinding' : 'refreshProcessing');
    }
    if (deposit && !depositObservationTimes(deposit)) return t('depositStatusUnavailable');
    if (deposit?.status === 'confirmed' && !formatReceiptAmounts(deposit)) return t('receiptAmountsUnavailable');
    return deposit ? t(refreshCopy[deposit.status]) : '';
  }
  function refresh() {
    if (!canRefresh) return;
    if (scenario !== 'offline') setView({scenario, observation: previewFor(scenario)});
    setRefreshCount(count => count + 1);
  }

  return <div className="checkout-page checkout-preview">
    <DocumentTitle title={t('documentTitle')}/>
    <a className="skip-link" href="#main">{t('skipToContent')}</a>
    <header className="checkout-rail"><div className="rail-inner">
      <span className="checkout-wordmark">{t('lalapay')}<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24"><path d="M4 20 20 4M7 4h13v13" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"/></svg></span>
      <StatusBadge label={t('checkoutPreview')}/>
    </div></header>
    <main id="main" tabIndex={-1} className="checkout-layout">
      <section className="checkout-guide">
        <p className="eyebrow">{t('checkoutFoundationReview')}</p>
        <h1>{t('yourPaymentClearlyExplained')}</h1>
        <p className="lead">{t('chooseSampleStatus')}</p>
        <Notice title={t('contractOnlyReview')}>{t('noCheckoutCredentialPaymentOrParentPage')}</Notice>
      </section>
      <section className="checkout-card" aria-label={t('paymentCheckout')}>
        <header className="checkout-topline">{t('paymentCheckout')}</header>
        <div ref={card} className="checkout-card-body">
          <div className="payment-direction" role="group" aria-label={t('previewPaymentType')}>
            <button type="button" aria-pressed={showingInstructions || !!deposit} disabled={!canSwitchDirection} onClick={() => { if (!showingInstructions && !deposit) choose('submitted'); }}>{t('depositDirection')}</button>
            <button type="button" aria-pressed={reviewingDestination || !!withdrawal} disabled={!canSwitchDirection} onClick={() => { if (!reviewingDestination && !withdrawal) choose('withdrawalFindingAgent'); }}>{t('withdrawalDirection')}</button>
          </div>
          <ChoiceField label={t('reviewSessionState')} value={scenario} onChange={choose}
            options={Object.entries(scenarios).map(([value, label]) => ({value, label: t(label)}))}/>
          {scenario === 'loading' && <Skeleton label={t('loadingCheckoutSession')}/>}
          {scenario === 'expired' && <Notice title={t('thisCheckoutSessionHasEnded')}>{t('returnToTheSiteToStartA')}</Notice>}
          {scenario === 'offline' && <Notice title={t('connectionUnavailable')} tone="warning">{t('reconnectToCheckTheLatestStatusNo')}</Notice>}
          {(scenario === 'revoked' || scenario === 'notfound') &&
            <Notice title={t('thisRecordIsUnavailable')}>{t('returnToTheSiteForHelpWith')}</Notice>}
          {showingInstructions && <DepositInstructions t={t} showSubmitted={() => choose('submitted')} showExpired={() => choose('paymentWindowExpired')}/>}
          {reviewingDestination && <DestinationReview t={t} showHold={() => openSample('withdrawalHoldPending')} showProcessing={() => choose('withdrawalProcessing')}/>}
          {deposit && <DepositStatus deposit={deposit} stale={scenario === 'offline'} t={t}/>}
          {withdrawal && <WithdrawalStatus withdrawal={withdrawal} newSample={() => openSample('withdrawalDestination')} stale={scenario === 'offline'} t={t}/>}
          {canRefresh && <Button kind="primary" onClick={refresh}>{t('refreshPreview')}</Button>}
          {canRefresh && <div role="status">{refreshCount > 0 &&
            <span key={refreshCount}>{refreshMessage()}</span>}</div>}
          {!reviewingDestination && !showingInstructions && <Button disabled>{t('continue')}</Button>}
        </div>
        <footer className="checkout-bottom">{t('paymentDetailsAndAllowedActionsComeFrom')}</footer>
      </section>
    </main>
    <footer className="checkout-version">{t('u0IsolatedCheckoutArtifact')}</footer>
  </div>;
}
