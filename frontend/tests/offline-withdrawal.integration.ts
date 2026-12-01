import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe,expect,it} from 'vitest';
import type {AssignedWithdrawalViewer,CheckoutViewer} from '@lalapay/api-client';
import {OfflineOwnWithdrawal} from '../apps/agent-portal/src/OfflineOwnAccount';
import {OfflineStaffWithdrawal} from '../apps/backoffice/src/OfflineAgentPanels';
import {OfflineCheckout} from '../apps/iframe-checkout/src/OfflineCheckout';

const producer = fileURLToPath(new URL('../../application/tests/Fixtures/emit-offline-agent-observation.php',import.meta.url));
const fromDatabase = (surface:string,example:string,location='east') =>
  JSON.parse(execFileSync('php',[producer,location,surface,example],{encoding:'utf8'}));
const clock = {tenant:'DEMO-WITHDRAWAL-007',current:true,revision:1,asOf:'2026-09-01T12:08:00Z'};
const player = (example:string):CheckoutViewer => ({...clock,realm:'player',direction:'WITHDRAWAL',session:'local-east-player-withdrawal-'+example});
const checkout = (viewer:CheckoutViewer,observation:unknown) => renderToStaticMarkup(createElement(OfflineCheckout,{viewer,observation}));

describe('reconciled player withdrawals', () => {
  it.each([
    ['held','Finding an agent','Looking for an agent'],['paid','Withdrawal paid','4321'],['cancelled-player','Withdrawal cancelled','You cancelled'],
    ['cancelled-destination','Withdrawal cancelled','payout details'],['claimed','being processed','10.01'],
    ['cancelled-agent','Withdrawal cancelled','could not be completed'],['refunded-agent','Withdrawal cancelled','funds were returned'],
    ['recovery','being processed','10.01'],['restoration','Cancellation pending','waiting for confirmation'],
  ])('projects %s without exposing operational evidence', (example,title,fact) => {
    const read = fromDatabase('player-withdrawal',example);
    const html = checkout(player(example),read);
    expect(html.toLowerCase()).toContain(title.toLowerCase()); expect(html.toLowerCase()).toContain(fact.toLowerCase());
    expect(html).not.toMatch(/WD-01|PAYOUT_CLAIMED|EXCEPTION_REVIEW|AG-WITHDRAWAL|PAYMENT_METHOD|<input|<button/);
    expect(JSON.stringify(read)).not.toMatch(/phase-a|pinned-payload|BANK_NOT_SUPPORTED|external_ref|withdrawal_id|agent_confirmed_unpaid|provider_finality_ref/);
    expect(checkout({...player(example),session:'foreign'},read)).toContain('unavailable');
    if (example === 'held' || example === 'restoration' || example === 'recovery' || example === 'claimed') expect(html).not.toMatch(/funds were returned|successfully paid/i);
  });
  it.each(['exception','lapsed-unpaid'])('withholds unsupported disposition or tenant-specific copy in %s', example => {
    expect(fromDatabase('player-withdrawal',example)).toBeNull();
  });
  it('requires a valid public echo, terminal shape and matching direction', () => {
    const read = fromDatabase('player-withdrawal','paid');
    for (const data of [{...read,category:'operational'},{...read,destinationSuffix:'unmasked-destination'},{...read,status:'processing'},
      {...read,credited:'10.01'}]) expect(checkout(player('paid'),data)).toContain('unavailable');
    expect(checkout({...player('paid'),direction:'DEPOSIT'},{...read,scope:{...read.scope,direction:'DEPOSIT'}})).toContain('unavailable');
    expect(fromDatabase('player-withdrawal','paid','west')).toBeNull();
  });
});
describe('bound assignment facts', () => {
  it.each(['self','agent'])('renders the exact %s assignment and checks its own authority', surface => {
    const example='cancelled-agent', read=fromDatabase(surface,example);
    const staff=surface==='agent';
    const viewer:AssignedWithdrawalViewer={...clock,agent:'AG-WITHDRAWAL-021',realm:staff ? 'tenant' : 'agent',session:'local-east-'+surface+'-'+example,
      ...(staff ? {staff:'local-withdrawal-reviewer',grants:['agents.view','withdrawals.view']} : {})};
    const panel=staff ? OfflineStaffWithdrawal : OfflineOwnWithdrawal;
    const result=(scope:AssignedWithdrawalViewer,data:unknown)=>renderToStaticMarkup(createElement(panel,{viewer:scope,observation:data}));
    expect(result(viewer,read)).toContain('unpaid attestation');
    expect(result(viewer,read)).not.toMatch(/destination|phase-a|verified unpaid|<button/i);
    for(const change of [{agent:'other'},{tenant:'else'},{session:'another'},{revision:2},{asOf:'bad'},{current:false},
      ...(staff ? [{staff:'another'},{grants:['withdrawals.view']},{grants:['agents.view']}] : [{staff:'somebody'}])]) {
      expect(result({...viewer,...change},read)).toContain('unavailable');
    }
    expect(result(viewer,fromDatabase(staff ? 'self' : 'agent',example))).toContain('unavailable');
    expect(fromDatabase(surface,'cancelled-player')).toBeNull();
    expect(fromDatabase(surface,'paid','west')).toBeNull();
  });
});
