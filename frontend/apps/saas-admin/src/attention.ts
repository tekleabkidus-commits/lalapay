import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import {hasPortfolioAccess, sameReportScope, withinDuration, type PortfolioView, type ReportScope} from './portfolio';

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
  evidence:{revision:string; dataAsOf:string; source:'provider-circuit-state'; audit:string} | null;
  capture:{audit:string; revision:string|null; dataAsOf:string|null; coverage:'complete'|'incomplete';
    availability:'AVAILABLE'|'STALE'|'UNAVAILABLE'; dimension:'open-provider-circuits'; count:string|null; grade:'P2'|null; diagnostic?:string};
}
const stamp = (value: unknown): value is string => typeof value==='string' && !!tryFormatTimestamp(value,'UTC');
const matches = (value: unknown, pattern: RegExp) => typeof value==='string' && pattern.test(value);
function verifiedRow(report: ActivityReport, row: ActivityRow) {
  if (row.audit !== report.audit) return false;
  if (row.availability === 'UNAVAILABLE') {
    return row.value === null && row.dataAsOf === null && row.revision === null
      && (row.reason === 'MISSING_CLASSIFICATION' || row.reason === 'MISSING_FEED') && matches(row.diagnostic,/^DEMO-DIAG-[0-9]{3}$/);
  }
  if ((row.availability !== 'AVAILABLE' && row.availability !== 'STALE') || row.diagnostic !== undefined
    || !stamp(row.dataAsOf) || compareUtcTimestamps(row.dataAsOf,report.observedAt)>0
    || !matches(row.revision,/^DEMO-SOURCE-[0-9]{3}$/)) return false;
  if (row.availability === 'AVAILABLE' && (!withinDuration(row.dataAsOf,report.observedAt,15*60000)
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
    const row: ActivityRow | undefined = hits.length === 1 ? hits[0] : undefined;
    if (!row || !verifiedRow(report,row)) return {alias:tenant.alias, row:null};
    const {availability,value,dataAsOf,revision,reason,diagnostic} = row;
    return {alias:tenant.alias, row:{availability,value,dataAsOf,revision,reason,diagnostic}};
  });
  const {mapping,granularity,from,to,observedAt,audit} = report;
  return {report:{mapping,granularity,from,to,observedAt,audit}, results};
}
export function circuitObservation(view: PortfolioView | null) {
  if (!hasPortfolioAccess(view,'operational') || !view.grants.includes('saas.health.view')) return null;
  const report = view.circuits;
  if (!report || !sameReportScope(view,report) || report.metric !== 'tenant_health' || !matches(report.audit,/^DEMO-AUD-H-[0-9]{3}$/)) return null;
  const capture = report.capture;
  if (!capture || capture.audit !== report.audit || capture.dimension !== 'open-provider-circuits') return null;
  const {availability,coverage,count,grade,revision,dataAsOf,audit,diagnostic} = capture;
  const observation = {availability,count,grade,revision,dataAsOf,audit,diagnostic};
  if (availability === 'UNAVAILABLE') return coverage === 'incomplete' && count === null && grade === null
    && revision === null && dataAsOf === null && report.evidence === null
    && matches(diagnostic,/^DEMO-DIAG-[0-9]{3}$/) ? observation : null;
  const source = report.evidence;
  if (!source || source.audit !== report.audit || source.source !== 'provider-circuit-state' || source.revision !== capture.revision
    || source.dataAsOf !== capture.dataAsOf || !matches(capture.revision,/^DEMO-SOURCE-[0-9]{3}$/)
    || !stamp(capture.dataAsOf) || compareUtcTimestamps(capture.dataAsOf,report.observedAt)>0 || capture.coverage !== 'complete'
    || capture.diagnostic !== undefined || !matches(capture.count,/^(?:0|[1-9][0-9]*)$/)) return null;
  if (capture.availability !== 'AVAILABLE' && !(capture.availability === 'STALE' && compareUtcTimestamps(capture.dataAsOf,report.observedAt)<0)) return null;
  return (capture.count === '0' ? capture.grade === null : capture.grade === 'P2') ? observation : null;
}
