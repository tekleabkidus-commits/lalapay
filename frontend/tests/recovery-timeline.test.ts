import React from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {App} from '../apps/backoffice/src/App';
import {describe, expect, it} from 'vitest';
import {recoveryTimeline, recoveryWindows, type RecoveryWindow} from '../apps/backoffice/src/recovery-timeline';

const current = {...recoveryWindows.current, routed: recoveryWindows.current.routed[0]};
const dp = current.routed.reference, md = current.manual.reference;
describe('masked staff recovery history', () => {
  it('resolves either supplied public reference to the same chronology without exposing record identifiers', () => {
    const rows = recoveryTimeline(current, dp);
    expect(rows).toEqual(recoveryTimeline(current, md));
    expect(rows.map(row => row.label)).toEqual(['assigned','deadline','expired','drafted','held','pending','confirmed']);
    expect(rows.map(row => row.maskedReference)).toEqual([...Array(3).fill('DP-••••-51'),...Array(4).fill('MD-••••-81')]);
    for (const ref of [dp, md, current.routed.player, current.staff, current.tenant]) expect(JSON.stringify(rows)).not.toContain(ref);
  });
  it('requires an explicit scoped related record, matching tenant/player and ordered closure evidence', () => {
    const cases: RecoveryWindow[] = [
      {...current, manual: null} as unknown as RecoveryWindow,
      recoveryWindows.restricted,
      {...recoveryWindows.restricted, grants:['support_lookup.view','manual_deposits.view','manual_deposits.view_related_transaction']},
      ...[{revision:'old-revision'}, {staff:'different-staff'}, {observedAt:current.routed.assignedAt}, {relatedDeposit:'DP-LOCAL-CLOSED-52'}, {tenant:'other'}, {player:'different-player'},
        {reason:'OTHER'}, {state:'DRAFT'}, {draftedAt:current.routed.assignedAt}, {confirmedAt:'bad'},
        {confirmedAt:'2026-09-10T10:40:00.0000001Z'}].map(update => ({...current, manual:{...current.manual,...update}} as RecoveryWindow)),
    ];
    for (const view of cases) {
      expect(recoveryTimeline(view, dp).map(event => event.label)).toEqual(['assigned','deadline','expired']);
      expect(recoveryTimeline(view, md).some(entry => entry.maskedReference.startsWith('DP-'))).toBe(false);
    }
  });
  it('resolves a directly searched masked manual subject without a supplied relation or routed evidence', () => {
    for (const view of [recoveryWindows.restricted, {...current, routed: null}, {...current, manual: {...current.manual,relatedDeposit:'other'}}] as RecoveryWindow[]) {
      expect(recoveryTimeline(view, md).map(row => row.label)).toEqual(['drafted','held','pending','confirmed']);
    }
    expect(recoveryTimeline({...current, manual:{...current.manual, tenant:'other'}}, md)).toEqual([]);
  });
  it('withholds all details when the staff scope, fresh observation, or routed subject is missing', () => {
    for (const view of [null, {...current, grants: 'support_lookup.view'}, {...current, grants: null}, {...current, grants:[42,'support_lookup.view']},
      {...current, fresh: 'false'}, {...current, routed: null}, {...current, revision: 'changed'}, recoveryWindows.stale,recoveryWindows.denied,{...current,realm:'saas'},
      {...current,tenant:''},{...current,staff:''},{...current,observedAt:'unknown'},
      {...current,routed:{...current.routed,tenant:'other'}}, {...current,routed:{...current.routed,state:'CONFIRMED'}},
    ] as RecoveryWindow[]) expect(recoveryTimeline(view, dp)).toEqual([]);
    for (const ref of ['', 'DP-LOCAL-CLOSED-', 'DP-••••-51', 'DP-LOCAL-CLOSED-52']) expect(recoveryTimeline(current, ref)).toEqual([]);
  });
});

it('does not substitute demo access for an explicitly missing support projection at the App entry', () => {
  const html = renderToStaticMarkup(React.createElement(App, {supportView:null}));
  const region = html.split('id="support-lookup"')[1].split('</section>')[0];
  expect(region).toContain('Support lookup unavailable.');
  expect(region).not.toContain('<form');
  expect(region).not.toContain('Open example timeline');
});

const pnfWindow = recoveryWindows.notFound;
const pnf = pnfWindow.routed;
describe('payment-not-found support history', () => {
  it('matches the default and standalone windows, including an unchanged request amount', () => {
    const full = recoveryTimeline(recoveryWindows.current, pnf.reference);
    expect(full).toEqual(recoveryTimeline(pnfWindow, pnf.reference));
    expect(full).toEqual([
      {label:'assigned', at:'2026-09-10T09:50:00Z', maskedReference:'DP-••••-52', requestedAmount:'425.00 ETB'},
      {label:'submitted', at:'2026-09-10T10:00:00Z', maskedReference:'DP-••••-52'},
      {label:'notFoundDecision', at:'2026-09-10T10:06:00Z', maskedReference:'DP-••••-52'},
    ]);
    expect(recoveryTimeline(pnfWindow, md)).toEqual([]);
  });
  it('requires a scoped explicit decision and a valid chronology, with no credit, receipt or expiry data', () => {
    const invalid = [
      {decision: null}, {decision:{...pnf.decision, at: 'bad'}}, {submittedAt:undefined},
      {submittedAt:'2026-09-10T10:06:00.0000001Z'}, {assignedAt:pnf.decision.at},
      {decision:{...pnf.decision, at:'2026-09-10T10:40:00.0000001Z'}},
      ...['staff','tenant','revision','player','reference','state','observedAt','paymentDeadline'].map(key => ({decision:{...pnf.decision, [key]:'other'}})),
      {requested:'425.001'}, {currency:'USD'}, {requested:'0.00'}, {receipt:{}}, {deadline:pnf.assignedAt}, {expiredAt:pnf.decision.at},
    ];
    for (const fields of invalid) expect(recoveryTimeline({...pnfWindow,routed:{...pnf,...fields}} as RecoveryWindow, pnf.reference)).toEqual([]);
    for (const ref of ['52','DP-••••-52','DP-LOCAL-CLOSED-5']) expect(recoveryTimeline(pnfWindow, ref)).toEqual([]);
  });
  it('isolates duplicate exact references without disturbing independent source subjects', () => {
    const duplicate = {...pnf,player:'another-player'};
    const ambiguous = {...recoveryWindows.current,routed:[current.routed,pnf,duplicate]};
    expect(recoveryTimeline(ambiguous,pnf.reference)).toEqual([]);
    expect(recoveryTimeline(ambiguous,dp)).toEqual(recoveryTimeline(current,md));
    const foreign = {...ambiguous,routed:[current.routed,pnf,{...duplicate, tenant:'other'}]};
    expect(recoveryTimeline(foreign,pnf.reference)).toEqual(recoveryTimeline(pnfWindow,pnf.reference));
  });
  it('can show a supplied later manual link only with the same player and selected past disposition', () => {
    const manual = {...current.manual, relatedDeposit:pnf.reference};
    const crossPlayer = {...pnfWindow,manual};
    expect(recoveryTimeline(crossPlayer,pnf.reference)).toHaveLength(3);
    expect(recoveryTimeline(crossPlayer,md)).toHaveLength(4);
    const linked = {...pnfWindow,manual:{...manual,player:pnf.player}};
    expect(recoveryTimeline(linked,pnf.reference).map(row=>row.label)).toEqual(['assigned','submitted','notFoundDecision','drafted','held','pending','confirmed']);
    expect(recoveryTimeline(linked,pnf.reference)).toEqual(recoveryTimeline(linked,md));
  });
});

const down = recoveryWindows.downward.routed;
const up = recoveryWindows.upward.routed;
describe('confirmed routed support receipts', () => {
  it('separates the requested amount at assignment from the supplied amount on terminal confirmation', () => {
    for (const [record, amount, masked] of [[down,'500.00 ETB','DP-••••-42'],[up,'1,500.00 ETB','DP-••••-43']] as const) {
      const rows = recoveryTimeline(recoveryWindows.current, record.reference);
      expect(rows).toEqual([
        {label:'assigned', at:record.assignedAt, maskedReference:masked, requestedAmount:'1,000.00 ETB'},
        {label:'submitted', at:record.submittedAt, maskedReference:masked},
        {label:'routedConfirmation', at:record.receipt.at, maskedReference:masked, creditedAmount:amount, customization:record.receipt.customization},
      ]);
    }
    const exact = recoveryTimeline(recoveryWindows.current, 'DP-LOCAL-STAFF-EXACT-41');
    expect(exact[0].requestedAmount).toBe('225.50 ETB');
    expect(exact[2]).toMatchObject({creditedAmount:'225.50 ETB',customization:'NONE'});
  });
  it('accepts only an owned, ordered terminal receipt for the original request', () => {
    const receipts = [{state:'PROVIDER_CREDIT_PENDING'},{staff:'other'},{tenant:'other'},{reference:up.reference},{player:up.player},
      {observedAt:down.submittedAt},{revision:'past'},{currency:'USD'},{requested:'99.99'},{amount:'0.00'},
      {customization:'UPWARD'},{customization:'NONE'},{customization:'UNKNOWN'},
      {at:'2026-09-10T09:59:59.9999999Z'},{at:'2026-09-10T10:40:00.0000001Z'}];
    const badRows = [
      ...receipts.map(fields=>({...down,receipt:{...down.receipt,...fields}})),
      ...[{receipt:null},{submittedAt:undefined},{currency:'USD'},{requested:'900'},{closure:{}},{decision:{}},{deadline:down.assignedAt},
        {state:'PROVIDER_CREDIT_PENDING'},{state:'RECOVERY_PENDING'},{state:'FAILED_PROVIDER'}].map(fields=>({...down,...fields})),
    ];
    for (const row of badRows) expect(recoveryTimeline({...recoveryWindows.downward,routed:row} as RecoveryWindow,down.reference)).toEqual([]);
    expect(recoveryTimeline({...recoveryWindows.current,routed:[down,down,up]},down.reference)).toEqual([]);
    expect(recoveryTimeline({...recoveryWindows.current,routed:[down,down,up]},up.reference)).toHaveLength(3);
  });
  it('evaluates a one-cent adjustment exactly at the database decimal limit', () => {
    const row = {...down, requested:'9999999999999999.99',receipt:{...down.receipt, requested:'9999999999999999.99',amount:'9999999999999999.98'}};
    expect(recoveryTimeline({...recoveryWindows.downward,routed:row},row.reference)[2].creditedAmount).toBe('9,999,999,999,999,999.98 ETB');
    expect(recoveryTimeline({...recoveryWindows.downward,routed:{...row,receipt:{...row.receipt,customization:'UPWARD'}}},row.reference)).toEqual([]);
  });
  it('keeps confirmed routed and manual subjects independent even when a supplied relation names a confirmed deposit', () => {
    const view = {...recoveryWindows.downward, manual:{...current.manual, player:down.player, relatedDeposit:down.reference}};
    expect(recoveryTimeline(view,down.reference).map(entry=>entry.label)).toEqual(['assigned','submitted','routedConfirmation']);
    expect(recoveryTimeline(view,md).map(entry=>entry.label)).toEqual(['drafted','held','pending','confirmed']);
    expect(recoveryTimeline({...view,grants:['customized_deposits.view','customized_deposits.view_details']},down.reference)).toEqual([]);
  });
});
