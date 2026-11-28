export const displayCopy=Object.freeze({unavailable:'Unavailable'});
export type DisplayCopyPack=Partial<Record<keyof typeof displayCopy,string>>;
/** Monetary display inputs must retain their supplied string representation. */
export function isDisplayMoney(amount: unknown, currency: unknown): amount is string {
  return typeof amount === 'string' && /^-?(?:0|[1-9]\d*)(?:\.\d+)?$/.test(amount)
    && typeof currency === 'string' && /^[A-Z]{3}$/.test(currency);
}
/** Display-only decimal formatting. No money arithmetic or scale inference. */
export function formatMoney(amount: string | null, currency: string, locale = 'en-ET', copy:DisplayCopyPack = {}): string {
  if (amount === null) return typeof copy.unavailable==='string'?copy.unavailable:displayCopy.unavailable;
  if (!isDisplayMoney(amount, currency)) {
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
