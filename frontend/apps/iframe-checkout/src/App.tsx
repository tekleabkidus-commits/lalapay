import React, {useEffect, useState} from 'react';
import {Button, ChoiceField, DocumentTitle, Notice, Skeleton, StatusBadge} from '@lalapay/design-system';
import {createTranslator, formatMoney, formatTimestamp} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';
import {statusPreviews, type StatusObservation} from './status-previews';
import '@lalapay/design-system/styles.css';

const scenarios = {
  loading: 'loadingSession',
  submitted: 'submittedPreview',
  confirmed: 'confirmedPreview',
  confirmedLess: 'confirmedLessPreview',
  confirmedMore: 'confirmedMorePreview',
  paymentNotFound: 'paymentNotFoundPreview',
  paymentExpired: 'paymentExpiredPreview',
  noAgent: 'noAgentPreview',
  withdrawalWaiting: 'withdrawalWaitingPreview',
  withdrawalProcessing: 'withdrawalProcessingPreview',
  withdrawalPaid: 'withdrawalPaidPreview',
  withdrawalCancelPending: 'withdrawalCancelPendingPreview',
  withdrawalCancelledByPlayer: 'withdrawalCancelledByPlayerPreview',
  withdrawalCancelledByProvider: 'withdrawalCancelledByProviderPreview',
  withdrawalDestinationIssue: 'withdrawalDestinationIssuePreview',
  withdrawalCancelled: 'withdrawalCancelledPreview',
  withdrawalStartFailed: 'withdrawalStartFailedPreview',
  providerUnavailable: 'providerUnavailablePreview',
  checkoutError: 'checkoutErrorPreview',
  expired: 'sessionEnded',
  revoked: 'accessRemoved',
  offline: 'connectionUnavailable',
  notfound: 'recordUnavailable',
} as const;

type Scenario = keyof typeof scenarios;

// One consumed preview session has one bound observation. Its observed times never advance on a local read.
const submittedDeposit = {
  state: 'submitted',
  submittedAt: '2026-09-10T10:00:00Z',
  observedAt: '2026-09-10T10:02:00Z',
} as const;
const minutes = new Intl.NumberFormat('en-ET', {style: 'unit', unit: 'minute', unitDisplay: 'long'});
function elapsedAtObservation(startedAt: string, observedAt: string) {
  return minutes.format((Date.parse(observedAt) - Date.parse(startedAt)) / 60000);
}
type ConfirmedDeposit = {
  state: 'confirmed';
  credited: string;
  currency: string;
  observedAt: string;
  customization?: {requested: string; methodNote: 'bankTransferCreditNote'};
};
type Observation = typeof submittedDeposit | ConfirmedDeposit | StatusObservation;
const confirmedDeposit: ConfirmedDeposit = {
  state: 'confirmed', credited: '100.00', currency: 'ETB', observedAt: '2026-09-10T10:05:00Z',
};
const customization = {requested: '100.00', methodNote: 'bankTransferCreditNote'} as const;
const observations: Partial<Record<Scenario, Observation>> = {
  ...statusPreviews,
  submitted: submittedDeposit,
  confirmed: confirmedDeposit,
  confirmedLess: {...confirmedDeposit, credited: '80.00', customization},
  confirmedMore: {...confirmedDeposit, credited: '120.00', customization},
};
type View = {scenario: Scenario; observation: Observation | null};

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
      observation: scenario === 'offline' ? previous.observation : observations[scenario] ?? null,
    }));
    setRefreshCount(0);
  }

  const {scenario, observation} = view;
  const canRefresh = scenario === 'submitted' || scenario === 'offline';
  function refresh() {
    if (!canRefresh) return;
    if (scenario === 'submitted') setView({scenario, observation: submittedDeposit});
    setRefreshCount(count => count + 1);
  }

  return <div className="checkout-page">
    <DocumentTitle title={t('documentTitle')}/>
    <a className="skip-link" href="#main">{t('skipToContent')}</a>
    <header className="checkout-header">
      <span className="brand"><span className="brand-symbol" aria-hidden="true">{t('l')}</span>{t('lalapay')}</span>
      <StatusBadge label={t('checkoutPreview')}/>
    </header>
    <main id="main" tabIndex={-1}>
      <p className="eyebrow">{t('checkoutFoundationReview')}</p>
      <h1>{t('yourPaymentClearlyExplained')}</h1>
      <p className="lead">{t('thisIsolatedShellWaitsForAValid')}</p>
      <Notice title={t('contractOnlyReview')}>{t('noCheckoutCredentialPaymentOrParentPage')}</Notice>
      <section className="panel">
        <ChoiceField label={t('reviewSessionState')} value={scenario} onChange={choose}
          options={Object.entries(scenarios).map(([value, label]) => ({value, label: t(label)}))}/>
        {scenario === 'loading' && <Skeleton label={t('loadingCheckoutSession')}/>}
        {scenario === 'expired' && <Notice title={t('thisCheckoutSessionHasEnded')}>{t('returnToTheSiteToStartA')}</Notice>}
        {scenario === 'offline' && <Notice title={t('connectionUnavailable')} tone="warning">{t('reconnectToCheckTheLatestStatusNo')}</Notice>}
        {(scenario === 'revoked' || scenario === 'notfound') &&
          <Notice title={t('thisRecordIsUnavailable')}>{t('returnToTheSiteForHelpWith')}</Notice>}
        {scenario === 'providerUnavailable' && <Notice title={t('providerUnavailableTitle')}>{t('providerUnavailableGuidance')}</Notice>}
        {scenario === 'checkoutError' && <Notice title={t('checkoutErrorTitle')}>
          <p>{t('checkoutErrorGuidance')}</p><dl><dt>{t('supportReference')}</dt><dd>CHECKOUT-EXAMPLE-001</dd></dl>
        </Notice>}
        {observation && <section aria-label={t(observation.state === 'status' && observation.surface === 'withdrawal' ? 'boundWithdrawalPreview' : 'boundDepositPreview')}>
          {observation.state === 'submitted' ? <>
            <h2>{t(scenario === 'offline' ? 'lastKnownStatus' : 'submittedTitle')}</h2>
            <p>{t(scenario === 'offline' ? 'lastKnownSubmitted' : 'waitingForConfirmation')}</p>
            <p>{t('submittedAt')} <time dateTime={observation.submittedAt}>{formatTimestamp(observation.submittedAt, 'UTC')} UTC</time></p>
          </> : observation.state === 'confirmed' ? <>
            <h2>{t(scenario === 'offline' ? 'lastKnownStatus' : 'confirmedTitle')}</h2>
            {scenario === 'offline' && <p>{t('lastKnownConfirmed')}</p>}
            <dl>
              {observation.customization && <>
                <dt>{t('requestedAmount')}</dt><dd>{formatMoney(observation.customization.requested, observation.currency)}</dd>
              </>}
              <dt>{t('creditedAmount')}</dt><dd>{formatMoney(observation.credited, observation.currency)}</dd>
            </dl>
            {observation.customization && <p>{t(observation.customization.methodNote)}</p>}
          </> : <>
            <h2>{t(scenario === 'offline' ? 'lastKnownStatus' : observation.title)}</h2>
            {scenario === 'offline' && <p>{t(observation.title)}</p>}
            {observation.guidance && <p>{t(observation.guidance)}</p>}
            {observation.publicReference && <dl><dt>{t('paymentReference')}</dt><dd>{observation.publicReference}</dd></dl>}
            {observation.maskedDestination && <dl><dt>{t('payoutDestination')}</dt><dd>{observation.maskedDestination}</dd></dl>}
            {observation.fundsReturned && <p>{t('fundsReturned')}</p>}
            {observation.waitingSince && <p>{t('elapsedAtObservation', {elapsed: elapsedAtObservation(observation.waitingSince, observation.observedAt)})}</p>}
          </>}
          <p>{t('observedAt')} <time dateTime={observation.observedAt}>{formatTimestamp(observation.observedAt, 'UTC')} UTC</time></p>
          {observation.state === 'submitted' && <p>{t('elapsedAtObservation', {elapsed: elapsedAtObservation(observation.submittedAt, observation.observedAt)})}</p>}
        </section>}
        {canRefresh && <Button onClick={refresh}>{t('refreshPreview')}</Button>}
        {canRefresh && <div role="status">{refreshCount > 0 &&
          <span key={refreshCount}>{t(scenario === 'offline' ? 'offlineRefresh' : 'submittedRefresh')}</span>}</div>}
        <Button disabled>{t('continue')}</Button>
      </section>
      <p className="hint">{t('paymentDetailsAndAllowedActionsComeFrom')}</p>
    </main>
    <footer className="micro">{t('u0IsolatedCheckoutArtifact')}</footer>
  </div>;
}
