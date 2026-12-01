import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import {assignmentHistory, claimRecorder, claimReference, withdrawalSummary, type StaffWindow, type AssignmentEvent} from './staff-withdrawal-projection';
import {canSearchRecovery, recoveryTimeline, type Entry, type RecoveryWindow} from './recovery-timeline';

type Capture = Pick<StaffWindow, 'tenant' | 'staff' | 'realm' | 'revision' | 'observedAt' | 'fresh' | 'rows'>;
interface CaptureBinding {
  revision: string;
  observedAt: string;
  references: readonly string[];
  window: Capture;
}
export interface SupportWithdrawalSource {
  tenant: string;
  staff: string;
  revision: string;
  observedAt: string;
  captures: readonly CaptureBinding[];
}

/** Called only after the outer masked support grant and exact query have been checked. */
function withdrawalSupportHistory(view: RecoveryWindow, reference: string) {
  const source = view.withdrawals;
  if (!source || source.tenant !== view.tenant || source.staff !== view.staff || source.revision !== view.revision
    || source.observedAt !== view.observedAt || !Array.isArray(source.captures)) return null;
  const owned = source.captures.flatMap((binding: CaptureBinding) => {
    const capture = binding?.window;
    if (!capture || capture.realm !== 'tenant' || capture.tenant !== view.tenant || capture.staff !== view.staff
      || capture.fresh !== true || typeof capture.revision !== 'string' || !capture.revision.trim()
      || binding.revision !== capture.revision || binding.observedAt !== capture.observedAt
      || !Array.isArray(binding.references) || !binding.references.includes(reference) || !Array.isArray(capture.rows)
      || !tryFormatTimestamp(capture.observedAt, 'UTC')
      || compareUtcTimestamps(capture.observedAt, view.observedAt) > 0) return [];
    return capture.rows.filter(row => row?.tenant === view.tenant && row.reference === reference)
      .map(row => ({row, observedAt: capture.observedAt}));
  });
  if (owned.length !== 1) return null;
  const {row, observedAt} = owned[0];
  const summary = withdrawalSummary(row, observedAt);
  const history = assignmentHistory(row);
  if (!summary || !history) return null;
  const claimed = row.state === 'PAYOUT_CLAIMED';
  const recorder = claimRecorder(row, history);
  if ((claimed && !claimReference(row)) || (!claimed && row.claim !== undefined)
    || (claimed && row.claim?.resolvedByStaff !== undefined && !recorder)) return null;
  const suffix = /-(\d{2})$/.exec(reference)?.[1];
  const maskedReference = suffix ? `WD-••••-${suffix}` : 'WD-••••';
  const entries: Entry[] = history.map((event: AssignmentEvent, index) => {
    const previous = history[index - 1];
    let label: Entry['label'];
    switch (event.state) {
      case 'AGENT_ASSIGNED': label = previous && event.version > previous.version ? 'withdrawalReassigned' : 'withdrawalAssigned'; break;
      case 'PROCESSING': label = 'withdrawalProcessing'; break;
      case 'FROZEN_FOR_REVIEW': label = 'withdrawalFrozen'; break;
      case 'PAYOUT_CLAIMED': label = recorder === 'staff' ? 'staffPayoutClaim' : recorder === 'agent' ? 'agentPayoutClaim' : 'payoutClaim'; break;
    }
    return {label, at: event.at, maskedReference, ...(index === 0 && {withdrawalAmount: summary.amount})};
  });
  return {observedAt, entries};
}

/** Each receipt or assignment history retains the time of the observation that supplied it. */
export function supportHistory(view: RecoveryWindow | null, query: string) {
  if (!canSearchRecovery(view) || typeof query !== 'string' || !query.trim()) return null;
  const reference = query.trim();
  if (reference.startsWith('WD-')) return withdrawalSupportHistory(view, reference);
  const entries = recoveryTimeline(view, reference);
  return entries.length ? {observedAt: view.observedAt, entries} : null;
}
