import {describe,expect,it} from 'vitest';
import {floatAccountExamples} from '@lalapay/shared-utils';
import {staffFloatExamples} from '../apps/backoffice/src/staff-float-fixtures';
import {staffFloat,type ComponentEvidence,type ComponentRow,type StaffFloatView} from '../apps/backoffice/src/staff-float';

const current=staffFloatExamples.current,response=current.response!,exposure=response.routing_exposure!,hold=response.hard_hold!;
const inspect=(patch:Partial<StaffFloatView['selected']>)=>staffFloat({...current,selected:{...current.selected,...patch}});
const source=(patch:Partial<typeof response>)=>staffFloat({...current,response:{...response,...patch}});
const reservations=(patch:Partial<ComponentEvidence>)=>source({routing_exposure:{...exposure,...patch}});
const withRow=(patch:Partial<ComponentRow>)=>reservations({rows:[{...exposure.rows[0],...patch},exposure.rows[1]]});

describe('selected staff float account',()=>{
 it('requires current staff balance authority and the selected account observation',()=>{
  for(const view of [null,{...current,realm:'saas' as const},{...current,current:false},{...current,grants:['agents.view_ledger']},{...current,grants:['agents.topup_balance']},{...current,response:null}])expect(staffFloat(view)).toBeNull();
  for(const key of ['tenant','staff','session','agent','account','currency','asOf'])expect(inspect({[key]:'other'})).toBeNull();
  expect(inspect({revision:8})).toBeNull();expect(inspect({minorUnits:0})).toBeNull();
  expect(source({snapshot:floatAccountExamples.replacement})).toBeNull();
  expect(staffFloat(current)?.balances.available_float).toBe('10,000.00 ETB');
  expect(staffFloat(staffFloatExamples.replacement)?.balances.available_float).toBe('10,500.00 ETB');
 });
 it('keeps verified zero distinct from missing, incomplete or stale component details',()=>{
  expect(staffFloat(staffFloatExamples.zero)?.routing_exposure).toEqual([]);
  expect(staffFloat(staffFloatExamples.zero)?.hard_hold).toEqual([]);
  expect(staffFloat(staffFloatExamples.missing)?.hard_hold).toBeNull();
  expect(reservations({rows:[]})?.routing_exposure).toBeNull();
  expect(reservations({complete:false})?.routing_exposure).toBeNull();
  expect(reservations({scope:staffFloatExamples.replacement.selected})?.routing_exposure).toBeNull();
  expect(source({routing_exposure:null})?.hard_hold).toHaveLength(1);
 });
 it('admits only positive, bound, active deposits; duplicate sources are unavailable',()=>{
  for(const patch of [{scope:staffFloatExamples.replacement.selected},{status:'RELEASED'},{component:'hard_hold' as const},
   {amount:'0.00'},{amount:'1300.2'},{amount:'1800.25'},{source:'MANUAL_DEPOSIT' as const},
   {publicReference:'MD-FLOAT-X'},{publicReference:exposure.rows[1].publicReference}]){
   expect(withRow(patch)?.routing_exposure).toBeNull();
  }
  const duplicate=source({hard_hold:{...hold,rows:[{...hold.rows[0],publicReference:exposure.rows[0].publicReference}]}});
  expect(duplicate?.routing_exposure).toBeNull();expect(duplicate?.hard_hold).toBeNull();
  const manual=source({hard_hold:{...hold,rows:[{...hold.rows[0],source:'MANUAL_DEPOSIT',publicReference:'MD-FLOAT-HOLD',amount:'00700.50'}]}});
  expect(manual?.hard_hold).toEqual([{source:'MANUAL_DEPOSIT',publicReference:'MD-FLOAT-HOLD',amount:'700.50 ETB'}]);
 });
 it('projects only display fields, independently of ledger and transaction grants',()=>{
  const projection=staffFloat(current)!;
  expect(Object.keys(projection).sort()).toEqual(['agentReference','asOf','balances','hard_hold','revision','routing_exposure']);
  expect(Object.keys(projection.routing_exposure![0]).sort()).toEqual(['amount','publicReference','source']);
  expect(JSON.stringify(projection)).not.toMatch(/staff-float-demo|staff-view-demo|account-float-demo/);
 });
 it('reconciles complete synthetic component evidence against each supplied total offline',()=>{
  const minor=(amount:string)=>BigInt(amount.replace('.',''));
  for(const example of Object.values(staffFloatExamples)){
   const sourced=example.response!;
   for(const component of ['routing_exposure','hard_hold'] as const){
    const list=sourced[component];
    if(list?.complete)expect(list.rows.reduce((sum,row)=>sum+minor(row.amount),0n)).toBe(minor(sourced.snapshot[component]));
   }
  }
 });
});
