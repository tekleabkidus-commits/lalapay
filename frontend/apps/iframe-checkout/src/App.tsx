import React, {useEffect, useState} from 'react';
import {Button, ChoiceField, DocumentTitle, Notice, Skeleton, StatusBadge} from '@lalapay/design-system';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';
import '@lalapay/design-system/styles.css';

const scenarios = {
  loading: 'loadingSession',
  submitted: 'submittedPreview',
  expired: 'sessionEnded',
  revoked: 'accessRemoved',
  offline: 'connectionUnavailable',
  notfound: 'recordUnavailable',
} as const;

type Scenario = keyof typeof scenarios;

// One consumed preview session has one bound deposit. Its observed times never advance on a local read.
const submittedDeposit = {
  submittedAt: '2026-09-10T10:00:00Z',
  observedAt: '2026-09-10T10:02:00Z',
} as const;
const elapsedMinutes = new Intl.NumberFormat('en-ET', {style: 'unit', unit: 'minute', unitDisplay: 'long'})
  .format((Date.parse(submittedDeposit.observedAt) - Date.parse(submittedDeposit.submittedAt)) / 60000);
type View = {scenario: Scenario; deposit: typeof submittedDeposit | null};

export function Checkout({copyPack = {}}: {copyPack?: Partial<Record<keyof typeof appCopy, string>>}) {
  const t = createTranslator(appCopy, copyPack);
  const [view, setView] = useState<View>({scenario: 'loading', deposit: null});
  const [refreshCount, setRefreshCount] = useState(0);

  useEffect(() => {
    // A restored preview has no freshly authorized bootstrap. Discard its prior observation.
    function clear() {
      setView({scenario: 'loading', deposit: null});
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
      deposit: scenario === 'submitted' ? submittedDeposit : scenario === 'offline' ? previous.deposit : null,
    }));
    setRefreshCount(0);
  }

  const {scenario, deposit} = view;
  const canRefresh = scenario === 'submitted' || scenario === 'offline';
  function refresh() {
    if (!canRefresh) return;
    if (scenario === 'submitted') setView({scenario, deposit: submittedDeposit});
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
        {deposit && <section aria-label={t('boundDepositPreview')}>
          <h2>{t(scenario === 'offline' ? 'lastKnownStatus' : 'submittedTitle')}</h2>
          <p>{t(scenario === 'offline' ? 'lastKnownSubmitted' : 'waitingForConfirmation')}</p>
          <p>{t('submittedAt')} <time dateTime={deposit.submittedAt}>{formatTimestamp(deposit.submittedAt, 'UTC')} UTC</time></p>
          <p>{t('observedAt')} <time dateTime={deposit.observedAt}>{formatTimestamp(deposit.observedAt, 'UTC')} UTC</time></p>
          <p>{t('elapsedAtObservation', {elapsed: elapsedMinutes})}</p>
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
