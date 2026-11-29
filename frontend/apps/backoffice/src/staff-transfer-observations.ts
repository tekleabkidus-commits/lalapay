import {compareUtcTimestamps} from '@lalapay/shared-utils';
import type {PostedTransfer,StaffTransferScope} from './staff-transfers';
import {unpostedPartiesMatch,type UnpostedTransfer} from './staff-unposted-transfer-projection';

export interface UnpostedHistory {
  scope:StaffTransferScope;observedAt:string;rows:UnpostedTransfer[];
}

// Previously observed intent facts constrain the posted receipt even when a new case read is unavailable.
export function agreesWithCase(previous:UnpostedTransfer,receipt:PostedTransfer) {
  return !['WITHDRAWN','REJECTED','SUPERSEDED'].includes(previous.status)
    && receipt.kind===previous.kind && receipt.original===previous.original && receipt.gross===previous.gross
    && unpostedPartiesMatch(previous,receipt)
    && (previous.approvalReference===null || (previous.policyVersion===receipt.policyVersion && previous.hierarchyVersion===receipt.hierarchyVersion))
    && compareUtcTimestamps(receipt.at,previous.at)>=0;
}

// A later read of the same window may extend a lifecycle or supply the immutable posted receipt.
export function continuesUnposted(prior:UnpostedHistory|null,next:UnpostedHistory,posted:PostedTransfer[]) {
  const receipts=new Map(posted.map(row=>[row.reference,row]));
  if (next.rows.some(row=>receipts.has(row.reference))) return false;
  if (!prior) return true;
  if (next.scope.revision<prior.scope.revision || compareUtcTimestamps(next.scope.asOf,prior.scope.asOf)<0
    || compareUtcTimestamps(next.observedAt,prior.observedAt)<0) return false;
  const cases=new Map(next.rows.map(row=>[row.reference,row]));
  const unchanged=next.scope.revision===prior.scope.revision;
  if (unchanged && next.rows.length!==prior.rows.length) return false;
  for (const previous of prior.rows) {
    const row=cases.get(previous.reference);
    if (!row) {
      const receipt=receipts.get(previous.reference);
      if (!receipt || unchanged || !agreesWithCase(previous,receipt)) return false;
      continue;
    }
    if (!unpostedPartiesMatch(previous,row)) return false;
    if (unchanged || ['WITHDRAWN','REJECTED','SUPERSEDED'].includes(previous.status)) {
      if (JSON.stringify(previous)!==JSON.stringify(row)) return false;
      continue;
    }
    if (row.kind!==previous.kind || row.original!==previous.original || row.gross!==previous.gross
      || row.reason!==previous.reason || row.evidenceReference!==previous.evidenceReference
      || (previous.approvalReference!==null && row.approvalReference!==previous.approvalReference)
      || (previous.hierarchyVersion!==null && previous.hierarchyVersion!==row.hierarchyVersion)
      || (previous.approvalReference!==null && previous.policyVersion!==row.policyVersion) || compareUtcTimestamps(row.at,previous.at)<0
      || !previous.history.every((event,index)=>JSON.stringify(event)===JSON.stringify(row.history[index]))) return false;
  }
  return true;
}
