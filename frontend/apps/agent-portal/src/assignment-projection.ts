import {formatMoney, tryFormatTimestamp} from '@lalapay/shared-utils';
import type {AssignedWorkFixture, WorkRow} from './assignment-fixtures';

export const statusKeys = {
  AWAITING_PAYMENT:'awaitingState', PAYMENT_SUBMITTED:'submitted',
  AGENT_ASSIGNED:'assignedState', PROCESSING:'processingState', PAYOUT_CLAIMED:'claimedState', FROZEN_FOR_REVIEW:'frozenState',
} as const;

export function boundWindow(fixture: AssignedWorkFixture | null) {
  if (fixture?.scope !== 'bound' || typeof fixture.owner?.tenantId !== 'string' || !fixture.owner.tenantId.trim() ||
    typeof fixture.owner.agentId !== 'string' || !fixture.owner.agentId.trim() || typeof fixture.revision !== 'string' ||
    !fixture.revision.trim() || typeof fixture.fresh !== 'boolean' || !Array.isArray(fixture.rows)) return null;
  return tryFormatTimestamp(fixture.observedAt, 'UTC');
}

function admissible(row: WorkRow, owner: NonNullable<AssignedWorkFixture['owner']>) {
  if (!row || row.tenantId !== owner.tenantId || row.agentId !== owner.agentId ||
    !row.record || row.resourceId !== row.record.id || typeof row.resourceId !== 'string' || !row.resourceId.trim() ||
    typeof row.assignmentVersion !== 'string' || !row.assignmentVersion.trim() || (row.method !== 'bank' && row.method !== 'wallet') ||
    !Number.isSafeInteger(row.minutesAtObservation) || row.minutesAtObservation < 0 ||
    typeof row.record.fresh !== 'boolean' || row.record.currency !== 'ETB' || typeof row.record.reference !== 'string') return null;
  const deposit = row.kind === 'deposits';
  if (deposit && ((row.record.status !== 'AWAITING_PAYMENT' && row.record.status !== 'PAYMENT_SUBMITTED') ||
    row.method !== (row.record.method === undefined ? 'bank' : row.record.method) || typeof row.record.version !== 'string' || !row.record.version.trim() || !/^DP-LOCAL-[A-Z0-9-]+$/.test(row.record.reference))) return null;
  if (!deposit && (row.kind !== 'withdrawals' || row.method !== 'bank' || row.record.scope !== 'available' ||
    row.assignmentVersion !== row.record.assignmentVersion || typeof row.record.resourceVersion !== 'string' ||
    !row.record.resourceVersion.trim() || !/^WD-LOCAL-[A-Z0-9-]+$/.test(row.record.reference) ||
    !['AGENT_ASSIGNED','PROCESSING','PAYOUT_CLAIMED','FROZEN_FOR_REVIEW'].includes(row.record.status))) return null;
  const amount = deposit ? row.record.requested : row.record.amount;
  const mask = deposit ? row.record.maskedPlayer : row.record.maskedDestination;
  if (typeof amount !== 'string' || !/^(0|[1-9][0-9]{0,15})\.[0-9]{2}$/.test(amount) || amount === '0.00' ||
    typeof mask !== 'string' || !/^•••• [0-9]{4}$/.test(mask)) return null;
  const version = deposit ? row.record.version : row.record.resourceVersion;
  const key = JSON.stringify([row.kind,row.resourceId,row.record.reference,row.assignmentVersion,version,
    row.record.status,amount,mask,row.method,row.minutesAtObservation,row.record.fresh]);
  return {kind:row.kind, key, id:row.resourceId, reference:row.record.reference,
    status:row.record.status as keyof typeof statusKeys, amount:formatMoney(amount,row.record.currency),
    mask, fresh:row.record.fresh, method:row.method, minutes:row.minutesAtObservation};
}

export function assignedRows(fixture: AssignedWorkFixture) {
  if (!boundWindow(fixture) || !fixture.owner) return [];
  const rows = fixture.rows.flatMap(row => {
    const view = admissible(row, fixture.owner!);
    return view ? [view] : [];
  });
  // An ambiguous owned identity cannot select a unique detail in this supplied window.
  const ids = new Set<string>(), refs = new Set<string>(), duplicates = new Set<string>();
  for (const row of rows) {
    const id = JSON.stringify([row.kind,row.id]);
    if (ids.has(id)) duplicates.add(id);
    if (refs.has(row.reference)) duplicates.add(row.reference);
    ids.add(id); refs.add(row.reference);
  }
  return rows.filter(row => !duplicates.has(JSON.stringify([row.kind,row.id])) && !duplicates.has(row.reference));
}
