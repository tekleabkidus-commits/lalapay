import {describe, expect, it} from 'vitest';
import {statementExamples} from '../apps/saas-admin/src/withdrawal-statement-fixtures';
import {withdrawalStatements, type AggregateCapture, type Publication, type WithdrawalStatementReport} from '../apps/saas-admin/src/withdrawal-statements';
import type {PortfolioView} from '../apps/saas-admin/src/portfolio';
const current=statementExamples.statementCorrected, report=current.withdrawalStatements!;
const [a,b]=report.captures, [first,second]=report.publications;
const read=(changes:Partial<WithdrawalStatementReport>)=>withdrawalStatements({...current,withdrawalStatements:{...report,...changes}});
describe('SaaS operational statement revisions',()=>{
  it('keeps the immutable reporting period and independent totals across replacement, prior FINAL and missing source',()=>{
    const checked=withdrawalStatements(current)!;
    expect(checked.revisions.map(r=>[r.revision,r.supersedes,r.publishedAt,r.confirmed,r.finalized,r.exceptions])).toEqual([
      [1,null,'2026-09-15T21:10:00Z',{count:4,amount:'6300.00'},{count:2,amount:'3600.00'},{count:2,amount:'2700.00'}],
      [2,1,'2026-09-17T07:20:00Z',{count:4,amount:'6300.00'},{count:3,amount:'5600.00'},{count:1,amount:'700.00'}]]);
    expect(checked).toMatchObject({latest:2,calendarVersion:3,day:'2026-09-15',from:'2026-09-14T21:00:00Z',to:'2026-09-15T21:00:00Z'});
    expect(withdrawalStatements(statementExamples.statementPending)?.revisions).toEqual(checked.revisions.slice(0,1));
    expect(withdrawalStatements(statementExamples.statementClosing)).toMatchObject({revisions:[],latest:null,availability:'UNAVAILABLE'});
    expect(withdrawalStatements(statementExamples.statementSaved)).toMatchObject({availability:'STALE',dataAsOf:report.dataAsOf,revisions:checked.revisions});
    expect(JSON.stringify(checked)).not.toMatch(/DEMO-CAPTURE|DEMO-SERIES|operator|public_ref|notice_id|sourceRow/);
  });
  it('reconciles each shipped source fixture and independent publication control exactly offline',()=>{
    // The browser consumes verified aggregates. This test performs the full source partition check outside the app.
    const units=(s:string)=>BigInt(s.replace('.',''));
    for (const example of Object.values(statementExamples)) {
      const r=example.withdrawalStatements!;
      for (const group of [...r.captures.map(c=>c.totals),...r.publications.map(p=>p.control.totals)]) {
        expect(units(group.confirmed.amount)).toBe(units(group.finalized.amount)+units(group.exceptions.amount));
        expect(group.confirmed.count).toBe(group.finalized.count+group.exceptions.count);
      }
    }
  });
  it('rejects wrong realm, grant, stale session, receipt, query, fixed calendar or production scope',()=>{
    for (const v of [null,{...current,realm:'tenant'}, {...current,grants:['saas.business_metrics.view']},
      {...current,grants:['cross_tenant.health','saas.commercial_metrics.view']},{...current,fresh:false},
      {...current,revision:'other'}, {...current,operator:'other'}, {...current,mapping:'EXCLUSIONS-2'},
      {...current,statementReceipt:{...current.statementReceipt!,latest:1}}, {...current,statementFilter:{...current.statementFilter!,day:'2026-09-16'}}])
      expect(withdrawalStatements(v as PortfolioView|null)).toBeNull();
    for (const changed of [{population:'sandbox'},{from:'2026-09-15T00:00:00Z'},{timezone:'UTC'},{calendarVersion:4},
      {dataAsOf:'2026-09-17T08:59:00Z'},{audit:'DEMO-AUD-W-999'}]) expect(read(changed as Partial<WithdrawalStatementReport>)).toBeNull();
  });
  it('checks publication, notice, source verification and capture binding before reading either revision',()=>{
    for (const changed of [{series:'other'},{supersedes:0},{state:'CLOSING'},{notice:null},{notice:{...second.notice!,publishedAt:first.publishedAt}},
      {capture:a.id},{control:{...second.control,currency:'USD'}},{publishedAt:'2026-09-17T08:55:00.000001Z'}])
      expect(read({publications:[first,{...second,...changed} as Publication]})).toBeNull();
    for(const changed of [{status:'PENDING'},{basis:'created_at'},{to:report.from},{verifiedAt:'2026-09-15T20:59:59.999999Z'},
      {mapping:'EXCLUSIONS-9'},{revision:1}]) expect(read({captures:[a,{...b,...changed} as AggregateCapture]})).toBeNull();
    expect(read({captures:[a,b,b]})).toBeNull(); expect(read({publications:[second]})).toBeNull();
  });
  it('checks each supplied monetary group and rejects backwards or unchanged reclassification',()=>{
    const change=(group:typeof b.totals, control=second.control.totals)=>read({captures:[a,{...b,totals:group}],
      publications:[first,{...second,control:{...second.control,totals:control}}]});
    expect(change({...b.totals,exceptions:{count:1,amount:'900.00'}})).toBeNull();
    for(const totals of [{...b.totals,finalized:{count:3,amount:'20000.00'}}, a.totals,
      {...b.totals,finalized:{count:3,amount:'3000.00'},exceptions:{count:1,amount:'3300.00'}},
      {...b.totals,exceptions:{count:0,amount:'700.00'}}, {...b.totals,exceptions:{count:1,amount:'0.00'}},
      {...b.totals,finalized:{count:3,amount:'5600.001'}}]) expect(change(totals,totals)).toBeNull();
    const onlyFinal={confirmed:{count:4,amount:'6300.00'},finalized:{count:4,amount:'6000.00'},exceptions:{count:0,amount:'0.00'}};
    expect(change(onlyFinal,onlyFinal)).toBeNull();
    const precise={...onlyFinal,finalized:{count:4,amount:'6300.00'}};
    expect(change(precise,precise)?.revisions[1].finalized.amount).toBe('6300.00');
    const padded={...b.totals,finalized:{count:3,amount:'005600.00'}};
    expect(change(padded)?.revisions[1].finalized.amount).toBe('005600.00');
  });
});
