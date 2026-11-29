import {describe,expect,it} from 'vitest';
import {staffLedgerExamples as examples} from '../apps/backoffice/src/staff-ledger-fixtures';
import {ledgerCapture,loadLedgerPage,linkedReversal,readLedger,type LedgerCapture,type LedgerNote,type LedgerPage} from '../apps/backoffice/src/staff-ledger';

const current=examples.current,full=current.response!,first=full.pages[0],slot=full.slots[0];
const patched=(patch:Partial<LedgerPage>):LedgerCapture=>({...full,pages:[{...first,...patch},...full.pages.slice(1)]});
const notes=(patch:Partial<LedgerNote>)=>patched({notes:[{...first.notes[0],...patch},...first.notes.slice(1)]});
const visible=(c:LedgerCapture)=>loadLedgerPage(c,c.slots[0])!;
describe('authorized posted ledger inspection',()=>{
 it('separates staff ledger access from balance, posting, export, agent and other staff contexts',()=>{
  for(const view of [null,examples.balanceOnly,{...current,grants:['ledger.reverse','ledger.export']},{...current,current:false},{...current,realm:'agent' as const}])expect(ledgerCapture(view)).toBeNull();
  for(const key of ['tenant','staff','session','account','agent','capture','agentReference'])expect(ledgerCapture({...current,selected:{...current.selected,[key]:'other'}})).toBeNull();
  expect(ledgerCapture(current)).toBe(full);expect(ledgerCapture({...current,response:{...full,complete:false}})).toBeNull();
 });
 it('checks a complete saved manifest independently of returned pages',()=>{
  for(const change of [{oldest:'4'},{opening:'12400.74'},{from:'2026-02-30T00:00:00Z'},{cursor:full.slots[1].cursor}]){
   expect(ledgerCapture({...current,response:{...full,slots:[{...slot,...change},...full.slots.slice(1)]}})).toBeNull();
  }
  expect(ledgerCapture({...current,response:{...full,slots:[],pages:[]}})).toBeNull();
  expect(ledgerCapture(examples.emptyAccount)?.entryCount).toBe('0');
  const missing=readLedger(examples.missing.response!);expect(missing.pages.size).toBe(2);expect(missing.pages.has(full.slots[1].cursor)).toBe(false);
 });
 it('admits only properly signed, contiguous pages with observed bounds and source-provided balances',()=>{
  for(const patch of [{amount:'75.00',entryType:'DEPOSIT_DEBIT' as const},{sequence:'6'},{balanceAfter:'12600.00'},{postedAt:'2026-09-18T08:29:00Z'}]){
   expect(loadLedgerPage(patched({rows:[{...first.rows[0],...patch},...first.rows.slice(1)]}),slot)).toBeNull();
  }
  const shifted=patched({rows:[{...first.rows[0],postedAt:slot.from},first.rows[1],{...first.rows[2],postedAt:slot.to}]});
  expect(visible(shifted)).toHaveLength(3);
  expect(loadLedgerPage(patched({rows:[first.rows[0],{...first.rows[1],balanceAfter:'12499.00'},first.rows[2]]}),slot)).toBeNull();
  for(const amount of ['-12575.75','-12575.76']){
   expect(loadLedgerPage(patched({rows:[{...first.rows[0],amount},...first.rows.slice(1)]}),slot)).toBeNull();
  }
  const dup={...full,pages:[first,{...full.pages[1],rows:full.pages[1].rows.map((r,i)=>i===0?{...r,id:first.rows[0].id}:r)},full.pages[2]]};
  expect(readLedger(dup).pages.size).toBe(1);
 });
 it('projects staff-only notes and binds reciprocal full-amount evidence without opening files',()=>{
  const rows=visible(full);expect(linkedReversal(rows[0],rows)).toBe(rows[1]);expect(linkedReversal(rows[1],rows)).toBe(rows[0]);
  const reversal=first.notes[0];
  expect(visible(notes({scope:{...reversal.scope,session:'other'}}))[0].note).toBeNull();
  expect(visible(notes({reason:'verifiedFunding'}))[0].note).toBeNull();
  expect(visible(notes({evidence:{...reversal.evidence!,entry:'other'}}))[0].note?.evidence).toBeNull();
  expect(visible(notes({evidence:{...reversal.evidence!,summary:'adjustmentChecked'}}))[0].note?.evidence).toBeNull();
  expect(visible(notes({correlation:'unreviewed free text'}))[0].note).toBeNull();
  expect(visible(notes({transfer:{scope:full.scope,reference:'FT-LOCAL-LEDGER-15',corrects:'FT-LOCAL-UNKNOWN'}}))[0].note?.corrects).toBeNull();
  expect(linkedReversal(rows[0],[rows[0],{...rows[1],signed:'74.99'}])).toBeNull();
  expect(linkedReversal(rows[0],[rows[0],{...rows[1],note:null}])).toBeNull();
 });
 it('preserves admitted postings while withholding changed or removed private metadata',()=>{
  const known=readLedger(full);
  for(const proposal of [notes({actor:'STAFF-LOCAL-OTHER'}),notes({correlation:first.notes[1].correlation}),
   notes({evidence:{...first.notes[0].evidence!,reference:'EV-LOCAL-OTHER'}}),
   patched({rows:[{...first.rows[0],balanceAfter:'19000.00'},...first.rows.slice(1)]})]){
   const saved=readLedger(proposal,known).pages.get(slot.cursor)!;
   expect(saved[0].row).toEqual(known.pages.get(slot.cursor)![0].row);expect(saved[0].note).toBeNull();
  }
  const restored=readLedger(full,readLedger(patched({notes:[]}),known));
  expect(restored.pages.get(slot.cursor)![0].note?.actor).toBe('STAFF-LOCAL-RISK-04');
  const newer=readLedger(examples.updated.response!,known);
  const late=readLedger(full,newer);expect(late.admitted).toBe(false);expect(readLedger(full,late).admitted).toBe(false);
  expect(readLedger(examples.updated.response!,late).admitted).toBe(true);
 });
 it('replays all seven synthetic postings offline through each opening and closing balance',()=>{
  const cents=(s:string)=>BigInt(s.replace('.',''));let book=0n;
  for(const s of [...full.slots].reverse()){
   expect(cents(s.opening)).toBe(book);
   for(const row of [...full.pages.find(p=>p.cursor===s.cursor)!.rows].reverse()){
    book+=cents(row.amount);expect(book).toBe(cents(row.balanceAfter));
   }
   expect(cents(s.closing)).toBe(book);
  }
  expect(book).toBe(1250075n);
 });
});
