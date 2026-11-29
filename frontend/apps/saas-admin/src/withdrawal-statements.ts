import {compareUtcTimestamps, isCalendarDate, tryFormatTimestamp} from '@lalapay/shared-utils';
import {amountMatchesScale, hasPortfolioAccess, sameReportScope, validScales, type PortfolioView, type ReportScope} from './portfolio';

export interface StatementFilter {series:string; day:string; timezone:string; calendarVersion:number; currency:string}
type Group = {count:number; amount:string};
export interface WithdrawalTotals {confirmed:Group; finalized:Group; exceptions:Group}
export interface AggregateCapture extends StatementFilter {
  id:string; revision:number; from:string; to:string; mapping:string; population:'production-portfolio';
  basis:'finalized_at'; verifiedAt:string; status:'VERIFIED_COMPLETE'; totals:WithdrawalTotals;
}
export interface Publication {
  revision:number; supersedes:number|null; capture:string; series:string; state:'FINAL'; publishedAt:string;
  control:{series:string; revision:number; capture:string; currency:string; verifiedAt:string; totals:WithdrawalTotals};
  notice:{series:string; revision:number; supersedes:number; capture:string; publishedAt:string; reason:'PROVIDER_FINALITY_RECONFIRMED'}|null;
}
export interface WithdrawalStatementReport extends ReportScope, StatementFilter {
  audit:string; latest:number|null; correctionPending:boolean; state:'FINAL'|'CLOSING';
  availability:'AVAILABLE'|'STALE'|'UNAVAILABLE'; dataAsOf:string|null; diagnostic?:string;
  captures:readonly AggregateCapture[]; publications:readonly Publication[];
}
const matches = (value:unknown, pattern:RegExp) => typeof value==='string' && pattern.test(value);
const stamp = (value:unknown):value is string => typeof value==='string' && !!tryFormatTimestamp(value,'UTC');
const sameFilter = (a:StatementFilter,b:StatementFilter) =>
  a.series===b.series && a.day===b.day && a.timezone===b.timezone && a.calendarVersion===b.calendarVersion && a.currency===b.currency;
// Exact comparison only. Every string passed here already has the permitted currency scale.
const exact = (amount:string) => BigInt(amount.replace('.',''));
function normalizedGroup(group:Group, control:Group, scale:number) {
  if (!group || !control || !Number.isSafeInteger(group.count) || group.count<0 || group.count!==control.count
    || !amountMatchesScale(group.amount,scale) || !amountMatchesScale(control.amount,scale)) return null;
  const principal = exact(group.amount);
  if (principal!==exact(control.amount) || (group.count===0)!==(principal===0n)) return null;
  return {count:group.count, amount:group.amount};
}
function admittedSubset(subset:Group, other:Group, total:Group) {
  return other.count===0 ? exact(subset.amount)===exact(total.amount) : exact(subset.amount)<exact(total.amount);
}
function publicationData(pub:Publication, report:WithdrawalStatementReport, scale:number) {
  if (!pub || pub.series!==report.series || pub.state!=='FINAL' || !Number.isSafeInteger(pub.revision) || pub.revision<1
    || !matches(pub.capture,/^DEMO-CAPTURE-[0-9]{3}$/) || !stamp(pub.publishedAt) || (!stamp(report.dataAsOf) || compareUtcTimestamps(pub.publishedAt,report.dataAsOf)>0)) return null;
  const notice = pub.notice;
  if (pub.revision===1 ? pub.supersedes!==null || notice!==null : pub.supersedes!==pub.revision-1 || !notice
    || notice.series!==report.series || notice.revision!==pub.revision || notice.supersedes!==pub.supersedes || notice.capture!==pub.capture
    || notice.publishedAt!==pub.publishedAt || notice.reason!=='PROVIDER_FINALITY_RECONFIRMED') return null;
  const captures = report.captures.filter(item=>item?.id===pub.capture);
  if (captures.length!==1) return null;
  const capture = captures[0];
  if (capture.revision!==pub.revision || !sameFilter(capture,report) || capture.from!==report.from || capture.to!==report.to
    || capture.mapping!==report.mapping || capture.population!==report.population || capture.basis!=='finalized_at' || capture.status!=='VERIFIED_COMPLETE'
    || !stamp(capture.verifiedAt) || compareUtcTimestamps(capture.verifiedAt,report.to)<0
    || compareUtcTimestamps(capture.verifiedAt,pub.publishedAt)>0 || !capture.totals) return null;
  const control = pub.control;
  if (!control?.totals || control.capture!==capture.id || control.revision!==capture.revision || control.series!==report.series
    || control.currency!==report.currency || control.verifiedAt!==capture.verifiedAt) return null;
  const confirmed = normalizedGroup(capture.totals.confirmed,control.totals.confirmed,scale);
  const finalized = normalizedGroup(capture.totals.finalized,control.totals.finalized,scale);
  const exceptions = normalizedGroup(capture.totals.exceptions,control.totals.exceptions,scale);
  if (!confirmed || !finalized || !exceptions || confirmed.count-finalized.count!==exceptions.count
    || !admittedSubset(finalized,exceptions,confirmed) || !admittedSubset(exceptions,finalized,confirmed)) return null;
  // The upstream complete aggregate supplies all three monetary amounts. No client totals or deltas.
  return {revision:pub.revision, supersedes:pub.supersedes, publishedAt:pub.publishedAt, verifiedAt:capture.verifiedAt,
    corrected:notice!==null, confirmed, finalized, exceptions};
}
export function withdrawalStatements(view:PortfolioView|null) {
  if (!hasPortfolioAccess(view,'operational')) return null;
  const report = view.withdrawalStatements, filter = view.statementFilter;
  const receipt = view.statementReceipt;
  if (!report || !filter || !receipt || (['audit','latest','availability','dataAsOf','correctionPending','state'] as const)
    .some(key=>receipt[key]!==report[key]) || !sameReportScope(view,report) || !sameFilter(filter,report) || !matches(report.series,/^DEMO-SERIES-[0-9]{3}$/)
    || report.granularity!=='day' || !Number.isSafeInteger(report.calendarVersion) || report.calendarVersion<1 || !isCalendarDate(report.day) || !tryFormatTimestamp(report.from,report.timezone) || !matches(report.audit,/^DEMO-AUD-W-[0-9]{3}$/)
    || typeof report.correctionPending!=='boolean' || !Array.isArray(report.captures) || !Array.isArray(report.publications) || !validScales(view.scales)) return null;
  const scale = view.scales.find(item=>item.currency===report.currency)?.minorUnits;
  if (scale===undefined) return null;
  const {day,timezone,calendarVersion,from,to,currency,mapping,observedAt,audit,correctionPending,latest,availability,dataAsOf,diagnostic} = report;
  const metadata = {day,timezone,calendarVersion,from,to,currency,mapping,observedAt,audit,correctionPending,latest,availability,dataAsOf,diagnostic};
  if (report.state==='CLOSING') return latest===null && !report.publications.length && !report.captures.length && !correctionPending
    && availability==='UNAVAILABLE' && dataAsOf===null && matches(diagnostic,/^DEMO-DIAG-[0-9]{3}$/)
    ? {...metadata,revisions:[]} : null;
  if ((availability!=='AVAILABLE' && availability!=='STALE') || !stamp(dataAsOf) || compareUtcTimestamps(dataAsOf,observedAt)>0
    || (availability==='STALE' && compareUtcTimestamps(dataAsOf,observedAt)>=0) || diagnostic!==undefined) return null;
  if (report.state!=='FINAL' || latest===null || !Number.isSafeInteger(latest) || latest<1 || report.publications.length!==latest) return null;
  const revisions: NonNullable<ReturnType<typeof publicationData>>[] = [];
  for (const pub of report.publications) {
    const current = publicationData(pub,report,scale), previous = revisions.at(-1);
    if (!current || current.revision!==revisions.length+1 || (previous &&
      (compareUtcTimestamps(previous.publishedAt,current.publishedAt)>0 || previous.confirmed.count!==current.confirmed.count
        || exact(previous.confirmed.amount)!==exact(current.confirmed.amount) || current.finalized.count<=previous.finalized.count
        || current.exceptions.count>=previous.exceptions.count || exact(current.finalized.amount)<=exact(previous.finalized.amount)
        || exact(current.exceptions.amount)>=exact(previous.exceptions.amount)))) return null;
    revisions.push(current);
  }
  return {...metadata,revisions};
}
