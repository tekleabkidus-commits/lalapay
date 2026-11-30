// App-owned synthetic player projections. They are neither wire DTOs nor instructions to move money.
export type DepositPreview =
  | {status: 'submitted'; observedAt: string; submittedAt: string}
  | {status: 'confirming'; observedAt: string}
  | {status: 'paymentNotFound' | 'paymentWindowExpired'; observedAt: string; publicReference?: string}
  | {status: 'confirmed'; observedAt: string; requested: string | null; credited: string | null; currency: string; method: string};

const confirmed = {
  status: 'confirmed', observedAt: '2026-09-10T10:05:00Z', requested: '1000.00',
  currency: 'ETB', method: 'Example bank transfer',
} as const;

export const instructionsPublicReference = 'DP-LOCAL-CLOSED-51';

export const depositPreviews = {
  submitted: {status: 'submitted', submittedAt: '2026-09-10T10:00:00Z', observedAt: '2026-09-10T10:02:00Z'},
  confirming: {status: 'confirming', observedAt: '2026-09-10T10:04:00Z'},
  confirmedExact: {...confirmed, credited: '1000.00'},
  confirmedDownward: {...confirmed, credited: '500.00'},
  confirmedUpward: {...confirmed, credited: '1500.00'},
  missingObservation: {...confirmed, credited: '1000.00', observedAt: ''},
  missingReceipt: {...confirmed, credited: null},
  paymentNotFound: {status: 'paymentNotFound', publicReference:'DP-LOCAL-CLOSED-52', observedAt: '2026-09-10T10:06:00Z'},
  paymentWindowExpired: {status: 'paymentWindowExpired', publicReference:instructionsPublicReference, observedAt: '2026-09-10T10:15:00Z'},
} as const satisfies Record<string, DepositPreview>;
