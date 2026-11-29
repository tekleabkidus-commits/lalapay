import {describe,expect,it} from 'vitest';
import {staffFundingExamples as examples} from '../apps/backoffice/src/staff-funding-fixtures';
import {fundingMinutesRemaining,fundingPosting,fundingQueue,observeFunding,type FinanceRow,type StaffFundingView} from '../apps/backoffice/src/staff-funding';

const view=examples.current;
const rows=view.response!.rows;
const top='FR-01M2QJ2WP00000000000000001',cash='FR-01M2T66HG00000000000000002';
const changed=(reference:string,change:(row:FinanceRow)=>FinanceRow,base:StaffFundingView=view):StaffFundingView=>
 ({...base,response:{...base.response!,rows:base.response!.rows.map(row=>row.request.reference===reference?change(row):row)}});
const result=(v:StaffFundingView,ref:string)=>fundingQueue(v)?.find(item=>item.record.reference===ref);
describe('staff funding read authority and posted closure',()=>{
 it('rounds the stored deadline at full UTC precision relative to the observation',()=>{
  const observed='2026-09-19T08:00:00.000000001Z';
  expect(fundingMinutesRemaining('2026-09-19T08:01:00.000000002+00:00',observed)).toBe(2);
  expect(fundingMinutesRemaining('2026-09-19T08:01:00.0000000010Z',observed)).toBe(1);
  expect(fundingMinutesRemaining('2026-09-19T08:01:00Z',observed)).toBe(1);
 });
 it('requires the distinct tenant finance read and a complete matching account observation',()=>{
  for(const v of [null,examples.denied,{...view,current:false},{...view,realm:'agent' as const},{...view,grants:['agents.view_balance']},
   {...view,scope:{...view.scope,session:'changed'}},{...view,agents:[view.agents[0]]},{...view,response:{...view.response!,complete:false}}])expect(fundingQueue(v)).toBeNull();
  for(const change of [{tenant:'other'},{agent:'other'},{account:'other'},{currency:'USD'},{minorUnits:4},{asOf:'2026-09-20T10:00:00Z'}])
   expect(fundingQueue(changed(top,r=>({...r,request:{...r.request,...change}})))).toBeNull();
  expect(fundingQueue(examples.empty)).toEqual([]);expect(fundingQueue(examples.featuresOff)).toEqual(fundingQueue(view));
  const all=fundingQueue(view)!;expect(all).toHaveLength(9);
  const open=all.filter(item=>['SUBMITTED','UNDER_REVIEW','APPROVED'].includes(item.record.status));
  expect(open.map(item=>[item.alias,item.deadline.slice(11,16),item.record.status])).toEqual([
   ['AG-LOCAL-FUNDING-02','10:20','SUBMITTED'],['AG-LOCAL-FLOAT','11:00','APPROVED'],['AG-LOCAL-FLOAT','12:00','UNDER_REVIEW']]);
  expect(open.every(item=>item.record.execution===null)).toBe(true);
 });
 it('rejects duplicated request/entry/active kind and unsourced SLA or closure',()=>{
  const source=view.response!,extra=rows[0];
  for(const dup of [extra,{...extra,request:{...extra.request,reference:'FR-01M2WAVT000000000000000099'}}])
   expect(fundingQueue({...view,response:{...source,rows:[...rows,dup]}})).toBeNull();
  expect(fundingQueue(changed(cash,r=>({...r,request:{...r.request,execution:{...r.request.execution!,entryId:'local-post-11',
   postedEntry:{...r.request.execution!.postedEntry,id:'local-post-11'}}}})))).toBeNull();
  expect(fundingQueue(changed(top,r=>({...r,reviewSlaAt:'2026-09-16T00:00:00Z'})))).toBeNull();
  for(const patch of [{requestReference:cash},{entryId:'different'},{operationReference:'FFR-'+cash}])
   expect(fundingQueue(changed(top,r=>({...r,request:{...r.request,execution:{...r.request.execution!,...patch}}})))).toBeNull();
  expect(fundingQueue(changed(cash,r=>({...r,request:{...r.request,timeline:r.request.timeline.filter(e=>e.status!=='APPROVED')}})))).toBeNull();
 });
 it('distinguishes rejection reuse, proof availability and distinct active dual approvals',()=>{
  const all=fundingQueue(view)!;
  expect(all.filter(i=>i.record.rejection).map(i=>[i.record.rejection!.resubmittable,i.review!.proof])).toEqual([
   [true,'AVAILABLE'],[false,'AVAILABLE'],[false,'QUARANTINED']]);
  const inspected=result(view,cash)!;
  expect(inspected.review).toEqual({proof:'PERMITTED_WITHOUT_PROOF',reviewer:'STAFF-LOCAL-QUEUE-01',firstApprover:'STAFF-LOCAL-FINANCE-05',executingApprover:'STAFF-LOCAL-FINANCE-07'});
  for(const change of [{reviewer:inspected.review!.firstApprover},{executingApprover:inspected.review!.firstApprover},{proof:'SCAN_PENDING' as const},
   {reference:top},{scope:{...view.scope,staff:'other'}}]){
   const row=result(changed(cash,r=>({...r,review:{...r.review!,...change}})),cash)!;
   expect(row.review).toBeNull();expect(row.record.execution?.amount).toBe('−350.00 ETB');
  }
  expect(result(examples.missingDetail,cash)?.review).toBeNull();
  expect(result(examples.earlier,rows[0].request.reference)?.review?.proof).toBe('SCAN_PENDING');
 });
 it('only joins the exact prior posted entry after a second staff grant',()=>{
  expect(fundingPosting(view,top)).toBeNull();const both=examples.withLedger;
  expect(fundingPosting(both,top)).toEqual({postedAt:'2026-09-17T12:00:00Z',amount:'+10,000.00 ETB',balanceAfter:'10,000.00 ETB',
   actor:'STAFF-LOCAL-FINANCE-02',correlation:'a11a3d19-0001-4501-8001-000000000011'});
  expect(fundingPosting(both,cash)).toBeNull();expect(result(both,cash)?.record.execution?.operationReference).toBe('FFR-'+cash);
  expect(fundingPosting({...both,ledger:{...both.ledger,grants:['funding_requests.view']}},top)).toBeNull();
  expect(fundingPosting({...both,ledger:{...both.ledger,selected:{...both.ledger.selected,session:'another'}}},top)).toBeNull();
  const relink=changed(top,r=>({...r,request:{...r.request,execution:{...r.request.execution!,entryId:'different',
   postedEntry:{...r.request.execution!.postedEntry,id:'different'}}}}),both);
  expect(result(relink,top)?.record.execution).toEqual(result(both,top)?.record.execution);
  expect(fundingPosting(relink,top)).toBeNull();
 });
 it('pins complete membership, sealed request facts, time progression and the original execution pointer',()=>{
  const early=observeFunding(examples.earlier.scope,fundingQueue(examples.earlier)!);
  const current=observeFunding(view.scope,fundingQueue(view)!,early);expect(current.admitted).toBe(true);
  expect(observeFunding(examples.earlier.scope,fundingQueue(examples.earlier)!,current).admitted).toBe(false);
  const full=fundingQueue(view)!;
  for(const changedRows of [[],full.slice(1),[...full,{...full[0],record:{...full[0].record,reference:'new'}}],
   full.map(item=>item.record.reference===top?{...item,postingKey:'replacement'}:item)])
   expect(observeFunding(view.scope,changedRows,current).admitted).toBe(false);
  const noReview=observeFunding(view.scope,fundingQueue(examples.missingDetail)!,current);
  expect(noReview.admitted).toBe(true);expect(result(examples.missingDetail,top)?.review).toBeNull();
  const switched=changed(top,r=>({...r,review:{...r.review!,reviewer:'STAFF-LOCAL-OTHER'}}));
  const hidden=observeFunding(view.scope,fundingQueue(switched)!,noReview);
  expect(hidden.admitted).toBe(true);expect(hidden.withheldReview.has(top)).toBe(true);
  expect(observeFunding(view.scope,full,hidden).withheldReview.size).toBe(0);
 });
});
