import type {CompanyAccess, CompanyRegister} from './company-directory';
import type {StatementFilter, WithdrawalStatementReport} from './withdrawal-statements';
import type {ActivityReport, ActivityTenant, CircuitReport} from './attention';
import {compareUtcTimestamps, formatMoney, tryFormatTimestamp} from '@lalapay/shared-utils';

export type Family = 'operational' | 'commercial';
type Unit = 'count' | 'money';
type Basis = 'window' | 'instant';
const metric = (family: Family, unit: Unit, basis: Basis, title: string, definition: string, source: string) =>
  ({family, unit, basis, title, definition, source});
export const catalog = {
  onboarded_tenant_count: metric('operational','count','instant','Onboarded tenants','Qualifying production tenants with a recorded first ACTIVE transition by the cutoff, including subsequently inactive tenants.','Lifecycle and certification history'),
  active_tenant_count: metric('operational','count','window','Active tenants','Qualifying tenants with at least one production player deposit or withdrawal request created in the interval.','Player request creation records'),
  transaction_count: metric('operational','count','window','Created requests','Player requests created in the interval, including failed or cancelled requests. Manual deposits are separate.','Player request creation records'),
  requested_amount: metric('operational','money','window','Requested amount','Requested principal (R) on player requests created in the interval. Manual deposits are separate.','Player request creation records'),
  finalized_count: metric('operational','count','window','Provider-finalized withdrawals','Withdrawals finalized by the provider in the interval. Unfinalized exceptions are excluded.','Latest verified statement revisions'),
  confirmed_amount: metric('operational','money','window','Provider-finalized withdrawal amount','Withdrawal principal finalized by the provider in the interval. Unfinalized exceptions are excluded.','Latest verified statement revisions'),
  billed_fees: metric('commercial','money','window','Billed fees','Issued fees less issued credit notes by invoice issue date. Tax, draft and void invoices are excluded.','Issued invoices and credit notes'),
  collected_payments: metric('commercial','money','window','Collected payments','Posted receipts less posted refunds in the interval.','Receipts and refunds'),
  outstanding_invoices: metric('commercial','money','instant','Outstanding invoices','Issued obligations remaining after allocated receipts and credits at the cutoff.','Invoice and receipt allocations'),
  overdue_invoices: metric('commercial','money','instant','Overdue invoices','Outstanding obligations with a due instant before the cutoff.','Invoice allocations and approved due dates'),
  mrr: metric('commercial','money','instant','Monthly recurring revenue','Contracted recurring net fees normalized to a month. Usage, one-time fees and tax are excluded.','Approved recurring prices and active service contracts'),
};
export type MetricId = keyof typeof catalog;
type Direction = 'deposit' | 'withdrawal' | null;
type Availability = 'AVAILABLE' | 'STALE' | 'UNAVAILABLE' | 'NOT_CONFIGURED';
export interface PortfolioScope {
  realm: 'saas' | 'tenant'; operator: string; revision: string; observedAt: string; fresh: boolean;
  grants: readonly string[]; population: 'production-portfolio'; mapping: string;
  scales: readonly {currency:string; minorUnits:number}[];
  from: string; to: string; granularity: 'day' | 'month';
}
export interface PortfolioRow {
  id: MetricId; audit: string; currency: string | null; direction: Direction; availability: Availability;
  coverage: 'complete' | 'incomplete' | 'unconfigured'; value: string | null; dataAsOf: string | null;
  source: {name:string; revision:string} | null;
  reason?: 'classification' | 'billing'; diagnostic?: string;
}
export type ReportScope = Pick<PortfolioScope,'operator'|'revision'|'observedAt'|'population'|'mapping'|'from'|'to'|'granularity'>;
export function sameReportScope(view: PortfolioScope, report: ReportScope) {
  return (['operator','revision','observedAt','from','to','granularity','population','mapping'] as const).every(key => report[key] === view[key]);
}
export interface PortfolioObservation extends ReportScope {
  family: Family; audit: string; sources: readonly {name:string; revision:string; dataAsOf:string}[]; rows: readonly PortfolioRow[];
}
export interface PortfolioView extends PortfolioScope {
  companyAccess?: CompanyAccess;
  companyRegister?: CompanyRegister;
  operational?: PortfolioObservation;
  commercial?: PortfolioObservation;
  activityTenants?: readonly ActivityTenant[];
  activity?: ActivityReport;
  circuits?: CircuitReport;
  statementFilter?: StatementFilter;
  statementReceipt?: Pick<WithdrawalStatementReport,'audit'|'latest'|'availability'|'dataAsOf'|'correctionPending'|'state'>;
  withdrawalStatements?: WithdrawalStatementReport | null;
}
const grants = {
  operational: ['saas.business_metrics.view','cross_tenant.health'],
  commercial: ['saas.commercial_metrics.view','cross_tenant.business_metrics'],
} as const;
const stamp = (value: string | null): value is string => Boolean(value && tryFormatTimestamp(value, 'UTC'));
const safeId = (value: unknown, pattern: RegExp) => typeof value === 'string' && pattern.test(value);
const text = (value: unknown): value is string => typeof value === 'string' && !!value.trim();
// Both instants must be validated UTC strings. Preserve fractions beyond Date's millisecond resolution.
export function withinDuration(from:string, to:string, maxMilliseconds:number) {
  const whole = (s:string) => Date.parse(s.replace(/\.\d+/, ''));
  const fraction = (s:string) => (s.match(/\.(\d+)/)?.[1] ?? '').replace(/0+$/, '');
  const span = whole(to)-whole(from);
  return span < maxMilliseconds || (span === maxMilliseconds && fraction(to) <= fraction(from));
}
function validWindow(view: PortfolioView) {
  return stamp(view.from) && stamp(view.to) && stamp(view.observedAt) && compareUtcTimestamps(view.from, view.to)<0
    && compareUtcTimestamps(view.to, view.observedAt)<=0 && withinDuration(view.from,view.to,366*86400000);
}
export function hasPortfolioAccess(view: PortfolioView | null, family: Family): view is PortfolioView {
  return !!view && view.realm === 'saas' && view.fresh === true && text(view.operator) && text(view.revision)
    && view.population === 'production-portfolio' && safeId(view.mapping,/^EXCLUSIONS-[1-9][0-9]{0,8}$/)
    && ['day','month'].includes(view.granularity) && validWindow(view)
    && Array.isArray(view.grants) && view.grants.every(text) && grants[family].every(grant => view.grants.includes(grant));
}
export function amountMatchesScale(value: string | null, scale: number) {
  if (typeof value !== 'string' || !/^[0-9]{1,16}(?:\.[0-9]{1,4})?$/.test(value)) return false;
  return (value.split('.')[1]?.length ?? 0) === scale;
}
function validRow(row: PortfolioRow, family: Family, report: PortfolioObservation, scales: PortfolioScope['scales']) {
  if (!row || typeof row.id !== 'string' || !Object.hasOwn(catalog, row.id) || catalog[row.id].family !== family || row.audit !== report.audit) return false;
  const {unit} = catalog[row.id];
  const scale = scales.find(item => item.currency === row.currency)?.minorUnits;
  if (unit === 'money' ? scale === undefined : row.currency !== null) return false;
  if (row.id === 'finalized_count' || row.id === 'confirmed_amount') {
    if (row.direction !== 'withdrawal') return false;
  } else if (row.id === 'transaction_count' || row.id === 'requested_amount') {
    if (row.direction !== 'deposit' && row.direction !== 'withdrawal') return false;
  } else if (row.direction !== null) return false;
  if (family === 'commercial') return row.availability === 'NOT_CONFIGURED' && row.value === null
    && row.coverage === 'unconfigured' && row.reason === 'billing' && row.dataAsOf === null && row.diagnostic === undefined && row.source === null;
  if (row.availability === 'UNAVAILABLE') return row.value === null && row.dataAsOf === null && row.coverage === 'incomplete'
    && row.reason === 'classification' && row.source === null && safeId(row.diagnostic,/^DEMO-DIAG-[0-9]{3}$/);
  if (row.availability !== 'AVAILABLE' && row.availability !== 'STALE') return false;
  return row.source?.name === catalog[row.id].source && safeId(row.source.revision, /^DEMO-SOURCE-[0-9]{3}$/)
    && report.sources.filter(source => source?.name === row.source?.name && source.revision === row.source.revision
      && source.dataAsOf === row.dataAsOf).length === 1
    && row.coverage === 'complete' && row.reason === undefined && row.diagnostic === undefined
    && stamp(row.dataAsOf) && (row.availability === 'STALE' || compareUtcTimestamps(report.to, row.dataAsOf) <= 0)
    && compareUtcTimestamps(row.dataAsOf, report.observedAt) <= 0
    && (row.availability !== 'STALE' || compareUtcTimestamps(row.dataAsOf, report.observedAt) < 0)
    && (unit === 'count' ? safeId(row.value, /^(?:0|[1-9][0-9]*)$/) : amountMatchesScale(row.value, scale!));
}
export function validScales(scales: PortfolioScope['scales']) {
  return Array.isArray(scales) && [...scales].every(item => item && safeId(item.currency,/^[A-Z]{3}$/)
    && Number.isInteger(item.minorUnits) && item.minorUnits >= 0 && item.minorUnits <= 4)
    && new Set(scales.map(item => item.currency)).size === scales.length;
}
export function displayPortfolioAmount(amount:string, currency:string) {
  return formatMoney(amount.replace(/^0+(?=\d)/, ''),currency);
}
const group = (row: PortfolioRow) => JSON.stringify([row.id, row.direction, row.currency]);
export function portfolioReport(view: PortfolioView | null, family: Family) {
  if (!hasPortfolioAccess(view, family)) return null;
  const report = view[family];
  if (!report || report.family !== family || !safeId(report.audit, family === 'operational' ? /^DEMO-AUD-O-[0-9]{3}$/ : /^DEMO-AUD-C-[0-9]{3}$/)
    || !Array.isArray(report.sources) || !Array.isArray(report.rows) || !report.rows.length
    || !sameReportScope(view, report)) return null;
  if (!validScales(view.scales)) return null;
  const groups = new Set<string>();
  for (const row of report.rows) {
    if (!validRow(row, family, report, view.scales) || groups.has(group(row))) return null;
    groups.add(group(row));
  }
  return report;
}
export function displayValue(row: PortfolioRow) {
  if (row.value === null) return null;
  // The wire permits a padded integer part. Preserve the supplied fractional digits.
  return row.currency ? displayPortfolioAmount(row.value,row.currency) : new Intl.NumberFormat('en-ET').format(BigInt(row.value));
}
