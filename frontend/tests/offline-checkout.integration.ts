import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import type {CheckoutViewer} from '@lalapay/api-client';
import {OfflineCheckout} from '../apps/iframe-checkout/src/OfflineCheckout';

const producer = fileURLToPath(new URL('../../application/tests/Fixtures/emit-offline-agent-observation.php', import.meta.url));
const read = (tenant:string, surface:string, example='status') => JSON.parse(execFileSync('php',[producer,tenant,surface,example],{encoding:'utf8'}));
const viewer = (tenant:string, direction:CheckoutViewer['direction']):CheckoutViewer => ({realm:'player',current:true,
  tenant:tenant === 'east' ? 'DEMO-TENANT-001' : 'DEMO-TENANT-002',session:'local-'+tenant+'-player-'+direction.toLowerCase(),
  asOf:'2026-12-01T00:00:00Z',direction,revision:1});
const render = (scope:CheckoutViewer, observation:unknown) => renderToStaticMarkup(createElement(OfflineCheckout,{viewer:scope,observation}));
const deposit = read('east','player-deposit');
describe('status-only checkout from a single stored session', () => {
  it.each([['east','DEPOSIT','132.84','confirming'],['east','WITHDRAWAL','205.62','processing'],
    ['west','WITHDRAWAL','16.03','holdPending'],['west','DEPOSIT','29.15','instructionsUnavailable']] as const)
  ('reads %s %s into the existing player projection', (tenant,direction,amount,status) => {
    const result = read(tenant,'player-'+direction.toLowerCase());
    expect(result.status).toBe(status);
    const html = render(viewer(tenant,direction),result);
    expect(html).toContain(amount);
    expect(html).not.toMatch(/version 2|FROZEN|RECOVERY|payer|DEMO-ONLY|<input|<select|<button|local-east|Time in processing/);
    expect(Object.keys(result).sort()).toEqual(['source','realm','scope','status','requested','currency'].sort());
  });
  it('shows original and credited amounts from a separately reconciled receipt only in its own session', () => {
    const receipt = read('east','player-deposit','receipt');
    const original = viewer('east','DEPOSIT');
    const expected = {...original,session:original.session+'-receipt'};
    const html = render(expected,receipt);
    expect(html).toContain('132.84'); expect(html).toContain('125.31'); expect(html).toContain('BANK_TRANSFER');
    expect(render(original,receipt)).not.toContain('125.31');
    expect(render(expected,deposit)).toContain('Checkout status unavailable');
    for (const patch of [{credited:undefined},{credited:'NaN'},{method:'<script>'},{status:'confirming'},{currency:'USD'}]) {
      expect(render(expected,{...receipt,...patch})).toContain('Checkout status unavailable');
    }
    expect(JSON.stringify(receipt)).not.toMatch(/receipt-key|receipt-payload|receipt-final|ledger|player_ref|journal/i);
  });
  it.each([['submitted','Payment submitted'],['expired','Payment window expired'],['not-found','Payment not found']] as const)
  ('renders the %s window under the bound player only', (example,title) => {
    const window = read('east','player-deposit',example);
    const original = viewer('east','DEPOSIT');
    const expected = {...original,session:original.session+'-'+example};
    const html = render(expected,window);
    expect(html).toContain(title);
    expect(html).toContain('132.84');
    expect(html).not.toMatch(/external_ref|ledger|assigned agent|AGENT_ACTION|<button|<input/i);
    const extra = example === 'submitted' ? 'submittedAt' : 'publicReference';
    expect(Object.keys(window).sort()).toEqual(['source','realm','scope','status','requested','currency',extra].sort());
    if (example === 'submitted') {
      expect(html).toContain('2026-11-30T23:55:00.000000Z');
      expect(html).not.toMatch(/DP-/);
    } else {
      expect(html.match(/DP-01M2QJ2WP00000000000000009/g)).toHaveLength(1);
    }
    expect(render(original,window)).toContain('Checkout status unavailable');
    for (const patch of [{[extra]:null},{[extra]:'bad'},{[extra]:undefined},{credited:'132.84'},
      ...(example === 'submitted' ? [{submittedAt:'2026-12-01T00:00:00.000001Z'},{publicReference:'DP-INVALID'}] : [{submittedAt:expected.asOf}])]) {
      expect(render(expected,{...window,...patch})).toContain('Checkout status unavailable');
    }
    const wrong = {...expected,direction:'WITHDRAWAL' as const};
    expect(render(wrong,{...window,scope:{...window.scope,direction:'WITHDRAWAL'}})).toContain('Checkout status unavailable');
  });
  it.each(['tenant','session','direction','asOf','revision','realm','current'] as const)('withholds amounts on incompatible %s', field => {
    const expected = viewer('east','DEPOSIT');
    const other = {...expected,[field]:field === 'revision' ? 2 : field === 'current' ? false : 'different'};
    expect(render(other,deposit)).not.toMatch(/132.84|Confirming/);
  });
  it('withholds stale, internally scoped, malformed and financially contradictory payloads', () => {
    const expected = viewer('east','DEPOSIT');
    for (const malformed of [read('east','agent'),read('east','self'),read('east','company'),
      {...deposit,status:'processing'},{...deposit,requested:'0.00'},{...deposit,requested:'132.841'},
      {...deposit,currency:'USD'}, {...deposit,status:'CONFIRMED'}]) expect(render(expected,malformed)).toContain('Checkout status unavailable');
    expect(render({...expected,current:'false' as unknown as boolean},deposit)).toContain('Checkout status unavailable');
    expect(render({...expected,asOf:'bad'}, {...deposit,scope:{...deposit.scope,asOf:'bad'}})).toContain('Checkout status unavailable');
  });
});
