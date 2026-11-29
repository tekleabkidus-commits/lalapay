export const displayCopy=Object.freeze({unavailable:'Unavailable'});
export type DisplayCopyPack=Partial<Record<keyof typeof displayCopy,string>>;
/** Display-only decimal formatting. No money arithmetic or scale inference. */
export function formatMoney(amount: string | null, currency: string, locale = 'en-ET', copy:DisplayCopyPack = {}): string {
  if (amount === null) return typeof copy.unavailable==='string'?copy.unavailable:displayCopy.unavailable;
  if (!/^[A-Z]{3}$/.test(currency) || !/^-?(?:0|[1-9]\d*)(?:\.\d+)?$/.test(amount)) {
    throw new Error('Invalid decimal-string display input');
  }
  const negative = amount.startsWith('-');
  const [whole, fraction] = amount.replace(/^-/, '').split('.');
  const formatter = new Intl.NumberFormat(locale, { maximumFractionDigits: 0 });
  const separator = new Intl.NumberFormat(locale).formatToParts(1.1).find(p => p.type === 'decimal')?.value ?? '.';
  const digits = new Intl.NumberFormat(locale, { useGrouping: false });
  const fractional = fraction === undefined ? '' : separator + [...fraction].map(d => digits.format(Number(d))).join('');
  return `${negative ? '−' : ''}${formatter.format(BigInt(whole))}${fractional} ${currency}`;
}
export function isCalendarDate(day: string): boolean {
  if (typeof day !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(day)) return false;
  const date = new Date(day + 'T00:00:00Z');
  return Number.isFinite(date.getTime()) && date.toISOString().slice(0, 10) === day;
}

function parseUtcTimestamp(utc: string) {
  const match = typeof utc === 'string' &&
    /^(\d{4}-\d{2}-\d{2})T(\d{2}):([0-5]\d)(?::([0-5]\d)(?:\.(\d+))?)?(?:Z|\+00:00)$/.exec(utc);
  if (!match || !isCalendarDate(match[1])) throw new Error('UTC timestamp required');
  const [, day, hour, minute, second = '00', fraction = ''] = match;
  if (hour === '24' && (minute !== '00' || second !== '00' || /[1-9]/.test(fraction))) {
    throw new Error('Invalid end of day');
  }
  const wholeSecondMs = Date.parse(day + 'T' + hour + ':' + minute + ':' + second + 'Z');
  if (!Number.isFinite(wholeSecondMs)) throw new Error('UTC timestamp required');
  return {wholeSecondMs, fraction: fraction.replace(/0+$/, '')};
}

/** Compare UTC instants without rounding away a supplied fractional second. */
export function compareUtcTimestamps(left: string, right: string): number {
  const a = parseUtcTimestamp(left), b = parseUtcTimestamp(right);
  if (a.wholeSecondMs !== b.wholeSecondMs) return a.wholeSecondMs - b.wholeSecondMs;
  return a.fraction < b.fraction ? -1 : a.fraction > b.fraction ? 1 : 0;
}

export function formatTimestamp(utc: string, timeZone: string, locale = 'en-ET'): string {
  if (typeof timeZone !== 'string' || !timeZone || /^[+-]/.test(timeZone)) {
    throw new Error('Named timezone required');
  }
  const {wholeSecondMs} = parseUtcTimestamp(utc);
  return new Intl.DateTimeFormat(locale, {timeZone, dateStyle:'medium',timeStyle:'short'}).format(wholeSecondMs);
}
/** A missing or malformed server time has no local substitute. */
export function tryFormatTimestamp(utc: string | undefined, timeZone: string, locale = 'en-ET'): string | null {
  if (utc === undefined) return null;
  try { return formatTimestamp(utc, timeZone, locale); }
  catch { return null; }
}
export function safeExternalUrl(value: string): string | null {
  try { const url = new URL(value); return ['https:', 'tel:', 'mailto:'].includes(url.protocol) ? url.href : null; } catch { return null; }
}
export function createTranslator<T extends Record<string, string>>(base: T, pack: Partial<Record<keyof T, string>> = {}) {
  return (key: keyof T, values: Record<string,string> = {}): string =>
    (pack[key] ?? base[key]).replace(/\{(\w+)\}/g, (token, name: string) => values[name] ?? token);
}
export {protectedReasons,protectedDefinition,seededReasons,validReason,type ReasonRow} from './withdrawal-reasons';

import {floatFields, type FloatAccountAmounts, type FloatAccountScope, type FloatAccountSnapshot} from './float-account';
export {floatAccountExamples, floatFields, type FloatAccountAmounts, type FloatAccountScope, type FloatAccountSnapshot} from './float-account';

/** Both callers establish their own realm and entitlement before projecting a complete account observation. */
export function displayFloatAccount(scope:FloatAccountScope, snapshot:FloatAccountSnapshot|null):FloatAccountAmounts|null {
  if (!scope || !snapshot || ![scope.tenant,scope.agent,scope.account].every(key=>typeof key==='string' && !!key.trim())
    || typeof scope.currency!=='string' || !/^[A-Z]{3}$/.test(scope.currency) || !Number.isInteger(scope.minorUnits)
    || scope.minorUnits<0 || scope.minorUnits>4 || !Number.isSafeInteger(scope.revision) || scope.revision<0
    || !tryFormatTimestamp(scope.asOf,'UTC')
    || (['tenant','agent','account','currency','minorUnits','revision','asOf'] as const).some(key=>scope[key]!==snapshot[key])) return null;
  for (const field of floatFields) {
    const amount=snapshot[field];
    if (typeof amount!=='string' || !/^[0-9]{1,16}(?:\.[0-9]{1,4})?$/.test(amount) || (amount.split('.')[1]?.length ?? 0)!==scope.minorUnits) return null;
  }
  // Direct comparisons guard impossible component bounds. The amounts themselves are never calculated here.
  const book=BigInt(snapshot.ledger_balance.replace('.',''));
  const components=[snapshot.routing_exposure,snapshot.hard_hold,snapshot.available_float].map(v=>BigInt(v.replace('.','')));
  if (components.some(v=>v>book) || (components.includes(book) && components.filter(v=>v>0n).length>1)
    || (components.filter(v=>v>0n).length<2 && !components.includes(book))) return null;
  const display=(field:keyof FloatAccountAmounts)=>formatMoney(snapshot[field].replace(/^0+(?=\d)/,''),scope.currency);
  return {ledger_balance:display('ledger_balance'),routing_exposure:display('routing_exposure'),
    hard_hold:display('hard_hold'),available_float:display('available_float')};
}
export {displayPostedLedgerRow, ledgerTypeLabels, postedLedgerExamples, sameLedgerAccount, validLedgerAccount,
  type LedgerEntryType, type PostedLedgerRow} from './posted-ledger';
export {displayFundingRequest, fundingRequestExamples, fundingStatuses, sameFundingScope, validFundingScope,
  type FundingEvent, type FundingRequestRow, type FundingScope, type FundingStatus} from './funding-requests';
