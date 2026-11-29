import type {appCopy} from './app-copy';

type CopyKey = keyof typeof appCopy;
export type StatusObservation = {
  state: 'status';
  surface: 'deposit' | 'withdrawal';
  title: CopyKey;
  guidance?: CopyKey;
  observedAt: string;
  publicReference?: string;
  maskedDestination?: string;
  waitingSince?: string;
  fundsReturned?: true;
};

const observed = {state: 'status', observedAt: '2026-09-10T10:05:00Z'} as const;
const deposit = {...observed, surface: 'deposit', publicReference: 'DEP-EXAMPLE-001'} as const;
const withdrawal = {...observed, surface: 'withdrawal'} as const;
const waiting = {...withdrawal, waitingSince: '2026-09-10T10:02:00Z'} as const;
// Only completed cancellation projections carry a final release assurance.
const released = {...withdrawal, fundsReturned: true} as const;

export const statusPreviews = {
  paymentNotFound: {...deposit, title: 'paymentNotFoundTitle', guidance: 'paymentNotFoundGuidance'},
  paymentExpired: {...deposit, title: 'paymentExpiredTitle', guidance: 'paymentExpiredGuidance'},
  noAgent: {...observed, surface: 'deposit', title: 'noAgentTitle', guidance: 'noAgentGuidance'},
  withdrawalWaiting: {...waiting, title: 'withdrawalWaitingTitle'},
  withdrawalProcessing: {...waiting, title: 'withdrawalProcessingTitle'},
  withdrawalStartFailed: {...withdrawal, title: 'withdrawalStartFailedTitle', guidance: 'withdrawalStartFailedGuidance'},
  withdrawalPaid: {...withdrawal, title: 'withdrawalPaidTitle', maskedDestination: '•••• 4321'},
  withdrawalCancelPending: {...withdrawal, title: 'withdrawalCancelPendingTitle', guidance: 'withdrawalCancelPendingGuidance'},
  withdrawalCancelledByPlayer: {...released, title: 'withdrawalCancelledByPlayerTitle'},
  withdrawalCancelledByProvider: {...released, title: 'withdrawalCancelledByProviderTitle'},
  withdrawalDestinationIssue: {...released, title: 'withdrawalDestinationIssueTitle', guidance: 'withdrawalDestinationIssueGuidance'},
  withdrawalCancelled: {...released, title: 'withdrawalCancelledTitle'},
} satisfies Record<string, StatusObservation>;
