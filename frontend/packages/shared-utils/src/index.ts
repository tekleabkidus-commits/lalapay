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
export function formatTimestamp(utc: string, timeZone: string, locale = 'en-ET'): string {
  if (!/Z$/.test(utc) || Number.isNaN(Date.parse(utc))) throw new Error('UTC timestamp required');
  return new Intl.DateTimeFormat(locale, {timeZone, dateStyle:'medium',timeStyle:'short'}).format(new Date(utc));
}
export function safeExternalUrl(value: string): string | null {
  try { const url = new URL(value); return ['https:', 'tel:', 'mailto:'].includes(url.protocol) ? url.href : null; } catch { return null; }
}
export function createTranslator<T extends Record<string, string>>(base: T, pack: Partial<Record<keyof T, string>> = {}) {
  return (key: keyof T, values: Record<string,string> = {}): string =>
    (pack[key] ?? base[key]).replace(/\{(\w+)\}/g, (token, name: string) => values[name] ?? token);
}
