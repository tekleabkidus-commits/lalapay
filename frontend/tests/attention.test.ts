import {describe, expect, it} from 'vitest';
import {activityHistory, circuitObservation, type ActivityEvidence, type ActivityRow} from '../apps/saas-admin/src/attention';
import {portfolioExamples} from '../apps/saas-admin/src/portfolio-fixtures';
import type {PortfolioView} from '../apps/saas-admin/src/portfolio';

const view = portfolioExamples.current, activity = view.activity!, health = view.circuits!;
const [recorded, empty, stale] = activity.rows, [firstSource, emptySource] = activity.sources;
function projected(row: ActivityRow){
  const {availability,value,dataAsOf,revision,reason,diagnostic}=row;
  return {availability,value,dataAsOf,revision,reason,diagnostic};
}
function first(row:ActivityRow, source:ActivityEvidence) {
  return activityHistory({...view,activity:{...activity,rows:[row],sources:[source]}})?.results[0].row;
}
describe('SaaS Attention observations', () => {
  it('distinguishes available, explicitly empty, saved pre-window and missing histories', () => {
    expect(activityHistory(view)?.results.map(item=>item.row)).toEqual([recorded,empty,stale].map(projected));
    expect(stale.value! < view.from).toBe(true);
    expect(activityHistory(portfolioExamples.coverageGap)?.results.every(item=>item.row?.reason==='MISSING_CLASSIFICATION')).toBe(true);
    const result=activityHistory({...view,activity:{...activity,rows:[recorded,recorded,stale]}});
    expect(result?.results.map(item=>item.row)).toEqual([null,null,projected(stale)]);
    const lastKnownEmpty={...empty,availability:'STALE' as const,dataAsOf:stale.dataAsOf};
    const saved=activityHistory({...view,activity:{...activity,rows:[lastKnownEmpty],sources:[{...emptySource,dataAsOf:stale.dataAsOf!}]}});
    expect(saved?.results[1].row).toEqual(projected(lastKnownEmpty));
  });
  it('binds receipts and grants to each read and suppresses foreign tenant data', () => {
    for (const denied of [null,portfolioExamples.commercialOnly,portfolioExamples.denied,{...view,realm:'tenant' as const},{...view,fresh:false},
      {...view,operator:'different'},{...view,revision:'different'},{...view,mapping:'EXCLUSIONS-2'},{...view,from:'2026-09-07T00:00:00Z'},
      {...view,observedAt:'2026-09-09T09:01:00Z'}]) {
      expect(activityHistory(denied)).toBeNull(); expect(circuitObservation(denied)).toBeNull();
    }
    expect(activityHistory(portfolioExamples.operationalOnly)?.results).toHaveLength(3);
    expect(circuitObservation(portfolioExamples.operationalOnly)).toBeNull();
    expect(circuitObservation({...view,grants:['saas.health.view']})).toBeNull();
    expect(activityHistory({...view,activityTenants:[view.activityTenants![1]]})?.results.map(item=>item.row)).toEqual([projected(empty)]);
    expect(activityHistory({...view,activityTenants:[view.activityTenants![0],view.activityTenants![0]]})).toBeNull();
    expect(activityHistory({...view,activity:{...activity,audit:health.audit}})).toBeNull();
    expect(first({...recorded,audit:health.audit},firstSource)).toBeNull();
    const narrow = activityHistory({...view,activityTenants:[view.activityTenants![1]],activity:{...activity,
      rows:activity.rows.map(row=>({...row,privateNote:'private test field'}))}});
    expect(JSON.stringify(narrow)).not.toMatch(/DEMO-TENANT|DEMO-SOURCE-011|Example tenant A|private test field/);
  });
  it('validates production player creation, complete source, certification and original cutoff', () => {
    for (const extra of [{complete:false},{source:'callback'},{cutoff:view.from},{mapping:'EXCLUSIONS-2'},{tenant:empty.tenant},
      {dataAsOf:stale.dataAsOf},{audit:health.audit},{revision:'different'},{certification:{...firstSource.certification,at:'2026-09-09T00:00:00.000000001Z'}},
      {certification:{...firstSource.certification,environment:'SANDBOX'}},{certification:{...firstSource.certification,tenant:empty.tenant}},
      {latest:null},{latest:{...firstSource.latest,tenant:empty.tenant}},{latest:{...firstSource.latest,environment:'SANDBOX'}},
      {latest:{...firstSource.latest,kind:'MANUAL_DEPOSIT'}},{latest:{...firstSource.latest,createdAt:view.to}}]) {
      expect(first(recorded,{...firstSource,...extra} as ActivityEvidence)).toBeNull();
    }
    // The tenant can qualify later than an earlier, independently classified production request.
    expect(first(recorded,{...firstSource,certification:{...firstSource.certification,at:view.to}})).toEqual(projected(recorded));
    const afterCutoff='2026-09-09T00:00:00.000000001Z';
    expect(first({...recorded,value:afterCutoff},{...firstSource,latest:{...firstSource.latest!,createdAt:afterCutoff}})).toBeNull();
    expect(first({...recorded,value:null,reason:'NO_ACTIVITY'},firstSource)).toBeNull();
    expect(first({...recorded,reason:'MISSING_FEED'},firstSource)).toBeNull();
  });
  it('enforces the 15-minute feed boundary without rounding sub-millisecond instants', () => {
    const valid='2026-09-09T08:45:00Z', old='2026-09-09T08:44:59.999999999Z';
    const row={...recorded,dataAsOf:valid};
    expect(first(row,{...firstSource,dataAsOf:valid})).toEqual(projected(row));
    expect(first({...row,dataAsOf:old},{...firstSource,dataAsOf:old})).toBeNull();
    expect(first({...row,dataAsOf:old,availability:'STALE'},{...firstSource,dataAsOf:old})?.availability).toBe('STALE');
    const future='2026-09-09T09:00:00.000000001Z';
    expect(first({...row,dataAsOf:future},{...firstSource,dataAsOf:future})).toBeNull();
  });
  it('renders only source-reported aggregate circuit observations with their P2 grade', () => {
    expect(circuitObservation(view)).toMatchObject({count:'2',grade:'P2',audit:health.audit});
    expect(circuitObservation(portfolioExamples.quietCircuits)).toMatchObject({count:'0',grade:null,availability:'AVAILABLE'});
    expect(circuitObservation(portfolioExamples.savedCircuits)).toMatchObject({count:'2',grade:'P2',availability:'STALE',dataAsOf:'2026-09-09T05:15:00Z'});
    expect(circuitObservation(portfolioExamples.unavailableCircuits)).toMatchObject({count:null,grade:null,availability:'UNAVAILABLE'});
    expect(circuitObservation({...view,circuits:{...health,evidence:null}})).toBeNull();
    expect(circuitObservation({...view,circuits:{...health,evidence:{...health.evidence!,dataAsOf:view.observedAt}}})).toBeNull();
    for (const capture of [{...health.capture,count:'0'},{...health.capture,grade:'P1'},{...health.capture,dimension:'score'},
      {...health.capture,coverage:'incomplete'},{...health.capture,audit:activity.audit},{...health.capture,dataAsOf:'private'},
      {...health.capture,dataAsOf:'2026-09-09T09:00:00.000001Z'}]) {
      expect(circuitObservation({...view,circuits:{...health,capture}} as PortfolioView)).toBeNull();
    }
    expect(circuitObservation({...view,circuits:{...health,operator:'foreign'}})).toBeNull();
  });
});
