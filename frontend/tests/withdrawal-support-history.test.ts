import {describe, expect, it} from 'vitest';
import {supportHistory} from '../apps/backoffice/src/support-history';
import {recoveryWindows} from '../apps/backoffice/src/recovery-timeline';

const view = recoveryWindows.current;
const source = view.withdrawals;
const [current, staffClaim] = source.captures;
const [assigned, processing, frozen, claimed] = current.window.rows;
const staffRow = staffClaim.window.rows[0];
const at = (value: string) => '2026-09-10T' + value + ':00Z';
const withCaptures = (...captures: typeof source.captures[number][]) => ({...view, withdrawals: {...source, captures}});

describe('exact masked withdrawal support history', () => {
  it.each([
    [assigned, '875.00 ETB', 'WD-••••-31', ['withdrawalAssigned','withdrawalReassigned'], ['08:32','08:53']],
    [processing, '2,500.00 ETB', 'WD-••••', ['withdrawalAssigned','withdrawalProcessing'], ['08:54','08:56']],
    [frozen, '2,500.00 ETB', 'WD-••••-20', ['withdrawalAssigned','withdrawalProcessing','withdrawalFrozen'], ['06:45','06:50','07:00']],
    [claimed, '590.50 ETB', 'WD-••••-33', ['withdrawalAssigned','withdrawalProcessing','agentPayoutClaim'], ['08:16','08:21','08:38']],
    [staffRow, '842.00 ETB', 'WD-••••-34', ['withdrawalAssigned','withdrawalProcessing','withdrawalFrozen','staffPayoutClaim'], ['07:10','07:13','07:28','08:55']],
  ] as const)('keeps the original capture time and only masked fields for %s', (row, amount, mask, labels, times) => {
    const result = supportHistory(view, ' ' + row.reference + ' ');
    expect(result).toEqual({observedAt:at('09:00'), entries:labels.map((label, i) => ({
      label, at:at(times[i]), maskedReference:mask, ...(i === 0 && {withdrawalAmount:amount}),
    }))});
  });

  it('requires exact reference, fresh tenant support scope and the bound outer snapshot', () => {
    for (const query of ['WD-••••-33','WD-LOCAL-CLAIMED','wd-local-claimed-33',claimed.claim!.payoutReference,assigned.maskedDestination]) {
      expect(supportHistory(view, query)).toBeNull();
    }
    for (const denied of [null, {...view, grants:['withdrawals.view']}, {...view, fresh:false},
      {...view, realm:'saas' as const}, {...view, tenant:'foreign'}, {...view, staff:'foreign'},
      {...view, revision:'refreshed'}, {...view, observedAt:at('11:00')}, {...view, withdrawals:undefined}]) {
      expect(supportHistory(denied, claimed.reference)).toBeNull();
    }
  });

  it('drops an invalid capture without losing a separately bound authorized subject', () => {
    for (const window of [{...current.window, revision:staffClaim.window.revision}, {...current.window, observedAt:at('09:05')},
      {...current.window, fresh:false}, {...current.window, tenant:'foreign'}, {...current.window, staff:'foreign'},
      {...current.window, rows:[{...claimed, tenant:'foreign'}]}, {...current.window, rows:[claimed, claimed]}]) {
      const captured = withCaptures({...current, window}, staffClaim);
      expect(supportHistory(captured, claimed.reference)).toBeNull();
      expect(supportHistory(captured, staffRow.reference)?.entries.at(-1)?.label).toBe('staffPayoutClaim');
    }
    const transplanted = withCaptures({...current, window:{...current.window, rows:[staffRow]}});
    expect(supportHistory(transplanted, staffRow.reference)).toBeNull();
    expect(supportHistory(withCaptures(current, current), claimed.reference)).toBeNull();
  });

  it('checks event ownership and claim attribution without inferring settlement or an actor', () => {
    for (const row of [{...claimed, events:[{...claimed.events[0],reference:frozen.reference}, ...claimed.events.slice(1)]},
      {...claimed, events:[...claimed.events].reverse()}, {...claimed, claim:{...claimed.claim!, version:2}},
      {...claimed, claim:{...claimed.claim!, resolvedByStaff:true}}, {...claimed, claim:undefined},
      {...processing, claim:claimed.claim}]) {
      const captured = withCaptures({...current, window:{...current.window, rows:[row]}});
      expect(supportHistory(captured, row.reference)).toBeNull();
    }
    const unattributed = {...claimed, claim:{...claimed.claim!, resolvedByStaff:undefined}};
    const captured = withCaptures({...current, window:{...current.window, rows:[unattributed]}});
    expect(supportHistory(captured, claimed.reference)?.entries.at(-1)?.label).toBe('payoutClaim');
  });
});
