export type Realm = 'backoffice' | 'agent' | 'player' | 'platform';

export type Kind = 'deposit' | 'withdrawal' | 'manual';

export type Status =
  | 'AWAITING_PAYMENT'
  | 'PAYMENT_SUBMITTED'
  | 'CONFIRMING'
  | 'CONFIRMED'
  | 'EXPIRED'
  | 'PAYMENT_NOT_FOUND'
  | 'NO_AGENT'
  | 'HOLD_PENDING'
  | 'HOLD_FAILED'
  | 'AGENT_ASSIGNED'
  | 'PROCESSING'
  | 'PAYOUT_CLAIMED'
  | 'RECOVERY_PENDING'
  | 'FROZEN_FOR_REVIEW'
  | 'CANCEL_PENDING'
  | 'CANCELLED'
  | 'FAILED_PROVIDER';

export type Event = { time: string; text: string; actor: string };

export type SupportNote = {
  id: string;
  paymentId: string;
  text: string;
  actor: string;
  created: string;
};

export type Payment = {
  id: string;
  kind: Kind;
  amount: number;
  credited?: number;
  status: Status;
  method: string;
  agent: string;
  player: string;
  playerPhone?: string;
  name: string;
  destination: string;
  account: string;
  externalRef?: string;
  providerRef?: string;
  payoutRef?: string;
  proof?: string;
  reason?: string;
  related?: string;
  created: string;
  expires: number;
  version: number;
  priorAgents: string[];
  timeline: Event[];
};

export type Agent = {
  id: string;
  name: string;
  initials: string;
  location: string;
  balance: number;
  status: string;
  presence: boolean;
  rank: number;
};

export type Approval = {
  id: string;
  payment: string;
  action: string;
  maker: string;
  version: number;
  amount?: number;
  reference?: string;
  evidence: string;
  status: string;
};

export type Ledger = {
  id: string;
  agent: string;
  type: string;
  amount: number;
  balance: number;
  ref: string;
  time: string;
};

export type RecordRow = {
  id: string;
  name: string;
  detail: string;
  status: string;
  value: string;
  note?: string;
  [key: string]: string | undefined;
};

export type DemoState = {
  schema: 3;
  payments: Payment[];
  agents: Agent[];
  approvals: Approval[];
  ledger: Ledger[];
  audit: Event[];
  supportNotes?: SupportNote[];
  wallet: number;
  records: Record<string, RecordRow[]>;
  settings: Record<string, string | boolean>;
  lastPayment: string;
  counter: number;
};

export const methods = [
  {
    name: 'Telebirr',
    code: 'TB',
    color: '#6cad30',
    min: 10000,
    max: 5000000,
    account: '0912345678',
  },
  {
    name: 'CBE Birr',
    code: 'CB',
    color: '#78267b',
    min: 10000,
    max: 10000000,
    account: '1000123456789',
  },
  {
    name: 'M-Pesa',
    code: 'MP',
    color: '#df252f',
    min: 10000,
    max: 5000000,
    account: '0712345678',
  },
  {
    name: 'Bank transfer',
    code: 'BT',
    color: '#2e5bbe',
    min: 50000,
    max: 10000000,
    account: '1000987654321',
  },
];

export const money = (n: number) =>
  new Intl.NumberFormat('en-US', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(n / 100);

export const birr = (n: number) => `ETB ${money(n)}`;

export const title = (s: string) =>
  s
    .toLowerCase()
    .split('_')
    .map((w) => w[0]?.toUpperCase() + w.slice(1))
    .join(' ');

export function cents(s: string) {
  if (!/^\d+(\.\d{1,2})?$/.test(s.trim()))
    throw Error('Enter a positive amount with up to two decimal places.');
  const n = Math.round(Number(s) * 100);
  if (!Number.isSafeInteger(n) || n <= 0)
    throw Error('The amount must be greater than zero.');
  return n;
}

export function available(s: DemoState, id: string) {
  const a = s.agents.find((a) => a.id === id)!;
  const p = s.payments.filter((p) => p.agent === id && p.kind !== 'withdrawal');
  const reserved = p
    .filter((p) => ['AWAITING_PAYMENT', 'PAYMENT_SUBMITTED'].includes(p.status))
    .reduce((n, p) => n + p.amount, 0);
  const locked = p
    .filter((p) => ['CONFIRMING', 'RECOVERY_PENDING'].includes(p.status))
    .reduce((n, p) => n + (p.credited ?? p.amount), 0);
  return {
    balance: a.balance,
    reserved,
    locked,
    available: a.balance - reserved - locked,
  };
}

export const terminal = (p: Payment) =>
  [
    'CONFIRMED',
    'CANCELLED',
    'EXPIRED',
    'PAYMENT_NOT_FOUND',
    'NO_AGENT',
    'HOLD_FAILED',
    'FAILED_PROVIDER',
  ].includes(p.status);

export const held = (s: DemoState) =>
  s.payments
    .filter(
      (p) =>
        p.kind === 'withdrawal' &&
        ![
          'HOLD_PENDING',
          'HOLD_FAILED',
          'NO_AGENT',
          'CANCELLED',
          'CONFIRMED',
        ].includes(p.status),
    )
    .reduce((n, p) => n + p.amount, 0);

const now = () => new Date().toISOString();

export function seed(): DemoState {
  const agents = [
    {
      id: 'a1',
      name: 'Hana Tesfaye',
      initials: 'HT',
      location: 'Bole · Addis Ababa',
      balance: 9250000,
      status: 'ACTIVE',
      presence: true,
      rank: 1,
    },
    {
      id: 'a2',
      name: 'Dawit Bekele',
      initials: 'DB',
      location: 'Piassa · Addis Ababa',
      balance: 7800000,
      status: 'ACTIVE',
      presence: true,
      rank: 2,
    },
    {
      id: 'a3',
      name: 'Meron Alemu',
      initials: 'MA',
      location: 'Adama',
      balance: 6200000,
      status: 'ACTIVE',
      presence: true,
      rank: 3,
    },
    {
      id: 'a4',
      name: 'Samuel Abebe',
      initials: 'SA',
      location: 'Hawassa',
      balance: 3500000,
      status: 'PROBATION',
      presence: false,
      rank: 4,
    },
  ];
  const rows: [Kind, number, Status, string, string][] = [
    ['deposit', 450000, 'PAYMENT_SUBMITTED', 'Telebirr', 'a1'],
    ['withdrawal', 200000, 'AGENT_ASSIGNED', 'CBE Birr', 'a1'],
    ['deposit', 250000, 'AWAITING_PAYMENT', 'M-Pesa', 'a2'],
    ['withdrawal', 350000, 'PROCESSING', 'Telebirr', 'a2'],
    ['deposit', 750000, 'CONFIRMED', 'CBE Birr', 'a1'],
    ['withdrawal', 200000, 'CONFIRMED', 'Telebirr', 'a1'],
    ['deposit', 180000, 'CONFIRMED', 'Telebirr', 'a3'],
    ['withdrawal', 500000, 'FROZEN_FOR_REVIEW', 'CBE Birr', 'a1'],
    ['deposit', 200000, 'EXPIRED', 'M-Pesa', 'a2'],
    ['withdrawal', 125000, 'CANCELLED', 'Telebirr', 'a3'],
    ['deposit', 325000, 'CONFIRMED', 'CBE Birr', 'a2'],
    ['withdrawal', 250000, 'RECOVERY_PENDING', 'M-Pesa', 'a2'],
    ['manual', 100000, 'CONFIRMED', 'Telebirr', 'a1'],
    ['deposit', 150000, 'PAYMENT_NOT_FOUND', 'Telebirr', 'a3'],
    ['deposit', 275000, 'CONFIRMING', 'CBE Birr', 'a1'],
    ['withdrawal', 400000, 'CONFIRMED', 'CBE Birr', 'a3'],
  ];
  const payments = rows.map(([kind, amount, status, method, agent], i) => ({
    id: `${kind === 'deposit' ? 'DP' : kind === 'withdrawal' ? 'WD' : 'MD'}-${String(240801 + i).padStart(6, '0')}`,
    kind,
    amount,
    status,
    method,
    agent,
    player: 'PL-1008',
    name: 'Abel M.',
    destination: method === 'CBE Birr' ? '1000234567890' : '0911223344',
    account: methods.find((m) => m.name === method)!.account,
    externalRef:
      kind !== 'withdrawal' && status !== 'AWAITING_PAYMENT'
        ? `FT260906${301 + i}`
        : undefined,
    payoutRef:
      ['CONFIRMED', 'RECOVERY_PENDING'].includes(status) &&
      kind === 'withdrawal'
        ? `OUT260906${i}`
        : undefined,
    providerRef:
      kind === 'withdrawal'
        ? ['CONFIRMED', 'RECOVERY_PENDING'].includes(status)
          ? `OUT260906${i}`
          : undefined
        : status !== 'AWAITING_PAYMENT'
          ? `FT260906${301 + i}`
          : undefined,
    playerPhone: '0911001008',
    related:
      kind === 'manual'
        ? 'DP-240809'
        : kind === 'deposit' && status === 'EXPIRED'
          ? 'MD-240813'
          : undefined,
    created: new Date(Date.now() - (i + 1) * 300000).toISOString(),
    expires: Date.now() + 600000,
    version: 1,
    priorAgents: [],
    timeline: [
      {
        time: new Date(Date.now() - (i + 1) * 300000).toISOString(),
        text: `Sample ${kind} created`,
        actor: 'Player',
      },
      {
        time: now(),
        text: `${title(status)} · seeded scenario`,
        actor: 'Demo provider',
      },
    ],
  }));
  return {
    schema: 3,
    payments,
    agents,
    approvals: [],
    ledger: agents.map((a, i) => ({
      id: `LE-OPEN-${i + 1}`,
      agent: a.id,
      type: 'Opening balance',
      amount: a.balance,
      balance: a.balance,
      ref: 'OPEN-20260906',
      time: now(),
    })),
    audit: [
      {
        time: now(),
        text: 'Demo workspace initialized with fictional sample data',
        actor: 'System',
      },
    ],
    supportNotes: [
      {
        id: 'SN-001',
        paymentId: 'WD-240808',
        text: 'Frozen payout needs an independent evidence review before an exit is proposed.',
        actor: 'Liya Getachew',
        created: new Date(Date.now() - 420000).toISOString(),
      },
      {
        id: 'SN-002',
        paymentId: 'DP-240809',
        text: 'Player reported a late payment through the tenant support channel; check the linked manual recovery.',
        actor: 'Liya Getachew',
        created: new Date(Date.now() - 360000).toISOString(),
      },
    ],
    wallet: 3000000,
    records: {
      funding: [
        {
          id: 'FR-240780',
          name: 'Top-up',
          kind: 'Top-up',
          detail: 'Historical sample · included in opening balance',
          status: 'EXECUTED',
          value: 'ETB 25,000.00',
          amount: '2500000',
          owner: 'a1',
          maker: 'Hana Tesfaye',
          reference: 'FUND-DEMO-0780',
          reviewer: 'Sara Mekonnen',
          approver: 'Dawit Bekele',
        },
        {
          id: 'FR-240790',
          name: 'Cash-out',
          kind: 'Cash-out',
          detail: 'Historical sample · evidence missing',
          status: 'REJECTED',
          value: 'ETB 5,000.00',
          amount: '500000',
          owner: 'a2',
          maker: 'Dawit Bekele',
          reference: 'FUND-DEMO-0790',
          reviewer: 'Sara Mekonnen',
          approver: '',
        },
      ],
    },
    settings: {
      deposits: true,
      withdrawals: true,
      customization: true,
      manual: true,
      telegram: false,
      paused: false,
    },
    lastPayment: '',
    counter: 241000,
  };
}

export function log(s: DemoState, text: string, actor: string) {
  s.audit.unshift({ time: now(), text, actor });
}

function event(s: DemoState, p: Payment, text: string, actor: string) {
  p.version++;
  p.timeline.push({ time: now(), text, actor });
  log(s, `${p.id} · ${text}`, actor);
}

function ledger(s: DemoState, p: Payment, amount: number, type: string) {
  const a = s.agents.find((a) => a.id === p.agent)!;
  a.balance += amount;
  s.ledger.unshift({
    id: `LE-${++s.counter}`,
    agent: a.id,
    amount,
    balance: a.balance,
    ref: p.id,
    type,
    time: now(),
  });
}

export type Command = {
  type: string;
  id?: string;
  kind?: Kind;
  amount?: number;
  method?: string;
  destination?: string;
  name?: string;
  reference?: string;
  proof?: string;
  reason?: string;
  scenario?: string;
  realm?: Realm;
  actor?: string;
  agent?: string;
  checked?: boolean;
  mfa?: string;
  evidence?: string;
  action?: string;
  related?: string;
};

export function execute(current: DemoState, c: Command): DemoState {
  c = { ...c, reference: c.reference?.trim() };
  const s = structuredClone(current);
  const actor = c.actor ?? 'Hana Tesfaye';
  const realm = c.realm ?? 'agent';
  const isStaff = realm === 'backoffice';
  const simulation = c.type.startsWith('simulate');
  if (c.type === 'create') {
    if (s.settings.paused)
      throw Error('Payments are paused. Existing reviews remain available.');
    const kind = c.kind ?? 'deposit';
    if (
      !s.settings[
        kind === 'manual'
          ? 'manual'
          : kind === 'deposit'
            ? 'deposits'
            : 'withdrawals'
      ]
    )
      throw Error('This payment feature is disabled.');
    const m = methods.find((m) => m.name === c.method) ?? methods[0];
    const n = c.amount ?? 0;
    if (!Number.isSafeInteger(n) || n <= 0)
      throw Error('Amount must be a positive whole number of minor units.');
    if (s.settings[`method:${m.name}`] === false || m.name === 'Bank transfer')
      throw Error('This payment method is unavailable.');
    if (n < m.min || n > m.max)
      throw Error(`Amount must be between ${birr(m.min)} and ${birr(m.max)}.`);
    if (
      kind === 'withdrawal' &&
      !(m.name === 'CBE Birr' ? /^\d{13}$/ : /^\d{10}$/).test(
        c.destination ?? '',
      )
    )
      throw Error('Use a 10-digit mobile number or a 13-digit bank account.');
    if (kind === 'withdrawal' && n > s.wallet - held(s))
      throw Error('The sample player balance is insufficient.');
    if (
      kind === 'manual' &&
      (!c.checked || c.mfa !== '123456' || !c.reference || !c.reason)
    )
      throw Error(
        'Verify the player, add a reference and reason, and enter demo MFA 123456.',
      );
    if (
      c.reference &&
      s.payments.some(
        (p) => p.externalRef === c.reference || p.payoutRef === c.reference,
      )
    )
      throw Error('This payment reference has already been used.');
    const selected =
      s.agents.find(
        (a) =>
          a.id === c.agent &&
          (kind === 'manual' || a.presence) &&
          a.status === 'ACTIVE' &&
          (kind === 'withdrawal' || available(s, a.id).available >= n),
      ) ??
      s.agents.find(
        (a) =>
          a.presence &&
          a.status === 'ACTIVE' &&
          (kind === 'withdrawal' || available(s, a.id).available >= n),
      );
    const a = selected ?? s.agents[0];
    if (kind === 'manual') {
      if (
        realm !== 'agent' ||
        !c.agent ||
        a.id !== c.agent ||
        a.status !== 'ACTIVE'
      )
        throw Error('Manual deposits belong to the initiating active agent.');
      if (c.related) {
        const related = s.payments.find((p) => p.id === c.related);
        if (
          !related ||
          related.kind !== 'deposit' ||
          related.agent !== c.agent ||
          related.player !== 'PL-1008' ||
          !['EXPIRED', 'PAYMENT_NOT_FOUND'].includes(related.status)
        )
          throw Error(
            'Link an expired or payment-not-found deposit for this same agent and player.',
          );
      }
    }
    const noAgent = c.scenario === 'no-agent' || !selected;
    const status: Status =
      kind === 'withdrawal'
        ? 'HOLD_PENDING'
        : noAgent
          ? 'NO_AGENT'
          : kind === 'manual'
            ? 'CONFIRMING'
            : 'AWAITING_PAYMENT';
    if (kind === 'manual' && available(s, a.id).available < n)
      throw Error('Insufficient available agent float.');
    const p: Payment = {
      id: `${kind === 'deposit' ? 'DP' : kind === 'withdrawal' ? 'WD' : 'MD'}-${++s.counter}`,
      kind,
      amount: n,
      method: m.name,
      agent: a.id,
      player: 'PL-1008',
      name: c.name ?? 'Abel M.',
      destination: c.destination ?? '0911223344',
      account: m.account,
      created: now(),
      expires: Date.now() + 600000,
      status,
      version: 1,
      priorAgents: [],
      externalRef: c.reference,
      proof: c.proof,
      reason: c.reason,
      related: c.related,
      timeline: [
        {
          time: now(),
          text:
            kind === 'withdrawal'
              ? 'Request created · provider hold pending'
              : `${title(status)} · ${birr(n)}`,
          actor: kind === 'manual' ? actor : 'Player',
        },
      ],
    };
    s.payments.unshift(p);
    s.lastPayment = p.id;
    log(s, `${p.id} · ${kind} request created`, actor);
    return s;
  }

  if (c.type === 'approve' || c.type === 'reject') {
    if (!isStaff)
      throw Error('Switch to the tenant backoffice to review approvals.');
    const a = s.approvals.find((a) => a.id === c.id);
    if (!a || a.status !== 'PENDING')
      throw Error('This approval is no longer pending.');
    if (a.maker === actor)
      throw Error(
        'Self-approval is blocked. Switch to the independent reviewer, Dawit.',
      );
    if (c.mfa !== '123456') throw Error('Enter the demo MFA code 123456.');
    const p = s.payments.find((p) => p.id === a.payment)!;
    if (c.type === 'reject') {
      a.status = 'REJECTED';
      log(
        s,
        `${a.id} · Rejected: ${c.reason ?? 'Evidence not sufficient'}`,
        actor,
      );
      return s;
    }
    if (p.version !== a.version)
      throw Error('The payment changed. Submit a fresh proposal.');
    a.status = 'APPROVED';
    if (a.action === 'paid') {
      uniqueReference(s, a.reference, p.id);
      p.payoutRef = a.reference;
      p.status = 'PAYOUT_CLAIMED';
    } else if (a.action === 'redirect') {
      redirect(s, p);
    } else if (a.action === 'cancel') {
      p.status = 'CANCEL_PENDING';
    } else if (a.action === 'confirm') {
      validateConfirmation(s, p, a.amount ?? p.amount);
      p.credited = a.amount;
      p.status = 'CONFIRMING';
    }
    event(s, p, `Independent review approved: ${a.action}`, actor);
    return s;
  }

  const p = s.payments.find((p) => p.id === c.id);
  if (!p) throw Error('Payment not found.');
  if (
    !simulation &&
    realm === 'agent' &&
    ['BLOCKED', 'RISK_FROZEN', 'PENDING'].includes(
      s.agents.find((a) => a.id === c.agent)?.status ?? 'PENDING',
    )
  )
    throw Error('This agent is restricted. Staff must resolve existing work.');
  if (!simulation && realm === 'platform')
    throw Error('Tenant payment actions require the tenant backoffice.');
  if (
    !simulation &&
    realm === 'agent' &&
    !['submit'].includes(c.type) &&
    p.agent !== c.agent
  )
    throw Error('This payment belongs to another agent.');

  switch (c.type) {
    case 'submit':
      if (p.status !== 'AWAITING_PAYMENT')
        throw Error('This request no longer accepts a payment submission.');
      if (Date.now() >= p.expires)
        throw Error(
          'The payment window expired. Use support for a late payment.',
        );
      if (!c.reference || c.reference.trim().length < 6)
        throw Error('Enter a transaction reference of at least 6 characters.');
      if (
        s.payments.some(
          (x) =>
            x.id !== p.id &&
            (x.externalRef === c.reference || x.payoutRef === c.reference),
        )
      )
        throw Error(
          'This reference has already been submitted. Use the unique reference on your receipt.',
        );
      p.externalRef = c.reference.trim();
      p.proof = c.proof;
      p.status = 'PAYMENT_SUBMITTED';
      event(s, p, 'Payment submitted · countdown stopped', 'Player');
      break;

    case 'confirm':
      if (realm !== 'agent' || p.status !== 'PAYMENT_SUBMITTED')
        throw Error(
          'Only the assigned agent can confirm a submitted payment. Staff use resolve on behalf.',
        );
      if (!c.checked)
        throw Error('Confirm that you verified the payment in your account.');
      {
        const n = c.amount ?? p.amount;
        validateConfirmation(s, p, n);
        if (!Number.isSafeInteger(n) || n <= 0)
          throw Error('Received amount must be positive.');
        if (n !== p.amount && !s.settings.customization)
          throw Error('Different-amount confirmation is disabled.');
        if (n > methods.find((m) => m.name === p.method)!.max)
          throw Error(
            'Received amount exceeds the method limit. Original request remains unchanged.',
          );
        if (n > available(s, p.agent).available + p.amount)
          throw Error(
            'Not enough available float for the increase. The original request is unchanged.',
          );
        p.credited = n;
        p.status = 'CONFIRMING';
        event(
          s,
          p,
          `Agent verified ${birr(n)} · awaiting provider finality`,
          actor,
        );
      }
      break;

    case 'pnf':
      if (
        p.status !== 'PAYMENT_SUBMITTED' ||
        !['agent', 'backoffice'].includes(realm)
      )
        throw Error(
          'Payment not found is only available for submitted deposits.',
        );
      if (!c.reason) throw Error('Add an explanation for the player.');
      p.reason = c.reason;
      p.status = 'PAYMENT_NOT_FOUND';
      event(s, p, 'Payment not found · reservation released', actor);
      break;

    case 'start':
      if (realm !== 'agent' || p.status !== 'AGENT_ASSIGNED')
        throw Error(
          'Start processing is only available to the assigned agent.',
        );
      p.status = 'PROCESSING';
      event(
        s,
        p,
        'Agent started processing · player cancellation closed',
        actor,
      );
      break;

    case 'claim':
      if (realm !== 'agent' || p.status !== 'PROCESSING')
        throw Error('Only a processing withdrawal can be claimed.');
      if (!c.reference || c.reference.length < 6)
        throw Error('Enter the payout transaction reference.');
      if (
        s.payments.some(
          (x) => x.payoutRef === c.reference || x.externalRef === c.reference,
        )
      )
        throw Error(
          'Duplicate payout reference. Verify the receipt or contact support.',
        );
      p.payoutRef = c.reference;
      p.proof = c.proof;
      p.status = 'PAYOUT_CLAIMED';
      event(
        s,
        p,
        'Payout reference recorded · ordinary cancellation and redirect locked',
        actor,
      );
      break;

    case 'cancel':
      if (realm === 'player' && !['AGENT_ASSIGNED'].includes(p.status))
        throw Error('Player cancellation is closed once processing starts.');
      if (!['AGENT_ASSIGNED', 'PROCESSING'].includes(p.status) || p.payoutRef)
        throw Error('This payment cannot be cancelled.');
      if (p.status === 'PROCESSING' && !c.checked)
        throw Error('Confirm that no money has been sent.');
      if (!c.reason) throw Error('Choose a cancellation reason.');
      p.status = 'CANCEL_PENDING';
      p.reason = c.reason;
      event(
        s,
        p,
        'Cancellation requested · waiting for provider release',
        actor,
      );
      break;

    case 'redirect':
      if (c.reason !== 'Agent unable to pay')
        throw Error(
          'Only an agent-unable reason redirects. Invalid destinations must be cancelled.',
        );
      if (isStaff && p.status === 'PROCESSING')
        throw Error(
          'Freeze a processing request for independent review before staff redirect.',
        );
      if (
        !['agent', 'backoffice'].includes(realm) ||
        !['AGENT_ASSIGNED', 'PROCESSING'].includes(p.status) ||
        p.payoutRef
      )
        throw Error('Redirect is unavailable for this state.');
      if (p.status === 'PROCESSING' && !c.checked)
        throw Error('Confirm that you have NOT sent money.');
      if (!c.reason) throw Error('Choose a reason for redirection.');
      redirect(s, p);
      p.reason = c.reason;
      event(
        s,
        p,
        p.status === 'CANCEL_PENDING'
          ? 'Routing exhausted · provider release requested'
          : 'Redirected to next eligible agent; destination and hold retained',
        actor,
      );
      break;

    case 'freeze':
      if (!isStaff || p.status !== 'PROCESSING')
        throw Error('Staff can freeze a processing withdrawal only.');
      if (!c.reason) throw Error('Evidence or a reason is required.');
      p.status = 'FROZEN_FOR_REVIEW';
      event(s, p, `Frozen for staff review: ${c.reason}`, actor);
      break;

    case 'propose':
      if (!isStaff)
        throw Error('Use the tenant backoffice to propose a resolution.');
      if (
        !(
          p.status === 'FROZEN_FOR_REVIEW' &&
          ['paid', 'redirect', 'cancel'].includes(c.action ?? '')
        ) &&
        !(p.status === 'PAYMENT_SUBMITTED' && c.action === 'confirm')
      )
        throw Error('This resolution does not apply to the current state.');
      if (c.action === 'confirm')
        validateConfirmation(s, p, c.amount ?? p.amount);
      if (
        !c.evidence ||
        c.evidence.length < 10 ||
        !c.reason ||
        c.mfa !== '123456'
      )
        throw Error('Add evidence, a reason, and demo MFA 123456.');
      if (
        c.action === 'paid' &&
        (!c.reference ||
          c.reference.length < 6 ||
          s.payments.some(
            (x) => x.payoutRef === c.reference || x.externalRef === c.reference,
          ))
      )
        throw Error('A unique payout reference is required for verified paid.');
      if (s.approvals.some((a) => a.payment === p.id && a.status === 'PENDING'))
        throw Error(
          'A resolution is already awaiting an independent reviewer.',
        );
      s.approvals.unshift({
        id: `AP-${++s.counter}`,
        payment: p.id,
        action: c.action!,
        maker: actor,
        version: p.version,
        amount: c.amount ?? p.amount,
        reference: c.reference,
        evidence: `${c.reason} · ${c.evidence}`,
        status: 'PENDING',
      });
      log(s, `${p.id} · Resolution proposed: ${c.action}`, actor);
      break;

    case 'simulate-hold':
      if (p.status !== 'HOLD_PENDING')
        throw Error('No provider hold is pending.');
      const eligible =
        s.agents.find(
          (a) => a.id === p.agent && a.status === 'ACTIVE' && a.presence,
        ) ?? s.agents.find((a) => a.status === 'ACTIVE' && a.presence);
      if (eligible) p.agent = eligible.id;
      p.status =
        c.scenario === 'hold-failure' || p.amount > s.wallet - held(s)
          ? 'HOLD_FAILED'
          : c.scenario === 'no-agent' || !eligible
            ? 'CANCEL_PENDING'
            : 'AGENT_ASSIGNED';
      event(
        s,
        p,
        p.status === 'HOLD_FAILED'
          ? 'Provider hold failed · no funds reserved'
          : p.status === 'CANCEL_PENDING'
            ? 'Hold secured; no agent available · release requested'
            : 'Provider hold secured · agent assigned',
        'Demo provider',
      );
      break;

    case 'simulate-expire':
      if (p.status !== 'AWAITING_PAYMENT')
        throw Error('Only an unsubmitted deposit can expire.');
      p.status = 'EXPIRED';
      event(
        s,
        p,
        'Payment window expired · reservation released',
        'Demo clock',
      );
      break;

    case 'simulate-timeout':
      if (!['CONFIRMING', 'PAYOUT_CLAIMED'].includes(p.status))
        throw Error('No provider confirmation is pending.');
      p.status = 'RECOVERY_PENDING';
      event(
        s,
        p,
        'Provider delayed · funds remain held; retry uses the same operation',
        'Demo provider',
      );
      break;

    case 'simulate-failure':
      if (
        p.kind === 'withdrawal' ||
        !['CONFIRMING', 'RECOVERY_PENDING'].includes(p.status)
      )
        throw Error('Only an unfinalized deposit can fail definitively.');
      p.status = 'FAILED_PROVIDER';
      event(
        s,
        p,
        'Definitive provider failure · agent hold released; support investigation required',
        'Demo provider',
      );
      break;

    case 'simulate-final':
      if (
        p.kind !== 'withdrawal' &&
        ['CONFIRMING', 'RECOVERY_PENDING'].includes(p.status)
      ) {
        const n = p.credited ?? p.amount;
        ledger(
          s,
          p,
          -n,
          p.kind === 'manual' ? 'Manual deposit' : 'Deposit confirmed',
        );
        s.wallet += n;
        p.status = 'CONFIRMED';
        event(
          s,
          p,
          `Provider finality · player credited ${birr(n)} once`,
          'Demo provider',
        );
      } else if (
        p.kind === 'withdrawal' &&
        ['PAYOUT_CLAIMED', 'RECOVERY_PENDING'].includes(p.status)
      ) {
        ledger(s, p, p.amount, 'Withdrawal confirmed');
        s.wallet -= p.amount;
        p.status = 'CONFIRMED';
        event(
          s,
          p,
          'Provider finality · hold consumed and agent float credited once',
          'Demo provider',
        );
      } else if (p.status === 'CANCEL_PENDING') {
        p.status = 'CANCELLED';
        event(
          s,
          p,
          'Provider release confirmed · player funds available again',
          'Demo provider',
        );
      } else throw Error('No provider operation is waiting for finality.');
      break;

    default:
      throw Error('Unknown demo action.');
  }

  return s;
}

function redirect(s: DemoState, p: Payment) {
  p.priorAgents.push(p.agent);
  const a = s.agents.find(
    (a) => a.status === 'ACTIVE' && a.presence && !p.priorAgents.includes(a.id),
  );
  if (p.priorAgents.length > Number(s.settings.maxRedirects ?? 2) || !a)
    p.status = 'CANCEL_PENDING';
  else {
    p.agent = a.id;
    p.status = 'AGENT_ASSIGNED';
  }
}

function uniqueReference(s: DemoState, ref: string | undefined, id?: string) {
  if (!ref || ref.length < 6)
    throw Error('Enter a unique reference of at least 6 characters.');
  if (
    s.payments.some(
      (p) => p.id !== id && (p.externalRef === ref || p.payoutRef === ref),
    )
  )
    throw Error('This reference has already been used.');
}

function validateConfirmation(s: DemoState, p: Payment, n: number) {
  if (!Number.isSafeInteger(n) || n <= 0)
    throw Error('Received amount must be positive with at most two decimals.');
  if (n > methods.find((m) => m.name === p.method)!.max)
    throw Error('Received amount exceeds the payment method limit.');
  if (n !== p.amount && !s.settings.customization)
    throw Error('Different-amount confirmation is disabled.');
  if (n > available(s, p.agent).available + p.amount)
    throw Error(
      'Insufficient available float for this increase. Original payment is unchanged.',
    );
}
