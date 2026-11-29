import React from 'react';
import {formatMoney, formatTimestamp} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';
import type {DepositPreview} from './deposit-preview';

type Translate = (key: keyof typeof appCopy, values?: Record<string, string>) => string;
type ConfirmedDeposit = Extract<DepositPreview, {status: 'confirmed'}>;

// Read the two independently supplied decimals as one receipt. A missing value cannot stand in for the other.
export function formatReceiptAmounts(deposit: ConfirmedDeposit) {
  const amounts = [deposit.requested, deposit.credited];
  if (typeof deposit.currency !== 'string' || amounts.some(value =>
    typeof value !== 'string' || value.startsWith('-') || !/[1-9]/.test(value))) return null;
  try {
    return {
      requested: formatMoney(deposit.requested, deposit.currency),
      credited: formatMoney(deposit.credited, deposit.currency),
    };
  } catch {
    return null;
  }
}

function Receipt({deposit, t}: {deposit: ConfirmedDeposit; t: Translate}) {
  const amounts = formatReceiptAmounts(deposit);
  return <>
    {amounts ? <dl>
      <dt>{t('requestedAmount')}</dt><dd>{amounts.requested}</dd>
      <dt>{t('creditedAmount')}</dt><dd>{amounts.credited}</dd>
    </dl> : <p>{t('receiptAmountsUnavailable')}</p>}
    <p>{t('paymentMethod', {method: deposit.method})}</p>
  </>;
}

const statusTitle = {submitted: 'submittedTitle', confirming: 'confirmingTitle', confirmed: 'confirmedTitle'} as const;
export function DepositStatus({deposit, stale, t}: {deposit: DepositPreview; stale: boolean; t: Translate}) {
  return <section aria-label={t('boundDepositPreview')}>
    <h2>{t(stale ? 'lastKnownStatus' : statusTitle[deposit.status])}</h2>
    {deposit.status === 'submitted' && <>
      <p>{t(stale ? 'lastKnownSubmitted' : 'waitingForConfirmation')}</p>
      <p>{t('submittedAt')} <time dateTime={deposit.submittedAt}>{formatTimestamp(deposit.submittedAt, 'UTC')} UTC</time></p>
    </>}
    {deposit.status === 'confirming' && <p>{t(stale ? 'lastKnownConfirming' : 'confirmingDescription')}</p>}
    {deposit.status === 'confirmed' && <>
      {stale && <p>{t('lastKnownConfirmed')}</p>}
      <Receipt deposit={deposit} t={t}/>
    </>}
    <p>{t('observedAt')} <time dateTime={deposit.observedAt}>{formatTimestamp(deposit.observedAt, 'UTC')} UTC</time></p>
    {deposit.status === 'submitted' && <p>{t('elapsedAtObservation', {
      elapsed: new Intl.NumberFormat('en-ET', {style: 'unit', unit: 'minute', unitDisplay: 'long'})
        .format((Date.parse(deposit.observedAt) - Date.parse(deposit.submittedAt)) / 60000),
    })}</p>}
  </section>;
}
