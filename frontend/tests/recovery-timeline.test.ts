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
