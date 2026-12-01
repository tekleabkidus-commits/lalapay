import {describe,expect,it} from 'vitest';
import {displayPostedLedgerRow,floatAccountExamples,postedLedgerExamples,type PostedLedgerRow} from '@lalapay/shared-utils';
import {agentFloatExamples} from '../apps/agent-portal/src/agent-float';
import {agentLedgerExamples,ownLedgerPage,type AgentLedgerRead} from '../apps/agent-portal/src/agent-ledger';
const view=agentFloatExamples.current,read=agentLedgerExamples.current!,scope=floatAccountExamples.current;
const entries=postedLedgerExamples();
const all=(value:AgentLedgerRead,path:(string|null)[]=[null])=>ownLedgerPage(view,value,null,path);
const mutate=(change:(value:AgentLedgerRead)=>void)=>{const value=structuredClone(read);change(value);return value;};
describe('posted agent ledger',()=>{
  it('replays the complete shipped ledger offline, including the original and its separate reversal',()=>{
    const units=(value:string)=>BigInt(value.replace('.',''));
    let book=0n;
    for(const row of [...entries].reverse()) {
      book+=units(row.amount);expect(book).toBe(units(row.balanceAfter));
      expect(displayPostedLedgerRow(scope,row)).toBeTruthy();
    }
    expect(book).toBe(units(scope.ledger_balance));
    expect(units(entries[0].amount)).toBe(-units(entries[1].amount));
  });
  it('follows server cursors and returns only scoped posted facts, including a verified empty date',()=>{
    expect(all(read)?.rows.map(r=>r.entryType)).toEqual(['REVERSAL','ADJUSTMENT_CREDIT','TRANSFER_IN']);
    expect(all(read,[null,'saved-all-b'])?.rows.map(r=>r.reference)).toEqual(['MD-LOCAL-LEDGER-14','DP-LOCAL-LEDGER-13','WD-LOCAL-LEDGER-12']);
    expect(all(read,[null,'saved-all-b','saved-all-c'])?.rows[0]).toMatchObject({amount:'+10,000.00 ETB',balanceAfter:'10,000.00 ETB',attribution:'Staff'});
    expect(ownLedgerPage(view,read,'2026-09-16',[null])?.rows).toEqual([]);
    expect(ownLedgerPage(view,read,'2026-09-15',[null])).toBeNull();
    expect(ownLedgerPage(view,read,'2026-09-19',[null])).toBeNull();
    expect(ownLedgerPage(agentFloatExamples.zero,agentLedgerExamples.zero!,null,[null])?.rows).toEqual([]);
    expect(all(mutate(r=>{r.pages[0].rows=[];r.pages[0].hasMore=false;r.pages[0].nextCursor=null;}))).toBeNull();
    const zeroHead=mutate(r=>{r.lastSequence='0';r.pages[0]={...r.pages[0],lastSequence:'0',rows:[],nextCursor:null,hasMore:false};});
    expect(all(zeroHead)).toBeNull();
  });
  it('rejects foreign, duplicate, stale and unbound pages, rows, cursor paths and falsely complete states',()=>{
    for(const wrong of [{session:'other'},{realm:'tenant'},{lifecycle:'SUSPENDED'},{account:'other'},{currency:'USD'},{access:'removed'},{asOf:'2026-09-18T09:01:00Z'}])
      expect(ownLedgerPage({...view,...wrong} as typeof view,read,null,[null])).toBeNull();
    for(const apply of [
      (r:AgentLedgerRead)=>{r.pages[0].rows[0].account='other';},(r:AgentLedgerRead)=>{r.pages[0].session='other';},
      (r:AgentLedgerRead)=>{r.pages.push(r.pages[0]);},(r:AgentLedgerRead)=>{r.pages[0].complete='true' as unknown as boolean;},
      (r:AgentLedgerRead)=>{r.pages[0].rows[0].sequence='6';},(r:AgentLedgerRead)=>{r.pages[0].rows[1].id=r.pages[0].rows[0].id;},
      (r:AgentLedgerRead)=>{r.pages[0].rows[1].balanceAfter='12499.75';},(r:AgentLedgerRead)=>{r.pages[0].rows[0].balanceAfter='12501.75';},
    ]) expect(all(mutate(apply))).toBeNull();
    expect(all(mutate(r=>{r.pages[0].rows[0].amount='-12575.76';}))).toBeNull();
    expect(all(mutate(r=>{r.pages[0].rows[1].amount='12575.75';}))).toBeNull();
    expect(all(read,[null,'saved-day-b'])).toBeNull();
    expect(all(mutate(r=>{r.pages[1].nextCursor='saved-all-b';}),[null,'saved-all-b'])).toBeNull();
    expect(all(mutate(r=>{r.pages[1].rows[0].sequence='3';}),[null,'saved-all-b'])).toBeNull();
    expect(all(mutate(r=>{r.pages[1].rows[0].balanceAfter='12600.00';}),[null,'saved-all-b'])).toBeNull();
    expect(ownLedgerPage(agentFloatExamples.stale,agentLedgerExamples.stale!,null,[null])).toBeTruthy();
  });
  it('uses signed exact money, public reference rules and the supplied permitted actor display',()=>{
    const basic=entries[2];
    for(const patch of [{amount:'0.00'},{amount:'1.0'},{amount:100},{amount:'90071992547409930.00'},{amount:'-1.00'},
      {amount:'100.00',balanceAfter:'99.99'},{reference:'DP-UNRELATED'},{reference:'FT-private ref'},{attribution:'Agent real name'},
      {entryType:'ROUTING_EXPOSURE'},{entryType:'__proto__'},{postedAt:'2026-09-18T09:00:00.000000001Z'},{balanceAfter:'-1.00'},
      {sequence:'9223372036854775808'}, {sequence:'1',balanceAfter:'200.00'}]) {
      expect(displayPostedLedgerRow(scope,{...basic,...patch} as PostedLedgerRow)).toBeNull();
    }
    const exact={...basic,amount:'9007199254740993.01',balanceAfter:'9007199254740993.01',attribution:null};
    expect(displayPostedLedgerRow(scope,exact)?.amount).toBe('+9,007,199,254,740,993.01 ETB');
    expect(displayPostedLedgerRow(scope,exact)?.attribution).toBeNull();
    expect(displayPostedLedgerRow(scope,{...basic,amount:'0000000000000100.00'})?.amount).toBe('+100.00 ETB');
    const extended={...basic,privateName:'staff-only',correlationId:'staff-only',evidence:'staff-only'};
    expect(JSON.stringify(displayPostedLedgerRow(scope,extended))).not.toContain('staff-only');
    expect(displayPostedLedgerRow(scope,{...entries[5],entryType:'WITHDRAWAL_EXCEPTION_CREDIT'})?.entryType).toBe('WITHDRAWAL_EXCEPTION_CREDIT');
  });
  it('keeps sequence order at shared or interleaved transaction instants and enforces the exact UTC date',()=>{
    const data=mutate(r=>{r.pages[0].rows[1].postedAt='2026-09-18T08:50:00Z';r.pages[0].rows[2].postedAt='2026-09-18T08:59:00Z';});
    expect(all(data)?.rows.map(r=>r.sequence)).toEqual(['7','6','5']);
    const day=(instant:string)=>mutate(r=>{r.pages[5].rows[0].postedAt=instant;});
    expect(ownLedgerPage(view,day('2026-09-17T23:59:59.999999999Z'),'2026-09-17',[null])).toBeTruthy();
    expect(ownLedgerPage(view,day('2026-09-17T24:00:00Z'),'2026-09-17',[null])).toBeNull();
  });
});
