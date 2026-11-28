import type { RecordRow, Realm } from './demo-engine';

export type Screen = {
  id: string;
  name: string;
  group: string;
  description: string;
  columns?: string[];
  rows?: RecordRow[];
  action?: string;
  locked?: string;
};

const row = (
  id: string,
  name: string,
  detail: string,
  status: string,
  value: string,
  note = '',
): RecordRow => ({ id, name, detail, status, value, note });

export const screens: Screen[] = [
  {
    id: 'overview',
    name: 'Overview',
    group: 'Workspace',
    description: 'A clear view of your payment operations.',
  },

  {
    id: 'deposits',
    name: 'Deposits',
    group: 'Payments',
    description: 'From player submission to confirmed wallet credit.',
  },

  {
    id: 'withdrawals',
    name: 'Withdrawals',
    group: 'Payments',
    description: 'Track held funds, agent payouts, and provider finality.',
  },

  {
    id: 'manual',
    name: 'Manual deposits',
    group: 'Payments',
    description: 'Record verified payments, including late-payment recoveries.',
  },

  {
    id: 'frozen',
    name: 'Frozen reviews',
    group: 'Payments',
    description: 'Evidence-led reviews with an independent second approver.',
  },

  {
    id: 'approvals',
    name: 'Approvals',
    group: 'Payments',
    description: 'Review the exact proposal submitted by another staff member.',
  },

  {
    id: 'reversals',
    name: 'Pending reversals',
    group: 'Payments',
    description:
      'Outstanding obligations stay separate from recovered and written-off amounts.',
    action: 'Add evidence',
    rows: [
      row(
        'RV-1042',
        'Samuel Abebe',
        'Original deposit DP-239902',
        'OUTSTANDING',
        'ETB 10,000.00',
        'Created 4 days ago · recovery pending',
      ),
      row(
        'RV-1038',
        'Meron Alemu',
        'Original deposit DP-239850',
        'POSTED',
        'ETB 2,500.00',
        'Recovered in full · ledger LE-8390',
      ),
    ],
  },

  {
    id: 'writeoffs',
    name: 'Debt write-offs',
    group: 'Payments',
    description:
      'Review full obligations, recovery efforts, evidence and loss-bearing policy.',
    locked:
      'New write-offs and recoveries require an explicitly approved policy. The sample policy is not configured. Writing off debt never adds float or restores agent access.',
    rows: [
      row(
        'WO-1004',
        'Samuel Abebe',
        'RV-1042 · full outstanding obligation',
        'OPEN',
        'ETB 10,000.00',
        'Loss bearer: not approved · evidence review pending',
      ),
    ],
  },

  {
    id: 'provider-reversals',
    name: 'Provider reversal cases',
    group: 'Payments',
    description:
      'Compare reversal events with original credits before an evidence-backed verdict.',
    action: 'Add case note',
    rows: [
      row(
        'PR-043',
        'Duplicate provider event',
        'DP-239871 · provider event PE-449',
        'IN_REVIEW',
        'ETB 2,000.00',
        'No direct ledger mutation · recredit requires dual approval',
      ),
    ],
  },

  {
    id: 'agents',
    name: 'Agents',
    group: 'Network',
    description: 'People, presence and available float across your network.',
  },

  {
    id: 'accounts',
    name: 'Payment accounts',
    group: 'Network',
    description:
      'Approved account versions remain attached to their original payment assignments.',
    action: 'Add account',
    rows: [
      row(
        'AC-1001',
        'Hana Tesfaye',
        'Telebirr · ••••••5678',
        'APPROVED',
        'Ceiling ETB 50,000',
      ),
      row(
        'AC-1002',
        'Hana Tesfaye',
        'CBE Birr · •••••••••6789',
        'APPROVED',
        'Ceiling ETB 100,000',
      ),
      row(
        'AC-1003',
        'Dawit Bekele',
        'M-Pesa · ••••••8877',
        'PENDING',
        'Review due in 35 min',
      ),
    ],
  },

  {
    id: 'hierarchy',
    name: 'Hierarchy',
    group: 'Network',
    description:
      'Direct parent–child relationships define transfer eligibility.',
    rows: [
      row(
        'AG-H1',
        'Hana Tesfaye',
        'Parent agent · Addis Ababa',
        'ACTIVE',
        '2 direct children',
      ),
      row(
        'AG-H2',
        'Dawit Bekele',
        'Child of Hana Tesfaye',
        'ACTIVE',
        'Level 1',
      ),
      row('AG-H3', 'Meron Alemu', 'Child of Hana Tesfaye', 'ACTIVE', 'Level 1'),
    ],
  },

  {
    id: 'float',
    name: 'Float & ledger',
    group: 'Network',
    description: 'Every balance movement, reservation and confirmation hold.',
  },

  {
    id: 'funding',
    name: 'Funding requests',
    group: 'Network',
    description:
      'Request a top-up or cash-out; balances change only after execution.',
  },

  {
    id: 'transfers',
    name: 'Float transfers',
    group: 'Network',
    description:
      'Move float between a parent and a direct child with balanced ledger entries.',
  },

  {
    id: 'reports',
    name: 'Reports & statements',
    group: 'Insights',
    description:
      'Currency, source, amount basis and date basis stay visible on every report.',
  },

  {
    id: 'risk',
    name: 'Fraud & risk',
    group: 'Insights',
    description: 'Review signals and document evidence before a decision.',
    action: 'Review signal',
    rows: [
      row(
        'RS-029',
        'Reference reuse',
        'Player PL-1008 · 2 attempts',
        'HIGH',
        'Duplicate reference',
      ),
      row(
        'RS-025',
        'Repeated redirects',
        'Agent Samuel Abebe',
        'IN_REVIEW',
        '3 signals / 24h',
      ),
      row(
        'RS-021',
        'Account token reuse',
        '2 account versions',
        'DISMISSED',
        'Evidence verified',
      ),
    ],
  },

  {
    id: 'support',
    name: 'Support lookup',
    group: 'Insights',
    description: 'Find any payment reference and follow its complete timeline.',
  },

  {
    id: 'audit',
    name: 'Audit trail',
    group: 'Insights',
    description: 'A chronological record of actions in this demo workspace.',
  },

  {
    id: 'performance',
    name: 'Performance & ranking',
    group: 'Insights',
    description:
      'Completion, response time and ranking for the selected sample period.',
  },

  {
    id: 'reasons',
    name: 'Withdrawal reasons',
    group: 'Configuration',
    description: 'The outcome is visible before an agent reports an issue.',
    action: 'Edit reason text',
    rows: [
      row(
        'NAME_MISMATCH',
        'Account holder mismatch',
        'Player issue · protected',
        'LOCKED',
        'CANCEL',
      ),
      row(
        'INVALID_ACCOUNT',
        'Invalid account number',
        'Player issue · protected',
        'LOCKED',
        'CANCEL',
      ),
      row(
        'ACCOUNT_NOT_FOUND',
        'Account not found',
        'Player issue · protected',
        'LOCKED',
        'CANCEL',
      ),
      row(
        'AGENT_UNABLE',
        'Unable to pay right now',
        'Agent issue · configurable',
        'ACTIVE',
        'REDIRECT',
      ),
    ],
  },

  {
    id: 'routing',
    name: 'Routing policy',
    group: 'Configuration',
    description:
      'Eligibility, caps and weights determine assignment; changes affect new work.',
    action: 'Save policy',
    rows: [
      row(
        'RT-1',
        'Ranking weight',
        'Version 4 · weighted routing',
        'ACTIVE',
        '60%',
      ),
      row(
        'RT-2',
        'Workload weight',
        'Max 5 open assignments per agent',
        'ACTIVE',
        '25%',
      ),
      row('RT-3', 'Response-time weight', 'Recent 7 days', 'ACTIVE', '15%'),
      row(
        'RT-4',
        'Maximum redirects',
        'Prior assignees always excluded',
        'ACTIVE',
        '2',
      ),
    ],
  },

  {
    id: 'presence',
    name: 'Presence',
    group: 'Configuration',
    description:
      'Busy agents stop receiving new assignments; existing work continues.',
    action: 'Save presence policy',
    rows: [
      row(
        'PS-1',
        'Heartbeat timeout',
        'An agent becomes offline after inactivity',
        'ACTIVE',
        '90 seconds',
      ),
      row(
        'PS-2',
        'Busy cooldown',
        'Prevent rapid presence toggling',
        'ACTIVE',
        '30 seconds',
      ),
    ],
  },

  {
    id: 'ranking',
    name: 'Ranking policy',
    group: 'Configuration',
    description: 'Versioned scoring and transparent, time-bounded overrides.',
    action: 'Run ranking',
    rows: [
      row(
        'RK-17',
        'Latest scoring run',
        '4 eligible agents · 7-day window',
        'COMPLETED',
        'Today 09:00',
      ),
      row(
        'RK-16',
        'Previous scoring run',
        '4 eligible agents · 7-day window',
        'COMPLETED',
        'Yesterday 09:00',
      ),
    ],
  },

  {
    id: 'methods',
    name: 'Payment methods',
    group: 'Configuration',
    description:
      'Tenant method adoption and limits. Master method codes are platform-owned.',
    action: 'Update method',
    rows: [
      row(
        'TELEBIRR',
        'Telebirr',
        'Mobile money · deposit / withdrawal',
        'ENABLED',
        'ETB 100–50,000',
      ),
      row(
        'CBE_BIRR',
        'CBE Birr',
        'Banking · deposit / withdrawal',
        'ENABLED',
        'ETB 100–100,000',
      ),
      row(
        'MPESA',
        'M-Pesa',
        'Mobile money · deposit / withdrawal',
        'ENABLED',
        'ETB 100–50,000',
      ),
      row(
        'BANK_TRANSFER',
        'Bank transfer',
        'Banking · deposit / withdrawal',
        'MAINTENANCE',
        'ETB 500–100,000',
      ),
    ],
  },

  {
    id: 'notifications',
    name: 'Notifications',
    group: 'Configuration',
    description: 'Operational events and delivery preferences.',
  },

  {
    id: 'telegram',
    name: 'Telegram',
    group: 'Configuration',
    description: 'Connect a sample Telegram identity for agent notifications.',
  },

  {
    id: 'branding',
    name: 'Branding',
    group: 'Configuration',
    description:
      'Tenant identity displayed across your agent portal and checkout.',
    action: 'Save branding',
    rows: [
      row(
        'BR-1',
        'Abay Gaming',
        'Display name across tenant surfaces',
        'ACTIVE',
        'Emerald / white',
      ),
      row(
        'BR-2',
        'Help center',
        'Player support label',
        'ACTIVE',
        'Contact payment support',
      ),
    ],
  },

  {
    id: 'settings',
    name: 'Settings & features',
    group: 'Configuration',
    description:
      'Control demo features. In-flight payments continue when a feature is disabled.',
  },

  {
    id: 'users',
    name: 'Users & roles',
    group: 'Administration',
    description:
      'Role assignments, access boundaries and independent approval identities.',
    action: 'Add sample user',
    rows: [
      row(
        'US-1',
        'Sara Mekonnen',
        'Operations manager · maker',
        'ACTIVE',
        'MFA enrolled',
      ),
      row(
        'US-2',
        'Dawit Bekele',
        'Finance reviewer · checker',
        'ACTIVE',
        'MFA enrolled',
      ),
      row(
        'US-3',
        'Liya Getachew',
        'Support analyst · read only',
        'ACTIVE',
        'MFA enrolled',
      ),
    ],
  },

  {
    id: 'permissions',
    name: 'Permissions',
    group: 'Administration',
    description: 'Tenant grants cannot exceed platform boundaries.',
    locked:
      'Platform-owned permissions are outside this tenant grant boundary.',
    rows: [
      row(
        'PM-1',
        'deposits.resolve_on_behalf_confirm',
        'Operations manager + finance reviewer',
        'GRANTED',
        'Dual approval',
      ),
      row(
        'PM-2',
        'withdrawals.resolve_frozen_paid',
        'Operations manager + finance reviewer',
        'GRANTED',
        'Evidence + MFA',
      ),
      row(
        'PM-3',
        'saas.iframe.configure',
        'Platform administrators only',
        'LOCKED',
        'Not granted to tenant',
      ),
    ],
  },

  {
    id: 'emergency',
    name: 'Emergency controls',
    group: 'Administration',
    description:
      'Pause new payment creation while preserving safe resolution of existing work.',
  },

  {
    id: 'health',
    name: 'System health',
    group: 'Administration',
    description:
      'Provider, queue and delivery status across the sample environment.',
  },

  {
    id: 'profile',
    name: 'Profile & security',
    group: 'Administration',
    description: 'Demo identity, MFA status and active sessions.',
    action: 'Revoke session',
    rows: [
      row(
        'SE-1',
        'Current browser',
        'Addis Ababa · this device',
        'ACTIVE',
        'Just now',
      ),
      row(
        'SE-2',
        'Android device',
        'Addis Ababa · sample session',
        'ACTIVE',
        '2 hours ago',
      ),
    ],
  },

  {
    id: 'tenants',
    name: 'Tenants',
    group: 'Platform',
    description: 'Onboard, inspect and govern tenant workspaces.',
    action: 'Onboard tenant',
    rows: [
      row(
        'TN-001',
        'Abay Gaming',
        'Ethiopia · ETB · Africa/Addis_Ababa',
        'ACTIVE',
        '12 agents',
      ),
      row(
        'TN-002',
        'Blue Nile Play',
        'Ethiopia · ETB · Africa/Addis_Ababa',
        'ACTIVE',
        '8 agents',
      ),
      row(
        'TN-003',
        'Rift Valley Games',
        'Ethiopia · ETB · Africa/Addis_Ababa',
        'ONBOARDING',
        '0 agents',
      ),
    ],
  },

  {
    id: 'api-credentials',
    name: 'API credentials',
    group: 'Configuration',
    description:
      'Generate sandbox API keys, rotate signing secrets, and test your integration.',
  },
  {
    id: 'integrations',
    name: 'Providers & integrations',
    group: 'Platform',
    description: 'Capability declarations must match certification evidence.',
    locked:
      'Paydrom is uncertified and disabled. This demo uses a fictional provider simulator only.',
    rows: [
      row(
        'INT-1',
        'Lalapay Demo Provider',
        'Sandbox · all operations simulated locally',
        'HEALTHY',
        'Certified fixture',
      ),
      row(
        'INT-2',
        'Paydrom',
        'Production adapter · no certification evidence',
        'DISABLED',
        'Fail-closed',
      ),
    ],
  },

  {
    id: 'iframe',
    name: 'Checkout configuration',
    group: 'Platform',
    description:
      'Platform-owned origins, session expiry and exposed checkout methods.',
    action: 'Save technical config',
    rows: [
      row(
        'IF-1',
        'Abay Gaming origins',
        'https://demo.abay.example',
        'ACTIVE',
        'Version 3',
      ),
      row(
        'IF-2',
        'Session expiry',
        'Read-only expiry after session timeout',
        'ACTIVE',
        '15 minutes',
      ),
      row(
        'IF-3',
        'Exposed methods',
        'Telebirr · CBE Birr · M-Pesa',
        'ACTIVE',
        '3 methods',
      ),
    ],
  },

  {
    id: 'boundaries',
    name: 'Feature boundaries',
    group: 'Platform',
    description:
      'Set platform availability while preserving the tenant’s own setting.',
    action: 'Update boundary',
    rows: [
      row(
        'FB-1',
        'Customized deposits',
        'Tenant setting: ON',
        'ALLOWED',
        'Effective ON',
      ),
      row(
        'FB-2',
        'Manual deposits',
        'Tenant setting: ON',
        'ALLOWED',
        'Effective ON',
      ),
      row(
        'FB-3',
        'Debt write-offs',
        'Tenant setting: OFF',
        'EXCISED',
        'Effective OFF',
      ),
    ],
  },

  {
    id: 'protected',
    name: 'Protected reasons',
    group: 'Platform',
    description:
      'Eight protected reasons. System-only reasons never appear in the agent picker.',
    locked:
      'Protected action outcomes are immutable. Label edits are versioned.',
    rows: [
      'NAME_MISMATCH',
      'INVALID_ACCOUNT',
      'ACCOUNT_NOT_FOUND',
      'ROUTING_EXHAUSTED',
      'AGENT_UNAVAILABLE_SYSTEM',
      'HOLD_HORIZON_SYSTEM',
      'PLAYER_CANCELLED_SYSTEM',
      'PROVIDER_HOLD_REVOKED_SYSTEM',
    ].map((r, i) =>
      row(
        r,
        r.replaceAll('_', ' '),
        i < 3 ? 'Agent selectable' : 'System / player only',
        'LOCKED',
        r === 'AGENT_UNAVAILABLE_SYSTEM' ? 'REDIRECT' : 'CANCEL',
      ),
    ),
  },

  {
    id: 'commercial',
    name: 'Commercial performance',
    group: 'Platform',
    description:
      'Billing, receipts and recurring contracts are separate from payment volume.',
  },

  {
    id: 'impersonation',
    name: 'Impersonation',
    group: 'Platform',
    description:
      'Enter an explicit, reasoned sample tenant session with a persistent banner.',
  },

  {
    id: 'guide',
    name: 'Demo studio',
    group: 'Explore',
    description:
      'Run complete journeys, explore edge cases, and reset the sample workspace.',
  },

  {
    id: 'checkout',
    name: 'Player checkout',
    group: 'Explore',
    description:
      'A complete player payment experience, connected to the agent queues.',
  },
];

export const menus: Record<Realm, string[]> = {
  backoffice: [
    'overview',
    'deposits',
    'withdrawals',
    'manual',
    'frozen',
    'approvals',
    'agents',
    'accounts',
    'float',
    'funding',
    'transfers',
    'reports',
    'risk',
    'support',
    'audit',
    'reversals',
    'writeoffs',
    'provider-reversals',
    'hierarchy',
    'reasons',
    'routing',
    'presence',
    'ranking',
    'methods',
    'notifications',
    'api-credentials',
    'telegram',
    'branding',
    'settings',
    'users',
    'permissions',
    'emergency',
    'health',
    'guide',
  ],
  agent: [
    'overview',
    'deposits',
    'withdrawals',
    'manual',
    'accounts',
    'float',
    'funding',
    'transfers',
    'reports',
    'performance',
    'presence',
    'telegram',
    'notifications',
    'profile',
    'support',
    'health',
    'guide',
  ],
  player: ['checkout', 'guide'],
  platform: [
    'overview',
    'tenants',
    'commercial',
    'methods',
    'integrations',
    'iframe',
    'protected',
    'boundaries',
    'risk',
    'impersonation',
    'users',
    'health',
    'emergency',
    'audit',
    'guide',
  ],
};

export const scenarios = [
  [
    'deposit',
    'Standard deposit',
    'Create → pay → agent confirms → wallet credited.',
  ],
  [
    'custom-down',
    'Receive a different amount',
    'Confirm ETB 1,800 against a requested ETB 2,000.',
  ],
  [
    'custom-up',
    'Higher received amount',
    'Confirm ETB 2,500; check the extra float required.',
  ],
  [
    'insufficient',
    'Insufficient float',
    'Try a higher amount without enough available float.',
  ],
  [
    'duplicate',
    'Duplicate reference',
    'Try FT260906301, then correct it to continue.',
  ],
  [
    'expiry',
    'Expired payment window',
    'Expire an unsubmitted deposit and recover it manually.',
  ],
  [
    'pnf',
    'Payment not found',
    'Agent reports a missing payment with a reason.',
  ],
  [
    'no-agent',
    'No agents available',
    'Routing fails without reserving agent float.',
  ],
  [
    'provider-delay',
    'Provider confirmation delayed',
    'Keep money held until the provider confirms.',
  ],
  [
    'withdrawal',
    'Standard withdrawal',
    'Create → hold → start processing → payout → finality.',
  ],
  [
    'player-cancel',
    'Player cancels',
    'Cancel before processing and release the player hold.',
  ],
  [
    'invalid-account',
    'Invalid account',
    'Report an account issue and safely cancel unpaid work.',
  ],
  [
    'redirect',
    'Redirect & exhaustion',
    'Reassign to an eligible agent; exclude prior assignees.',
  ],
  [
    'payout-duplicate',
    'Duplicate payout reference',
    'Reject a previously used payout transaction ID.',
  ],
  [
    'hold-failure',
    'Provider hold fails',
    'No agent is assigned and the player balance stays intact.',
  ],
  [
    'recovery',
    'Withdrawal recovery',
    'Payout made; provider response pending; no early float credit.',
  ],
  [
    'frozen-paid',
    'Frozen → verified paid',
    'Evidence, demo MFA and independent approval.',
  ],
  [
    'frozen-redirect',
    'Frozen → unpaid redirect',
    'Independent evidence review before reassignment.',
  ],
  [
    'frozen-cancel',
    'Frozen → unpaid cancel',
    'Independent evidence review before provider release.',
  ],
  [
    'on-behalf',
    'Resolve on behalf',
    'Staff verify an unavailable agent’s submitted deposit.',
  ],
  [
    'manual',
    'Manual recovery deposit',
    'Identify player, verify payment, review and enter demo MFA.',
  ],
  [
    'funding',
    'Funding request',
    'Submit → finance review → approval → execute.',
  ],
  [
    'transfer',
    'Parent–child transfer',
    'Preview and confirm a balanced internal float movement.',
  ],
];
