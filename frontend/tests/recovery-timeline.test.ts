import React from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {App} from '../apps/backoffice/src/App';
import {describe, expect, it} from 'vitest';
import {recoveryTimeline, recoveryWindows, type RecoveryWindow} from '../apps/backoffice/src/recovery-timeline';

const current = recoveryWindows.current;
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
