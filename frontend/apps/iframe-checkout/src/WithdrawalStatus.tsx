import React from 'react';
import {formatTimestamp} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';

// Only player-visible observations enter the checkout. No internal workflow reason or financial outcome is supplied.
export const withdrawalPreviews = {
  withdrawalFindingAgent: {status: 'findingAgent', observedAt: '2026-09-10T11:02:00Z', elapsedMinutes: 2},
  withdrawalProcessing: {status: 'processing', observedAt: '2026-09-10T11:05:00Z', elapsedMinutes: 5},
} as const;
export type WithdrawalPreview = typeof withdrawalPreviews[keyof typeof withdrawalPreviews];

export function WithdrawalStatus({withdrawal, stale, t}: {
  withdrawal: WithdrawalPreview;
  stale: boolean;
  t: (key: keyof typeof appCopy, values?: Record<string, string>) => string;
}) {
  const finding = withdrawal.status === 'findingAgent';
  const minutes = new Intl.NumberFormat('en-ET', {style: 'unit', unit: 'minute', unitDisplay: 'long'}).format(withdrawal.elapsedMinutes);
  return <section className="withdrawal-observation" aria-label={t('boundWithdrawalPreview')}>
    <h2>{t(stale ? 'lastKnownWithdrawal' : finding ? 'findingAgent' : 'withdrawalProcessingTitle')}</h2>
    <p>{t(stale
      ? finding ? 'lastFindingAgent' : 'lastProcessing'
      : finding ? 'findingAgentDetail' : 'processingDetail')}</p>
    <dl className="withdrawal-times">
      <div><dt>{t('elapsedWithdrawal')}</dt><dd>{minutes}</dd></div>
      <div><dt>{t('observedAt')}</dt><dd><time dateTime={withdrawal.observedAt}>{formatTimestamp(withdrawal.observedAt, 'UTC')} UTC</time></dd></div>
    </dl>
  </section>;
}
