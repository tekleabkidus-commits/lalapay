import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';

interface Subject {
  staff: string;
  revision: string;
  observedAt: string;
  tenant: string;
  player: string;
  reference: string;
}
export interface RecoveryWindow {
  realm: 'tenant' | 'saas';
  tenant: string;
  staff: string;
  revision: string;
  fresh: boolean;
  observedAt: string;
  grants: readonly string[];
  routed: Subject & {state: 'EXPIRED'; assignedAt: string; deadline: string; expiredAt: string};
  manual: Subject & {state: 'CONFIRMED'; relatedDeposit: string; reason: 'LATE_PAYMENT';
    draftedAt: string; heldAt: string; pendingAt: string; confirmedAt: string};
}

const tenant = 'tenant-demo', player = 'sample-player-51';
const at = (time: string) => `2026-09-10T${time}:00Z`;
const identity = {tenant, staff: 'staff-local-31', revision: 'support-recovery-1', observedAt: at('10:40')};
const observed: RecoveryWindow = {
  realm: 'tenant', ...identity, fresh: true,
  grants: ['support_lookup.view','manual_deposits.view','manual_deposits.view_related_transaction'],
  routed: {...identity, player, reference: 'DP-LOCAL-CLOSED-51', state: 'EXPIRED', assignedAt: at('09:59'),
    deadline: at('10:05'), expiredAt: at('10:15')},
  manual: {...identity, player, reference: 'MD-LOCAL-RECOVERY-81', state: 'CONFIRMED', relatedDeposit: 'DP-LOCAL-CLOSED-51',
    reason: 'LATE_PAYMENT', draftedAt: at('10:25'), heldAt: at('10:30'), pendingAt: at('10:30'), confirmedAt: at('10:35')},
};
export const recoveryWindows = {
  current: observed,
  restricted: {...observed, grants: ['support_lookup.view']},
  stale: {...observed, fresh: false},
  denied: {...observed, grants: []},
};

function ordered(times: readonly string[]): boolean {
  return times.every((time, index) => Boolean(tryFormatTimestamp(time, 'UTC'))
    && (index === 0 || compareUtcTimestamps(times[index - 1], time) <= 0));
}
function text(value: unknown): value is string {
  return typeof value === 'string' && value.trim().length > 0;
}
function sameObservation(subject: Subject, view: RecoveryWindow): boolean {
  return subject.tenant === view.tenant && subject.staff === view.staff && subject.revision === view.revision
    && subject.observedAt === view.observedAt;
}
export function canSearchRecovery(view: RecoveryWindow | null): view is RecoveryWindow {
  return view?.realm === 'tenant' && text(view.tenant) && text(view.staff) && text(view.revision) && view.fresh === true
    && Array.isArray(view.grants) && view.grants.every(text) && view.grants.includes('support_lookup.view') && Boolean(tryFormatTimestamp(view.observedAt, 'UTC'));
}
interface Entry {
  label: 'assigned' | 'deadline' | 'expired' | 'drafted' | 'held' | 'pending' | 'confirmed';
  at: string;
  maskedReference: string;
}

/** Only the supplied recovery association can add a second transaction to the routed timeline. */
export function recoveryTimeline(view: RecoveryWindow | null, query: string): Entry[] {
  if (!canSearchRecovery(view) || !text(query)) return [];
  const {routed, manual} = view;
  const reference = query.trim();
  if (!routed || !sameObservation(routed, view) || !text(routed.reference)) return [];
  const routedSuffix = /^DP-LOCAL-[A-Z0-9-]+-(\d{2})$/.exec(routed.reference)?.[1];
  if (!routedSuffix || !text(routed.player) || routed.state !== 'EXPIRED'
    || !ordered([routed.assignedAt, routed.deadline, routed.expiredAt, view.observedAt])) return [];
  const manualAccess = view.grants.includes('manual_deposits.view') && view.grants.includes('manual_deposits.view_related_transaction');
  const manualSuffix = manualAccess && manual && sameObservation(manual, view) && text(manual.reference)
    ? /^MD-LOCAL-[A-Z0-9-]+-(\d{2})$/.exec(manual.reference)?.[1] : undefined;
  const linked = manualSuffix && manual.relatedDeposit === routed.reference && manual.player === routed.player
    && manual.reason === 'LATE_PAYMENT' && manual.state === 'CONFIRMED'
    && ordered([routed.expiredAt, manual.draftedAt, manual.heldAt, manual.pendingAt, manual.confirmedAt, view.observedAt]);
  if (reference !== routed.reference && !(linked && reference === manual.reference)) return [];
  const dp = `DP-••••-${routedSuffix}`;
  const result: Entry[] = [
    {label: 'assigned', at: routed.assignedAt, maskedReference: dp},
    {label: 'deadline', at: routed.deadline, maskedReference: dp},
    {label: 'expired', at: routed.expiredAt, maskedReference: dp},
  ];
  if (linked) {
    const md = `MD-••••-${manualSuffix}`;
    result.push({label: 'drafted', at: manual.draftedAt, maskedReference: md},
      {label: 'held', at: manual.heldAt, maskedReference: md},
      {label: 'pending', at: manual.pendingAt, maskedReference: md},
      {label: 'confirmed', at: manual.confirmedAt, maskedReference: md});
  }
  return result;
}
