import {tryFormatTimestamp} from '@lalapay/shared-utils';

// Sample player-visible projections of final observations. The player view never accepts a raw destination or internal reason.
export type TerminalWithdrawal = {
  status: 'confirmed' | 'cancelled';
  observedAt: string;
  finality: 'payoutFinal' | 'releaseFinal' | null;
  destinationSuffix?: string;
  category?: 'destinationIssue' | 'operational' | 'generic' | 'playerCancelled' | 'providerCancelled';
};

export const terminalWithdrawals = {
  withdrawalConfirmed: {
    status: 'confirmed', observedAt: '2026-09-10T11:15:00Z', finality: 'payoutFinal', destinationSuffix: 'ECHO',
  },
  withdrawalCancelled: {
    status: 'cancelled', observedAt: '2026-09-10T11:18:00Z', finality: 'releaseFinal', category: 'destinationIssue',
  },
} as const satisfies Record<string, TerminalWithdrawal>;

// These are independent public examples. A pending or ambiguous hold cannot start routing.
export const holdPreviews = {
  withdrawalHoldPending: {status:'HOLD_PENDING', observedAt:'2026-09-10T11:00:00Z'},
  withdrawalHoldBalance: {status:'HOLD_FAILED', failureClass:'balance', observedAt:'2026-09-10T11:01:00Z'},
  withdrawalHoldProvider: {status:'HOLD_FAILED', failureClass:'provider', observedAt:'2026-09-10T11:01:00Z'},
} as const;

export function playerWithdrawalOutcome(projection: unknown) {
  const unavailable = {status: 'unavailable'} as const;
  if (!projection || typeof projection !== 'object') return unavailable;
  const value = projection as Record<string, unknown>;
  if (typeof value.observedAt !== 'string') return unavailable;
  const formattedTime = tryFormatTimestamp(value.observedAt, 'UTC');
  if (!formattedTime) return unavailable;
  const time = {observedAt: value.observedAt, formattedTime};
  if (value.status === 'HOLD_PENDING' || value.status === 'HOLD_FAILED') {
    if (value.finality !== undefined || value.destinationSuffix !== undefined || value.category !== undefined) return unavailable;
    if (value.status === 'HOLD_PENDING' && value.failureClass === undefined) return {status: 'holdPending', ...time} as const;
    if (value.status === 'HOLD_FAILED' && (value.failureClass === 'balance' || value.failureClass === 'provider')) {
      return {status: 'holdFailed', failureClass: value.failureClass, ...time} as const;
    }
    return unavailable;
  }
  if (value.status === 'findingAgent' || value.status === 'processing') {
    if (value.elapsedMinutes !== null && (typeof value.elapsedMinutes !== 'number'
      || !Number.isSafeInteger(value.elapsedMinutes) || value.elapsedMinutes < 0)) return unavailable;
    return {status: value.status, elapsedMinutes: value.elapsedMinutes, ...time} as const;
  }
  if (value.status === 'confirmed' && value.finality === 'payoutFinal' && value.category === undefined &&
    typeof value.destinationSuffix === 'string' && /^[A-Z0-9]{4}$/.test(value.destinationSuffix)) {
    return {status: 'confirmed', masked: '•••• ' + value.destinationSuffix, ...time} as const;
  }
  if (value.status === 'cancelled' && value.finality === 'releaseFinal' && value.destinationSuffix === undefined &&
    (value.category === 'destinationIssue' || value.category === 'operational' || value.category === 'generic' || value.category === 'playerCancelled' || value.category === 'providerCancelled')) {
    return {status: 'cancelled', category: value.category, ...time} as const;
  }
  return unavailable;
}
