import {compareUtcTimestamps, formatMoney, tryFormatTimestamp} from '@lalapay/shared-utils';

import {notFoundDeposit} from './staff-deposit-fixtures';
import {validDepositAmount} from './staff-deposit-projection';

interface Subject {
  staff: string;
  revision: string;
  observedAt: string;
  tenant: string;
  player: string;
  reference: string;
}
type Routed = Subject & {assignedAt: string; receipt?: never} & (
  {state: 'EXPIRED'; deadline: string; expiredAt: string; submittedAt?: never; decision?: never} |
  {state: 'PAYMENT_NOT_FOUND'; deadline?: never; expiredAt?: never; requested: string; currency: string; submittedAt: string;
    decision: Subject & {state: 'PAYMENT_NOT_FOUND'; at: string; paymentDeadline?: never}}
);
type Manual = Subject & {state: 'CONFIRMED'; relatedDeposit?: string; reason: 'LATE_PAYMENT';
  draftedAt: string; heldAt: string; pendingAt: string; confirmedAt: string};
export interface RecoveryWindow {
  realm: 'tenant' | 'saas';
  tenant: string;
  staff: string;
  revision: string;
  fresh: boolean;
  observedAt: string;
  grants: readonly string[];
  routed: Routed | readonly Routed[] | null;
  manual?: Manual | null;
}

const tenant = 'tenant-demo', player = 'sample-player-51';
const at = (time: string) => `2026-09-10T${time}:00Z`;
const identity = {tenant, staff: 'staff-local-31', revision: 'support-recovery-1', observedAt: at('10:40')};
const expired = {...identity, player, reference: 'DP-LOCAL-CLOSED-51', state: 'EXPIRED', assignedAt: at('09:59'),
  deadline: at('10:05'), expiredAt: at('10:15')} as const;
const decision = {...identity, player: 'sample-player-52', ...notFoundDeposit.closure};
const notFound = {...identity, player: decision.player, reference: notFoundDeposit.reference, state: notFoundDeposit.state,
  assignedAt: notFoundDeposit.assignedAt, submittedAt: notFoundDeposit.submittedAt, requested: notFoundDeposit.requested,
  currency: notFoundDeposit.currency, decision} satisfies Routed;
const observed = {
  realm: 'tenant', ...identity, fresh: true,
  grants: ['support_lookup.view'],
  routed: [expired, notFound],
  manual: {...identity, player, reference: 'MD-LOCAL-RECOVERY-81', state: 'CONFIRMED', relatedDeposit: 'DP-LOCAL-CLOSED-51',
    reason: 'LATE_PAYMENT', draftedAt: at('10:25'), heldAt: at('10:30'), pendingAt: at('10:30'), confirmedAt: at('10:35')},
} satisfies RecoveryWindow;
export const recoveryWindows = {
  current: observed,
  notFound: {...observed, routed: notFound, manual: null},
  restricted: {...observed, manual: {...observed.manual, relatedDeposit: undefined}},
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
  label: 'assigned' | 'deadline' | 'expired' | 'submitted' | 'notFoundDecision' | 'drafted' | 'held' | 'pending' | 'confirmed';
  at: string;
  maskedReference: string;
  requestedAmount?: string;
}

function routedHistory(row: Routed, view: RecoveryWindow): Entry[] {
  const suffix = text(row.reference) && /^DP-LOCAL-[A-Z0-9-]+-(\d{2})$/.exec(row.reference)?.[1];
  if (!suffix || !text(row.player) || row.receipt !== undefined) return [];
  const maskedReference = `DP-••••-${suffix}`;
  if (row.state === 'EXPIRED' && row.submittedAt === undefined && row.decision === undefined
    && ordered([row.assignedAt, row.deadline, row.expiredAt, view.observedAt])) return [
    {label: 'assigned', at: row.assignedAt, maskedReference}, {label: 'deadline', at: row.deadline, maskedReference},
    {label: 'expired', at: row.expiredAt, maskedReference},
  ];
  if (row.state !== 'PAYMENT_NOT_FOUND' || row.deadline !== undefined || row.expiredAt !== undefined) return [];
  const decision = row.decision;
  if (!decision || !sameObservation(decision, view) || decision.state !== row.state || decision.player !== row.player
    || decision.reference !== row.reference || decision.paymentDeadline !== undefined
    || !ordered([row.assignedAt, row.submittedAt, decision.at, view.observedAt])
    || row.currency !== 'ETB' || !validDepositAmount(row.requested)) return [];
  return [
    {label: 'assigned', at: row.assignedAt, maskedReference, requestedAmount: formatMoney(row.requested, row.currency)},
    {label: 'submitted', at: row.submittedAt, maskedReference}, {label: 'notFoundDecision', at: decision.at, maskedReference},
  ];
}

function manualHistory(row: Manual | null | undefined, view: RecoveryWindow): Entry[] {
  if (!row || !sameObservation(row, view) || !text(row.player) || !text(row.reference)
    || row.reason !== 'LATE_PAYMENT' || row.state !== 'CONFIRMED'
    || !ordered([row.draftedAt, row.heldAt, row.pendingAt, row.confirmedAt, view.observedAt])) return [];
  const suffix = /^MD-LOCAL-[A-Z0-9-]+-(\d{2})$/.exec(row.reference)?.[1];
  if (!suffix) return [];
  const maskedReference = `MD-••••-${suffix}`;
  return [{label: 'drafted', at: row.draftedAt, maskedReference}, {label: 'held', at: row.heldAt, maskedReference},
    {label: 'pending', at: row.pendingAt, maskedReference}, {label: 'confirmed', at: row.confirmedAt, maskedReference}];
}

/** Each masked subject stands alone. A second timeline requires an explicit matching recovery link. */
export function recoveryTimeline(view: RecoveryWindow | null, query: string): Entry[] {
  if (!canSearchRecovery(view) || !text(query)) return [];
  const reference = query.trim();
  const manual = view.manual;
  const manualRows = manualHistory(manual, view);
  const manualHit = manualRows.length > 0 && manual?.reference === reference;
  const target = manualHit ? manual.relatedDeposit : reference;
  const candidates: readonly Routed[] = Array.isArray(view.routed) ? view.routed : [view.routed];
  const matches = candidates.filter(row => row && sameObservation(row, view) && row.reference === target);
  const routed = matches.length === 1 ? matches[0] : undefined;
  const routedRows = routed ? routedHistory(routed, view) : [];
  const closure = routedRows.at(-1);
  if (routed && closure && manual && manualRows.length && manual.relatedDeposit === routed.reference
    && manual.player === routed.player && compareUtcTimestamps(closure.at, manual.draftedAt) <= 0) {
    return [...routedRows, ...manualRows];
  }
  return manualHit ? manualRows : routedRows;
}
