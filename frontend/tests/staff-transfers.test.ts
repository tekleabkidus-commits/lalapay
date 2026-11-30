import {expect,it} from 'vitest';
import {staffTransferExamples as samples} from '../apps/backoffice/src/staff-transfer-fixtures';
import {staffTransferRows,type StaffTransferView} from '../apps/backoffice/src/staff-transfers';

const current=():StaffTransferView=>structuredClone(samples.current);
it('reads balanced posted transfers only from a current tenant staff session holding the transfer view grant',()=>{
  const cases=[samples.denied,samples.switched,samples.missing,{...samples.current,realm:'saas' as const},
    {...samples.current,current:false},{...samples.current,grants:['agents.view_ledger']},null];
  for (const view of cases) expect(staffTransferRows(view)).toBeNull();
  expect(staffTransferRows(samples.empty)).toEqual([]);
  expect(staffTransferRows(samples.earlier)).toHaveLength(2);
  const [correction,sent,received]=staffTransferRows(current())!;
  expect([received.credit.amount,received.credit.balance,received.recovery]).toEqual(['+500.00 ETB','12,650.75 ETB',{amount:'125.00 ETB',balance:'12,525.75 ETB'}]);
  expect(sent.debit.amount).toBe('−250.00 ETB');
  expect(sent.credit.amount).toBe('+250.00 ETB');
  expect(correction.original).toBe(sent.reference);
  expect(correction.debit.account).toBe(sent.credit.account);
  expect(correction.credit.account).toBe(sent.debit.account);
  expect(correction.actor).not.toBe(correction.checker);
});
it('reconciles every gross pair and separate recipient recovery in exact minor units offline',()=>{
  const units=(value:string)=>BigInt(value.replace('.',''));
  for (const row of current().response!.rows) {
    expect(units(row.credit.entry.amount)).toBe(units(row.gross));
    expect(units(row.debit.entry.amount)+units(row.credit.entry.amount)).toBe(0n);
    let balance=units(row.credit.entry.balanceAfter);
    if (row.recovery) {
      for (const entry of row.recovery.postings) {
        balance+=units(entry.amount);
        expect(units(entry.balanceAfter)).toBe(balance);
      }
      expect(units(row.recovery.balanceAfter)).toBe(balance);
      expect(units(row.credit.entry.balanceAfter)-balance).toBe(units(row.recovery.amount));
    }
  }
});
it('rejects foreign and mismatched postings, recovery, relationship, approvals and full correction links',()=>{
  const edits:((v:StaffTransferView)=>void)[]=[
    v=>{v.response!.complete=false;},
    v=>{v.response!.rows[0].debit.scope={...v.scope,staff:'foreign'};},
    v=>{v.response!.rows[0].credit.entry.tenant='other';},
    v=>{v.response!.rows[1].actor={...v.response!.rows[1].actor,realm:'agent',agent:'other'};},
    v=>{v.response!.rows[1].facts={...v.response!.rows[1].facts,scope:{...v.scope,session:'foreign'}};},
    v=>{v.response!.rows[0].debit.entry.amount='-249.99';},
    v=>{v.response!.rows[1].credit.operation=v.response!.rows[0].credit.operation;},
    v=>{v.response!.rows[1].recovery!.amount='49.99';},
    v=>{v.response!.rows[1].recovery!.balanceAfter='600.01';},
    v=>{v.response!.rows[1].recovery!.account='other';},
    v=>{v.response!.rows[1].recovery!.postings[0].entryType='TRANSFER_OUT';},
    v=>{v.response!.rows[1].facts.riskRecipientAllowed=false;},
    v=>{v.response!.rows[0].facts.hierarchyVersion=50;},
    v=>{v.response!.rows[0].credit.entry.sequence='2';},
    v=>{v.response!.rows[1].recovery!.postings[0].sequence='9';},
    v=>{const actor=v.response!.rows[0].actor;if(actor.realm==='tenant')actor.checker=actor.maker;},
    v=>{v.response!.rows[0].original=v.response!.rows[0].reference;},
    v=>{v.response!.rows[0].original=v.response!.rows[2].reference;},
  ];
  for (const edit of edits) {const view=current();edit(view);expect(staffTransferRows(view)).toBeNull();}
});
it('admits equivalent decimal spellings and bounded lists whose original transfer needs an independent detail read',()=>{
  const view=current(), correction=view.response!.rows[0], sent=view.response!.rows[1];
  correction.gross='00250.00';sent.credit.entry.amount='0250.00';sent.debit.entry.amount='-00250.00';
  sent.recovery!.amount='050.00';
  expect(staffTransferRows(view)).toHaveLength(3);
  view.response!.rows=view.response!.rows.filter(row=>row.reference!==correction.original);
  expect(staffTransferRows(view)?.map(row=>row.reference)).toContain(correction.reference);
});
it('reconciles multiple recipient recovery entries to a separate account-bound receipt',()=>{
  const view=current(), rows=view.response!.rows, recovery=rows[1].recovery!, first=recovery.postings[0];
  rows[0].debit.entry.sequence='8';
  first.amount='-20.00'; first.balanceAfter='630.00';
  recovery.postings.push({...first,id:'another-child-recovery',sequence:'7',amount:'-30.00',balanceAfter:'600.00'});
  recovery.reconciliation.entries=[
    {id:'staff-transfer-recovery-6',sequence:'6',amount:'-20.00',balanceAfter:'630.00'},
    {id:'another-child-recovery',sequence:'7',amount:'-30.00',balanceAfter:'600.00'},
  ];
  const units=(amount:string)=>BigInt(amount.replace('.',''));
  let book=units(rows[1].credit.entry.balanceAfter), recovered=0n;
  for(const posting of recovery.postings) {
    book+=units(posting.amount); recovered-=units(posting.amount);
    expect(book).toBe(units(posting.balanceAfter));
  }
  expect(recovered).toBe(units(recovery.reconciliation.recovered));
  expect(book).toBe(units(recovery.reconciliation.closingBalance));
  expect(staffTransferRows(view)?.[1].recoveryEntries).toHaveLength(2);
  first.balanceAfter='630.01';
  expect(staffTransferRows(view)).toBeNull();
  first.balanceAfter='651.00';recovery.reconciliation.entries[0].balanceAfter='651.00';
  expect(staffTransferRows(view)).toBeNull();
  const single=current(), detail=single.response!.rows[1].recovery!;
  detail.balanceAfter=detail.postings[0].balanceAfter='600.01';
  expect(staffTransferRows(single)).toBeNull();
});
