import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import {hasPortfolioAccess, sameReportScope, type PortfolioView, type ReportScope} from './portfolio';

export interface ActivityTenant {ref:string; alias:string}
export interface ActivityEvidence {
  tenant:string; audit:string; revision:string; dataAsOf:string; cutoff:string; mapping:string;
  source:'production-player-request-history'; complete:boolean; certification:{tenant:string; environment:'PRODUCTION'; at:string; disabledAt?:string};
  latest: {tenant:string; environment:'PRODUCTION'; kind:'PLAYER_DEPOSIT'|'PLAYER_WITHDRAWAL'; createdAt:string} | null;
}
export interface ActivityRow {
  tenant:string; audit:string; availability:'AVAILABLE'|'STALE'|'UNAVAILABLE'; value:string|null;
  reason:'NO_ACTIVITY'|'MISSING_CLASSIFICATION'|'MISSING_FEED'|null; revision:string|null; dataAsOf:string|null;
  diagnostic?:string;
}
export interface ActivityReport extends ReportScope {
  metric:'last_activity_at'; audit:string; rows:readonly ActivityRow[]; sources:readonly ActivityEvidence[];
}
export interface CircuitReport extends ReportScope {
  metric:'tenant_health'; audit:string;
  capture:{audit:string; source:'provider-circuit-state'; revision:string; dataAsOf:string; coverage:'complete';
    dimension:'open-provider-circuits'; count:string; grade:'P2'};
}
const stamp = (value: unknown): value is string => typeof value==='string' && !!tryFormatTimestamp(value,'UTC');
const matches = (value: unknown, pattern: RegExp) => typeof value==='string' && pattern.test(value);
function withinActivityRefresh(dataAsOf: string, observedAt: string) {
  const whole = (s:string) => Date.parse(s.replace(/\.\d+/, ''));
  const fraction = (s:string) => (s.match(/\.(\d+)/)?.[1] ?? '').replace(/0+$/, '');
  const elapsed = whole(observedAt)-whole(dataAsOf);
  return elapsed < 15*60*1000 || (elapsed === 15*60*1000 && fraction(observedAt) <= fraction(dataAsOf));
}
function verifiedRow(report: ActivityReport, row: ActivityRow) {
  if (row.audit !== report.audit) return false;
  if (row.availability === 'UNAVAILABLE') {
    return row.value === null && row.dataAsOf === null && row.revision === null
      && (row.reason === 'MISSING_CLASSIFICATION' || row.reason === 'MISSING_FEED') && matches(row.diagnostic,/^DEMO-DIAG-[0-9]{3}$/);
  }
  if ((row.availability !== 'AVAILABLE' && row.availability !== 'STALE') || row.diagnostic !== undefined
    || !stamp(row.dataAsOf) || compareUtcTimestamps(row.dataAsOf,report.observedAt)>0
    || !matches(row.revision,/^DEMO-SOURCE-[0-9]{3}$/)) return false;
  if (row.availability === 'AVAILABLE' && (!withinActivityRefresh(row.dataAsOf,report.observedAt)
    || compareUtcTimestamps(row.dataAsOf,report.to)<0)) return false;
  if (row.availability === 'STALE' && compareUtcTimestamps(row.dataAsOf,report.observedAt)>=0) return false;
  const sources = report.sources.filter(source => source?.tenant === row.tenant && source.revision === row.revision);
  if (sources.length !== 1) return false;
  const source = sources[0];
  if (source.audit !== report.audit || source.cutoff !== report.to || source.mapping !== report.mapping || source.dataAsOf !== row.dataAsOf
    || source.source !== 'production-player-request-history' || source.complete !== true) return false;
  const cert = source.certification;
  if (cert?.tenant !== row.tenant || cert.environment !== 'PRODUCTION' || !stamp(cert.at)
    || compareUtcTimestamps(cert.at,report.to)>0 || compareUtcTimestamps(cert.at,row.dataAsOf)>0) return false;
  if (cert.disabledAt !== undefined && (!stamp(cert.disabledAt) || compareUtcTimestamps(cert.at,cert.disabledAt)>0
    || compareUtcTimestamps(cert.disabledAt,row.dataAsOf)>0)) return false;
  if (source.latest === null) return row.value === null && row.reason === 'NO_ACTIVITY';
  const latest = source.latest;
  return row.reason === null && stamp(row.value) && latest?.tenant === row.tenant && latest.environment === 'PRODUCTION'
    && ['PLAYER_DEPOSIT','PLAYER_WITHDRAWAL'].includes(latest.kind) && latest.createdAt === row.value
    && compareUtcTimestamps(row.value,report.to)<=0
    && compareUtcTimestamps(row.value,row.dataAsOf)<=0;
}
export function activityHistory(view: PortfolioView | null) {
  if (!hasPortfolioAccess(view,'operational')) return null;
  const report = view.activity, tenants = view.activityTenants;
  if (!report || !sameReportScope(view,report) || report.metric !== 'last_activity_at' || !matches(report.audit,/^DEMO-AUD-A-[0-9]{3}$/)
    || !Array.isArray(report.rows) || !Array.isArray(report.sources) || !Array.isArray(tenants) || !tenants.length
    || ![...tenants].every(t => t && matches(t.ref,/^DEMO-TENANT-[0-9]{3}$/) && matches(t.alias,/^Example tenant [A-Z]$/))
    || new Set(tenants.map(t => t.ref)).size !== tenants.length || new Set(tenants.map(t => t.alias)).size !== tenants.length) return null;
  const results = tenants.map(tenant => {
    const hits = report.rows.filter(row => row?.tenant === tenant.ref);
    return {alias:tenant.alias, row:hits.length === 1 && verifiedRow(report,hits[0]) ? hits[0] as ActivityRow : null};
  });
  return {report, results};
}
export function circuitObservation(view: PortfolioView | null) {
  if (!hasPortfolioAccess(view,'operational') || !view.grants.includes('saas.health.view')) return null;
  const report = view.circuits;
  if (!report || !sameReportScope(view,report) || report.metric !== 'tenant_health' || !matches(report.audit,/^DEMO-AUD-H-[0-9]{3}$/)) return null;
  const capture = report.capture;
  return capture?.audit === report.audit && capture.source === 'provider-circuit-state' && matches(capture.revision,/^DEMO-SOURCE-[0-9]{3}$/)
    && stamp(capture.dataAsOf) && compareUtcTimestamps(capture.dataAsOf,report.observedAt)<=0
    && capture.coverage === 'complete' && capture.dimension === 'open-provider-circuits' && matches(capture.count,/^[1-9][0-9]*$/)
    && capture.grade === 'P2' ? capture : null;
}
