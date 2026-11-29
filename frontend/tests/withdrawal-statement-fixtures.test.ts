import {readFileSync} from 'node:fs';
import {describe,expect,it} from 'vitest';
import {statementFixtures,type StatementDisplayFixture} from '../apps/backoffice/src/statement-fixtures';

// Fixture verification only. The Backoffice renders the supplied whole-artifact totals.
function assertConfirmedSubtotals(confirmed:string,finalized:string,unfinalized:string){
 const minor=(amount:string)=>{
  expect(amount).toMatch(/^[0-9]{1,16}\.[0-9]{2}$/);
  return BigInt(amount.replace('.',''));
 };
 expect(minor(finalized)+minor(unfinalized)).toBe(minor(confirmed));
}

describe('supplied withdrawal statement fixture totals',()=>{
 it('reconciles every supplied Backoffice page and preview',()=>{
  for(const fixture of Object.values<StatementDisplayFixture>(statementFixtures)){
   const pages=fixture.preview?[...fixture.pages,fixture.preview]:fixture.pages;
   for(const {totals} of pages){
    assertConfirmedSubtotals(totals.confirmed,totals.providerFinalized,totals.providerUnfinalized);
   }
  }
 });
 it.each(['five-withdrawals-final-v2','customization-exception-final-v2','zero-activity-final-v2'])(
  'reconciles confirmed withdrawal totals in the authoritative %s asset',name=>{
   const asset=new URL(`../../documentation/docs-external/integration/fixtures/${name}.json`,import.meta.url);
   const statement=JSON.parse(readFileSync(asset,'utf8'));
   expect(statement.currency).toBe('ETB');
   const totals=statement.totals.withdrawals;
   assertConfirmedSubtotals(totals.confirmed_amount,totals.confirmed_provider_finalized_amount,totals.confirmed_provider_unfinalized_amount);
  }
 );
});
