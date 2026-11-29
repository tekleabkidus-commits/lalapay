import React from 'react';
import {formatMoney, formatTimestamp} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';
import type {DepositPreview} from './deposit-preview';

type Translate = (key: keyof typeof appCopy, values?: Record<string, string>) => string;
type ConfirmedDeposit = Extract<DepositPreview, {status: 'confirmed'}>;

// Read the two independently supplied decimals as one receipt. A missing value cannot stand in for the other.
export function formatReceiptAmounts(deposit: ConfirmedDeposit) {
  const {requested, credited, currency} = deposit;
  // backend/11 §§3,6: the V1 posted-money projection is ETB with exactly two fractional digits.
  function isPostedAmount(value: unknown): value is string {
    return typeof value === 'string' && /^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(value) && value !== '0.00';
  }
  if (currency !== 'ETB' || !isPostedAmount(requested) || !isPostedAmount(credited)) return null;
  return {requested: formatMoney(requested, currency), credited: formatMoney(credited, currency)};
}

const statusTitle = {
  submitted: 'submittedTitle', confirming: 'confirmingTitle', confirmed: 'confirmedTitle',
  paymentNotFound: 'paymentNotFoundTitle', paymentWindowExpired: 'paymentWindowExpiredTitle',
} as const;
export function DepositStatus({deposit, stale, t}: {deposit: DepositPreview; stale: boolean; t: Translate}) {
  const amounts = deposit.status === 'confirmed' ? formatReceiptAmounts(deposit) : null;
  const unavailable = deposit.status === 'confirmed' && !amounts;
  return <section aria-label={t('boundDepositPreview')}>
    <h2>{t(unavailable ? 'receiptUnavailable' : stale ? 'lastKnownStatus' : statusTitle[deposit.status])}</h2>
    {deposit.status === 'submitted' && <>
      <p>{t(stale ? 'lastKnownSubmitted' : 'waitingForConfirmation')}</p>
      <p>{t('submittedAt')} <time dateTime={deposit.submittedAt}>{formatTimestamp(deposit.submittedAt, 'UTC')} UTC</time></p>
    </>}
    {deposit.status === 'confirming' && <p>{t(stale ? 'lastKnownConfirming' : 'confirmingDescription')}</p>}
    {deposit.status === 'paymentNotFound' && <>
      <p>{t(stale ? 'lastKnownNotFound' : 'paymentNotFoundDescription')}</p>
      <p>{t('paymentNotFoundHelp')}</p>
    </>}
    {deposit.status === 'paymentWindowExpired' && <>
      <p>{t(stale ? 'lastKnownWindowExpired' : 'paymentWindowExpiredDescription')}</p>
      <p>{t('paidAfterWindowHelp')}</p>
      <p>{t('unpaidAfterWindowHelp')}</p>
    </>}
    {unavailable && <p>{t('receiptAmountsUnavailable')}</p>}
    {deposit.status === 'confirmed' && amounts && <>
      {stale && <p>{t('lastKnownConfirmed')}</p>}
      <dl>
        <dt>{t('requestedAmount')}</dt><dd>{amounts.requested}</dd>
        <dt>{t('creditedAmount')}</dt><dd>{amounts.credited}</dd>
      </dl>
      <p>{t('paymentMethod', {method: deposit.method})}</p>
    </>}
    <p>{t('observedAt')} <time dateTime={deposit.observedAt}>{formatTimestamp(deposit.observedAt, 'UTC')} UTC</time></p>
    {deposit.status === 'submitted' && <p>{t('elapsedAtObservation', {
      elapsed: new Intl.NumberFormat('en-ET', {style: 'unit', unit: 'minute', unitDisplay: 'long'})
        .format((Date.parse(deposit.observedAt) - Date.parse(deposit.submittedAt)) / 60000),
    })}</p>}
  </section>;
}
