import {describe, expect, it} from 'vitest';
import {portfolioExamples} from '../apps/saas-admin/src/portfolio-fixtures';
import {displayValue, hasPortfolioAccess, portfolioReport, type PortfolioRow, type PortfolioView} from '../apps/saas-admin/src/portfolio';

const view = portfolioExamples.current;
const old = view.operational!, commercial = view.commercial!;
const cash = old.rows.find(row => row.id === 'requested_amount' && row.currency === 'USD')!;
const count = old.rows[0];
const read = (rows: readonly PortfolioRow[]) => portfolioReport({...view, operational:{...old,rows}}, 'operational');
describe('source-bound SaaS portfolio', () => {
  it('checks each grant pair and tenant realm before reading the report', () => {
    for (const family of ['operational','commercial'] as const) {
      expect(portfolioReport(view, family)).toBe(view[family]);
      for (const context of [null,{...view, realm:'tenant' as const},{...view, fresh:false},{...view, operator:''},
        {...view, grants:['saas.business_metrics.view','saas.commercial_metrics.view']},
        {...view, grants:['cross_tenant.health','cross_tenant.business_metrics']},
        {...view, grants:['saas.business_metrics.view','cross_tenant.business_metrics']},
        {...view, grants:'cross_tenant.health'} as unknown as PortfolioView]) {
        expect(portfolioReport(context,family)).toBeNull();
      }
    }
    expect(portfolioReport(portfolioExamples.operationalOnly,'commercial')).toBeNull();
    expect(portfolioReport(portfolioExamples.commercialOnly,'operational')).toBeNull();
  });
  it('requires the bound operator, UTC window, mapping, snapshot, granularity and family audit receipt', () => {
    for (const extra of [{operator:'foreign'},{revision:'next'},{from:'2026-09-07T00:00:00Z'},
      {to:'2026-09-08T23:00:00Z'},{population:'sandbox'},{mapping:'EXCLUSIONS-2'},{observedAt:view.to},
      {granularity:'month'},{audit:commercial.audit},{family:'commercial'},{audit:'raw details'}]) {
      expect(portfolioReport({...view, operational:{...old,...extra}} as PortfolioView,'operational')).toBeNull();
    }
    expect(read([{...cash, audit:commercial.audit}])).toBeNull();
    expect(read([cash,cash])).toBeNull();
    expect(read([{...cash,source:null}])).toBeNull();
    expect(read([{...cash,source:{name:count.source!.name, revision:'DEMO-SOURCE-002'}}])).toBeNull();
    expect(read([{...cash,source:{name:cash.source!.name, revision:'secret'}}])).toBeNull();
  });
  it('preserves the inclusive 366-day cap without rounding fractional UTC seconds', () => {
    const bounded = {...view,from:'2024-01-01T00:00:00.000000123Z',to:'2025-01-01T00:00:00.000000123Z'};
    expect(hasPortfolioAccess(bounded,'operational')).toBe(true);
    expect(hasPortfolioAccess({...view, from:'9999-12-29T00:00:00Z', to:'9999-12-30T00:00:00Z', observedAt:'9999-12-31T00:00:00Z'},'operational')).toBe(true);
    for (const extra of [{to:'2025-01-01T00:00:00.000000124Z'},{from:bounded.to},{from:'2024-02-31T00:00:00Z'},
      {from:'2024-01-01T00:00:00+03:00'},{from:'2027-01-01T00:00:00Z'},{observedAt:bounded.from}]) {
      expect(hasPortfolioAccess({...bounded,...extra},'operational')).toBe(false);
    }
  });
  it('formats the supplied count and distinct currency values with exact precision', () => {
    const amount = {...cash,value:'9007199254740993.01'}, hugeCount = {...count,value:'9007199254740993'};
    expect(read([amount,hugeCount])).toBeTruthy();
    expect(displayValue(amount)).toBe('9,007,199,254,740,993.01 USD');
    expect(displayValue(hugeCount)).toBe('9,007,199,254,740,993');
    expect(read([{...count,id:['onboarded_tenant_count']} as unknown as PortfolioRow])).toBeNull();
    expect(portfolioReport({...view,scales:Array(1)},'operational')).toBeNull();
    const kwd = {...amount,currency:'KWD',value:'100.004'};
    expect(portfolioReport({...view,scales:[{currency:'KWD',minorUnits:3}],operational:{...old,rows:[kwd]}},'operational')).toBeTruthy();
    expect(read([kwd])).toBeNull();
    expect(read([{...amount,value:'12345678901234567.01'}])).toBeNull();
    for (const [wire, expected] of [['01.00','1.00 USD'],['0000000000000000.01','0.01 USD'],['0000.00','0.00 USD'],
      ['0900719925474099.01','900,719,925,474,099.01 USD'],['9007199254740993.01','9,007,199,254,740,993.01 USD']]) {
      const padded = {...cash,value:wire};
      expect(read([padded])).toBeTruthy();
      expect(displayValue(padded)).toBe(expected);
    }
    expect(read([{...cash,value:'00000000000000000.01'}])).toBeNull();
    const zero = old.rows.find(row => row.value === '0.00')!;
    expect(displayValue(zero)).toBe('0.00 ETB');
    expect(read([cash,{...cash,currency:'ETB'}])).toBeTruthy();
    for (const extra of [{value:null},{value:2},{value:'1e3'},{value:'1.000'},{currency:null},{currency:'usd'},
      {direction:'other'},{dataAsOf:'2026-09-09T09:00:00.000000001Z'}, {coverage:'incomplete'},
      {availability:'SETTLED'}, {id:'billed_fees'}, {id:'__proto__'}]) {
      expect(read([{...cash,...extra} as PortfolioRow])).toBeNull();
    }
  });
  it('keeps the previous verified timestamp for a stale source and rejects missing evidence', () => {
    const older='2026-09-08T12:00:00Z';
    const stale={...cash,dataAsOf:older};
    expect(read([stale])).toBeNull();
    expect(portfolioReport({...view,operational:{...old,rows:[stale],sources:[{...cash.source!,dataAsOf:older}]}},'operational')).toBeTruthy();
    for (const row of [{...cash,dataAsOf:view.observedAt},{...cash,dataAsOf:null},
      {...cash,availability:'AVAILABLE' as const,dataAsOf:'2026-09-08T12:00:00Z'}]) expect(read([row])).toBeNull();
    const gap = portfolioExamples.coverageGap.operational.rows[0];
    expect(read([gap])).toBeTruthy();
    for (const extra of [{diagnostic:undefined},{diagnostic:'private diagnostic'}, {value:'0'}, {dataAsOf:old.to}, {reason:'private note'}]) {
      expect(read([{...gap,...extra} as PortfolioRow])).toBeNull();
    }
  });
  it('preserves all five blocked commercial dependencies and rejects numeric activation', () => {
    expect(commercial.rows.map(row=>row.id)).toEqual(['billed_fees','collected_payments','outstanding_invoices','overdue_invoices','mrr']);
    expect(commercial.rows.every(row=>row.value===null && row.dataAsOf===null && row.reason==='billing')).toBe(true);
    for (const row of [{...commercial.rows[0],value:'0.00'}, {...commercial.rows[0],availability:'AVAILABLE' as const}]) {
      expect(portfolioReport({...view, commercial:{...commercial,rows:[row]}},'commercial')).toBeNull();
    }
  });
});
