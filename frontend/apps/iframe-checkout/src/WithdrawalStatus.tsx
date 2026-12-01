import React from 'react';
import {Button} from '@lalapay/design-system';
import {holdPreviews, playerWithdrawalOutcome, terminalWithdrawals, type TerminalWithdrawal} from './withdrawal-outcomes';
import {appCopy} from './app-copy';

// Only player-visible observations enter the checkout. No internal workflow reason or financial outcome is supplied.
export const withdrawalPreviews = {
  ...terminalWithdrawals,
  ...holdPreviews,
  withdrawalFindingAgent: {status: 'findingAgent', observedAt: '2026-09-10T11:02:00Z', elapsedMinutes: 2},
  // At the shared 09:00 sample observation, the public processing status has lasted four minutes.
  withdrawalProcessing: {status: 'processing', observedAt: '2026-09-10T09:00:00Z', elapsedMinutes: 4},
} as const;
export type WithdrawalPreview = {status:'findingAgent' | 'processing'; observedAt:string; elapsedMinutes:number|null} | TerminalWithdrawal | {status:'HOLD_PENDING'; observedAt:string} | typeof holdPreviews[keyof typeof holdPreviews];

export function WithdrawalStatus({withdrawal, stale, newSample, t}: {
  withdrawal: WithdrawalPreview;
  stale: boolean;
  newSample?: () => void;
  t: (key: keyof typeof appCopy, values?: Record<string, string>) => string;
}) {
  const outcome = playerWithdrawalOutcome(withdrawal);
  if (outcome.status === 'unavailable') return <section aria-label={t('boundWithdrawalPreview')}><h2>{t('withdrawalOutcomeUnavailable')}</h2></section>;
  if (outcome.status === 'holdPending' || outcome.status === 'holdFailed') {
    const pending = outcome.status === 'holdPending';
    const title = stale ? 'lastKnownWithdrawal' : pending ? 'holdPendingTitle' : 'holdFailedTitle';
    return <section className="withdrawal-observation" aria-label={t('boundWithdrawalPreview')}>
      <h2 tabIndex={-1} data-journey-heading>{t(title)}</h2>
      {pending ? <p><span aria-hidden="true" className={stale ? undefined : 'hold-spinner'}/>{t(stale ? 'lastHoldPending' : 'holdPendingMessage')}</p>
        : <p>{t(outcome.failureClass === 'balance' ? 'holdBalanceMessage' : 'holdProviderMessage')}</p>}
      <p>{t('observedAt')} <time dateTime={outcome.observedAt}>{outcome.formattedTime} UTC</time></p>
      {!pending && !stale && newSample && <Button kind="primary" onClick={newSample}>{t('newSampleWithdrawal')}</Button>}
    </section>;
  }
  if (outcome.status === 'confirmed' || outcome.status === 'cancelled') {
    const title = stale ? 'lastKnownWithdrawal' : outcome.status === 'confirmed' ? 'withdrawalPaid' : 'withdrawalCancelled';
    return <section className="withdrawal-observation" aria-label={t('boundWithdrawalPreview')}>
      <h2>{t(title)}</h2>
      {outcome.status === 'confirmed' && <>
        <p>{t(stale ? 'lastPaidObservation' : 'paidObservation')}</p>
        <dl className="withdrawal-times"><div><dt>{t('payoutDestination')}</dt><dd>{outcome.masked}</dd></div></dl>
      </>}
      {outcome.status === 'cancelled' && <>
        <p>{t(stale ? 'lastCancelledObservation' : 'cancelledObservation')}</p>
        <p>{t(({destinationIssue:'destinationIssueGuidance',operational:'operationalGuidance',generic:'operationalGuidance',
          playerCancelled:'playerCancelledGuidance',providerCancelled:'providerCancelledGuidance'} as const)[outcome.category])}</p>
      </>}
      <p>{t('observedAt')} <time dateTime={outcome.observedAt}>{outcome.formattedTime} UTC</time></p>
    </section>;
  }
  const finding = outcome.status === 'findingAgent';
  const minutes = outcome.elapsedMinutes === null ? null : new Intl.NumberFormat('en-ET', {style: 'unit', unit: 'minute', unitDisplay: 'long'}).format(outcome.elapsedMinutes);
  return <section className="withdrawal-observation" aria-label={t('boundWithdrawalPreview')}>
    <h2>{t(stale ? 'lastKnownWithdrawal' : finding ? 'findingAgent' : 'withdrawalProcessingTitle')}</h2>
    <p>{t(stale
      ? finding ? 'lastFindingAgent' : 'lastProcessing'
      : finding ? 'findingAgentDetail' : 'processingDetail')}</p>
    <dl className="withdrawal-times">
      {minutes !== null && <div><dt>{t(finding ? 'elapsedWithdrawal' : 'processingElapsed')}</dt><dd>{minutes}</dd></div>}
      <div><dt>{t('observedAt')}</dt><dd><time dateTime={outcome.observedAt}>{outcome.formattedTime} UTC</time></dd></div>
    </dl>
  </section>;
}
