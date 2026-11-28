'use client';

import React, { useState, useEffect } from 'react';

import {
  ArrowDownLeft,
  ArrowUpRight,
  ArrowRight,
  Check,
  CheckCircle2,
  ChevronLeft,
  Clock,
  Copy,
  CreditCard,
  FileCheck,
  Info,
  LockKeyhole,
  Play,
  RefreshCw,
  ShieldCheck,
  Upload,
  Users,
  Wallet,
  X,
  AlertCircle,
  ExternalLink,
} from 'lucide-react';

import {
  Dialog,
  DialogContent,
  DialogTitle,
  DialogDescription,
} from '@/components/ui/dialog';

import {
  Sheet,
  SheetContent,
  SheetTitle,
  SheetDescription,
} from '@/components/ui/sheet';

import { Tabs, TabsList, TabsTrigger } from '@/components/ui/tabs';

import {
  InputOTP,
  InputOTPGroup,
  InputOTPSlot,
} from '@/components/ui/input-otp';

import { Progress } from '@/components/ui/progress';

import {
  useDemo,
  Btn,
  Picker,
  Field,
  Tick,
  Panel,
  Badge,
  CopyValue,
  Avatar,
  Empty,
  download,
} from '@/lib/demo-context';

import {
  methods,
  birr,
  money,
  cents,
  title,
  available,
  held,
  terminal,
  type Payment,
  type Kind,
  type Command,
} from '@/lib/demo-engine';

export function Checkout() {
  const { s, setS, nav, run, detail, action, notice } = useDemo();
  const [kind, setKind] = useState<Kind>('deposit');
  const [step, setStep] = useState(0);
  const [method, setMethod] = useState('Telebirr');
  const [amount, setAmount] = useState('2000');
  const [name, setName] = useState('Abel M.');
  const [destination, setDestination] = useState('0911223344');
  const [ref, setRef] = useState('');
  const [proof, setProof] = useState('');
  const [checked, setChecked] = useState(false);
  const [error, setError] = useState('');
  const [supportOpen, setSupportOpen] = useState(false);
  const p = s.payments.find((p) => p.id === s.lastPayment);
  const [clock, setClock] = useState(Date.now());
  useEffect(() => {
    const timer = setInterval(() => setClock(Date.now()), 1000);
    return () => clearInterval(timer);
  }, []);
  const remaining = p
    ? Math.max(0, Math.ceil((p.expires - clock) / 1000))
    : 600;
  const labels =
    kind === 'withdrawal'
      ? [
          'Payment method',
          'Amount & destination',
          'Review request',
          'Payment status',
        ]
      : [
          'Payment method',
          'Deposit amount',
          'Review request',
          'Payment status',
        ];
  function next() {
    setError('');
    try {
      if (step === 1) {
        const n = cents(amount);
        const m = methods.find((m) => m.name === method)!;
        if (n < m.min || n > m.max)
          throw Error(`Enter ${birr(m.min)}–${birr(m.max)}.`);
        if (
          kind === 'withdrawal' &&
          (!(method === 'CBE Birr' ? /^\d{13}$/ : /^\d{10}$/).test(
            destination,
          ) ||
            name.trim().length < 3)
        )
          throw Error(
            'Enter the holder’s name and a valid 10-digit mobile or 13-digit bank account.',
          );
      }
      setStep((x) => x + 1);
    } catch (e) {
      setError((e as Error).message);
    }
  }

  function create() {
    try {
      if (!checked) {
        setError('Confirm the payment details to continue.');
        return;
      }
      if (
        run({
          type: 'create',
          kind,
          amount: cents(amount),
          method,
          destination,
          name,
          realm: 'player',
        })
      ) {
        setStep(3);
        setRef('');
        setChecked(false);
        setError('');
      }
    } catch (e) {
      setError((e as Error).message);
    }
  }

  const paid = p?.status === 'CONFIRMED';
  const failed =
    p &&
    [
      'EXPIRED',
      'PAYMENT_NOT_FOUND',
      'CANCELLED',
      'NO_AGENT',
      'HOLD_FAILED',
      'FAILED_PROVIDER',
    ].includes(p.status);
  const waiting =
    p &&
    [
      'PROCESSING',
      'PAYOUT_CLAIMED',
      'RECOVERY_PENDING',
      'FROZEN_FOR_REVIEW',
      'CONFIRMING',
      'CANCEL_PENDING',
      'PAYMENT_SUBMITTED',
      'AGENT_ASSIGNED',
      'HOLD_PENDING',
    ].includes(p.status);
  return (
    <div className="checkout-layout">
      <aside className="checkout-guide">
        <div className="checkout-brand">
          <div className="tenant-symbol">A</div>
          <div>
            <b>Abay Gaming</b>
            <small>Payment checkout</small>
          </div>
        </div>
        <h2>
          Your money.
          <br />A clear path.
        </h2>
        <p>
          Choose a method, confirm your details, and follow your payment every
          step of the way.
        </p>
        <ol className="step-list">
          {labels.map((l, i) => (
            <li
              key={l}
              className={
                i < (p ? 3 : step)
                  ? 'complete'
                  : i === (p ? 3 : step)
                    ? 'current'
                    : ''
              }
            >
              <span>{i < (p ? 3 : step) ? <Check size={15} /> : i + 1}</span>
              <div>
                <b>{l}</b>
                <small>
                  {
                    [
                      'Choose how to pay',
                      'Set the details',
                      'Check before continuing',
                      'Keep track in real time',
                    ][i]
                  }
                </small>
              </div>
            </li>
          ))}
        </ol>
        <div className="secure-note">
          <ShieldCheck size={19} />
          <p>
            All details here are fictional.
            <br />
            This demo never moves real money.
          </p>
        </div>
        <button className="text-link" onClick={() => nav('guide')}>
          Explore other scenarios <ArrowUpRight size={15} />
        </button>
      </aside>
      <div>
        <section className="checkout-card">
          <div className="checkout-topline">
            <span>
              <LockKeyhole size={15} /> SAMPLE CHECKOUT
            </span>
            <b>ETB</b>
          </div>
          {!p ? (
            <>
              <Tabs
                value={kind}
                onValueChange={(v) => {
                  setKind(v as Kind);
                  setStep(0);
                  setError('');
                  setChecked(false);
                }}
              >
                <TabsList className="payment-tabs">
                  <TabsTrigger value="deposit">
                    <ArrowDownLeft size={16} /> Deposit
                  </TabsTrigger>
                  <TabsTrigger value="withdrawal">
                    <ArrowUpRight size={16} /> Withdraw
                  </TabsTrigger>
                </TabsList>
              </Tabs>
              <div className="checkout-card-body">
                <h2>{labels[step]}</h2>
                <p>
                  {step === 0
                    ? 'Choose a payment method to continue.'
                    : step === 1
                      ? 'Enter the amount you want to ' +
                        (kind === 'withdrawal'
                          ? 'withdraw.'
                          : 'add to your account.')
                      : 'Make sure everything is correct before continuing.'}
                </p>
                {step === 0 ? (
                  <div className="method-options">
                    {methods.map((m) => (
                      <button
                        key={m.name}
                        disabled={m.name === 'Bank transfer'}
                        className={`method-option ${method === m.name ? 'selected' : ''}`}
                        onClick={() => setMethod(m.name)}
                      >
                        <span
                          className="method-logo"
                          style={{ background: m.color }}
                        >
                          {m.code}
                        </span>
                        <span>
                          <b>{m.name}</b>
                          <small>
                            {m.name === 'Bank transfer'
                              ? 'Temporarily unavailable'
                              : 'Instant payment instructions'}
                          </small>
                        </span>
                        {m.name === 'Bank transfer' ? (
                          <Badge value="MAINTENANCE" />
                        ) : method === m.name ? (
                          <CheckCircle2 size={20} />
                        ) : (
                          <i className="radio-ring" />
                        )}
                      </button>
                    ))}
                  </div>
                ) : step === 1 ? (
                  <div className="form-stack">
                    <div className="balance-notice">
                      <Wallet size={18} />
                      <span>Player available balance</span>
                      <b>{birr(s.wallet - held(s))}</b>
                    </div>
                    <Field
                      label={`${kind === 'withdrawal' ? 'Withdrawal' : 'Deposit'} amount (ETB)`}
                      value={amount}
                      onChange={(e) => setAmount(e.target.value)}
                      inputMode="decimal"
                      hint={`Limits: ${birr(methods.find((m) => m.name === method)!.min)}–${birr(methods.find((m) => m.name === method)!.max)}`}
                    />
                    <div className="amount-chips">
                      {['500', '1000', '2000', '5000'].map((n) => (
                        <button key={n} onClick={() => setAmount(n)}>
                          ETB {Number(n).toLocaleString()}
                        </button>
                      ))}
                    </div>
                    {kind === 'withdrawal' && (
                      <>
                        <Field
                          label="Account holder name"
                          value={name}
                          onChange={(e) => setName(e.target.value)}
                          hint="Use the name registered with your payment provider."
                        />
                        <Field
                          label={
                            method === 'CBE Birr'
                              ? 'Bank account number'
                              : 'Mobile account number'
                          }
                          value={destination}
                          onChange={(e) => setDestination(e.target.value)}
                          inputMode="numeric"
                        />
                      </>
                    )}
                  </div>
                ) : (
                  <div className="form-stack">
                    <div className="review-amount">
                      {birr(Number(amount) * 100)}
                      <small>
                        {kind === 'deposit'
                          ? 'To your player account'
                          : 'To your payment account'}
                      </small>
                    </div>
                    <dl className="summary-list">
                      <div>
                        <dt>Payment method</dt>
                        <dd>{method}</dd>
                      </div>
                      <div>
                        <dt>Player</dt>
                        <dd>Abel M. · PL-1008</dd>
                      </div>
                      {kind === 'withdrawal' && (
                        <>
                          <div>
                            <dt>Account holder</dt>
                            <dd>{name}</dd>
                          </div>
                          <div>
                            <dt>Destination</dt>
                            <dd>{destination}</dd>
                          </div>
                        </>
                      )}
                    </dl>
                    <div className="info-box">
                      <Info size={18} />
                      <span>
                        {kind === 'withdrawal'
                          ? 'The destination cannot be edited after creating this request. Your player balance is held before an agent is assigned.'
                          : 'We’ll assign an agent and show the exact account to pay. Keep the provider transaction reference after payment.'}
                      </span>
                    </div>
                    <Tick checked={checked} onChange={setChecked}>
                      I have checked these details and want to continue.
                    </Tick>
                  </div>
                )}
                {error && (
                  <div role="alert" className="form-error">
                    {error}
                  </div>
                )}
                <div className="checkout-buttons">
                  {step > 0 && (
                    <Btn secondary onClick={() => setStep((n) => n - 1)}>
                      <ChevronLeft size={15} /> Back
                    </Btn>
                  )}
                  <Btn className="grow" onClick={step === 2 ? create : next}>
                    {step === 2
                      ? 'Create ' +
                        (kind === 'withdrawal' ? 'withdrawal' : 'deposit')
                      : 'Continue'}
                    <ArrowRight size={16} />
                  </Btn>
                </div>
              </div>
            </>
          ) : (
            <div className="checkout-card-body payment-state">
              <div
                className={`state-icon ${paid ? 'success' : failed ? 'failure' : ''}`}
              >
                {paid ? (
                  <CheckCircle2 size={34} />
                ) : failed ? (
                  <AlertCircle size={32} />
                ) : p.status === 'AWAITING_PAYMENT' ? (
                  <CreditCard size={30} />
                ) : (
                  <Clock size={30} />
                )}
              </div>
              <h2>
                {paid
                  ? p.kind === 'withdrawal'
                    ? 'Withdrawal complete'
                    : 'Deposit confirmed'
                  : p.status === 'AWAITING_PAYMENT'
                    ? 'Make your payment'
                    : p.status === 'PAYMENT_SUBMITTED'
                      ? 'Payment submitted'
                      : p.status === 'HOLD_PENDING'
                        ? 'Securing your balance'
                        : p.status === 'AGENT_ASSIGNED'
                          ? 'Your agent is ready'
                          : p.status === 'CANCEL_PENDING'
                            ? 'Returning your balance'
                            : p.status === 'NO_AGENT'
                              ? 'No agents available'
                              : p.status === 'HOLD_FAILED'
                                ? 'Balance hold unsuccessful'
                                : p.status === 'EXPIRED'
                                  ? 'Payment window expired'
                                  : p.status === 'PAYMENT_NOT_FOUND'
                                    ? 'Payment not found'
                                    : p.status === 'CANCELLED'
                                      ? 'Withdrawal cancelled'
                                      : p.status === 'FAILED_PROVIDER'
                                        ? 'Payment needs support'
                                        : 'Processing your payment'}
              </h2>
              <p>
                {paid
                  ? p.kind === 'withdrawal'
                    ? 'Your payout is confirmed.'
                    : 'Your player account has been credited.'
                  : failed
                    ? 'Keep this reference if you need help. A retry creates a new request.'
                    : p.status === 'AWAITING_PAYMENT'
                      ? 'Send the exact amount to the account below.'
                      : p.status === 'PAYMENT_SUBMITTED'
                        ? 'Your agent is checking the payment. The payment countdown has stopped.'
                        : p.status === 'HOLD_PENDING'
                          ? 'Waiting for confirmation from the sample provider.'
                          : 'We’ll update this screen when the payment progresses.'}
              </p>
              <div className="review-amount">
                {birr(
                  p.status === 'CONFIRMED'
                    ? (p.credited ?? p.amount)
                    : p.amount,
                )}
                <small>
                  {p.status === 'CONFIRMED' &&
                  p.credited !== undefined &&
                  p.credited !== p.amount
                    ? `Requested ${birr(p.amount)} · credited amount shown`
                    : p.kind === 'withdrawal'
                      ? 'Withdrawal amount'
                      : 'Deposit amount'}
                </small>
              </div>
              {p.status === 'AWAITING_PAYMENT' && (
                <>
                  <div
                    className={`countdown ${remaining === 0 ? 'expired' : ''}`}
                  >
                    <Clock size={16} />
                    {remaining > 0
                      ? `Complete within ${Math.floor(remaining / 60)}:${String(remaining % 60).padStart(2, '0')}`
                      : 'Window expired · do not send a new payment'}
                  </div>
                  <dl className="summary-list account-instructions">
                    <div>
                      <dt>Payment method</dt>
                      <dd>{p.method}</dd>
                    </div>
                    <div>
                      <dt>Account holder</dt>
                      <dd>{s.agents.find((a) => a.id === p.agent)?.name}</dd>
                    </div>
                    <div>
                      <dt>Account number</dt>
                      <dd>
                        <CopyValue value={p.account} />
                      </dd>
                    </div>
                    <div>
                      <dt>Amount</dt>
                      <dd>
                        <CopyValue value={money(p.amount)} />
                      </dd>
                    </div>
                  </dl>
                  <div className="info-box">
                    <Info size={17} />
                    <span>
                      Demo account only. In the real journey, pay this fixed
                      account once, then enter the provider reference.
                    </span>
                  </div>
                  <Field
                    label="Payment transaction reference"
                    value={ref}
                    onChange={(e) => setRef(e.target.value)}
                    placeholder="e.g. DEMO2609069001"
                    hint="A unique reference from your payment receipt is required."
                  />
                  <div className="button-row">
                    <button
                      className="text-link"
                      onClick={() =>
                        setRef(`DEMO${s.counter}${s.payments.length}`)
                      }
                    >
                      Use sample reference
                    </button>
                    <button
                      className="text-link"
                      onClick={() => {
                        setProof('sample-receipt.pdf');
                        notice('Sample payment proof attached');
                      }}
                    >
                      <FileCheck size={15} />
                      {proof || 'Attach sample proof'}
                    </button>
                  </div>
                  {error && (
                    <div className="form-error" role="alert">
                      {error}
                    </div>
                  )}
                  <Btn
                    className="full-width"
                    disabled={remaining === 0}
                    onClick={() => {
                      setError('');
                      run(
                        {
                          type: 'submit',
                          id: p.id,
                          reference: ref,
                          proof,
                          realm: 'player',
                        },
                        setError,
                      );
                    }}
                  >
                    I have paid <ArrowRight size={16} />
                  </Btn>
                  {remaining === 0 && (
                    <Btn
                      secondary
                      className="full-width"
                      onClick={() => run({ type: 'simulate-expire', id: p.id })}
                    >
                      Show expired result
                    </Btn>
                  )}
                </>
              )}
              <dl className="summary-list compact">
                <div>
                  <dt>Payment reference</dt>
                  <dd>
                    <CopyValue value={p.id} />
                  </dd>
                </div>
                <div>
                  <dt>Payment method</dt>
                  <dd>{p.method}</dd>
                </div>
                {p.kind === 'withdrawal' && (
                  <div>
                    <dt>Destination</dt>
                    <dd>••••••{p.destination.slice(-4)}</dd>
                  </div>
                )}
              </dl>
              {p.kind === 'withdrawal' &&
                ['AGENT_ASSIGNED'].includes(p.status) && (
                  <Btn
                    secondary
                    className="full-width"
                    onClick={() => action('player-cancel', p.id)}
                  >
                    Cancel withdrawal
                  </Btn>
                )}
              {paid && (
                <Btn
                  className="full-width"
                  onClick={() =>
                    download(`${p.id}-receipt.csv`, [
                      ['Lalapay sample receipt', 'No real money'],
                      ['Reference', p.id],
                      ['Kind', p.kind],
                      ['Requested ETB', money(p.amount)],
                      ['Confirmed ETB', money(p.credited ?? p.amount)],
                      ['Status', p.status],
                      ['Method', p.method],
                    ])
                  }
                >
                  <FileCheck size={16} /> Download receipt
                </Btn>
              )}
              {waiting &&
                ['PAYMENT_SUBMITTED', 'AGENT_ASSIGNED', 'PROCESSING'].includes(
                  p.status,
                ) && (
                  <div className="continue-demo">
                    <span>Continue this demo as the assigned agent</span>
                    <Btn
                      secondary
                      onClick={() => {
                        nav(
                          p.kind === 'withdrawal' ? 'withdrawals' : 'deposits',
                          'agent',
                        );
                        detail(p.id);
                      }}
                    >
                      <Users size={16} /> Open agent view{' '}
                      <ArrowUpRight size={15} />
                    </Btn>
                  </div>
                )}
              {failed && (
                <Btn
                  secondary
                  className="full-width"
                  onClick={() => setSupportOpen(true)}
                >
                  Contact payment support
                </Btn>
              )}
              <button
                className="new-payment-link"
                onClick={() => {
                  setS((st) => ({ ...st, lastPayment: '' }));
                  setStep(0);
                  setChecked(false);
                  setError('');
                }}
              >
                Start a new payment
              </button>
            </div>
          )}
          <div className="checkout-bottom">
            <ShieldCheck size={15} /> Secured payment journey{' '}
            <span>
              by <b>lalapay</b>
            </span>
          </div>
        </section>
        {p && <ProviderControls p={p} />}
      </div>
      {p && (
        <Dialog open={supportOpen} onOpenChange={setSupportOpen}>
          <DialogContent className="demo-dialog">
            <DialogTitle>Contact payment support</DialogTitle>
            <DialogDescription>
              Quote this reference so the tenant support team can investigate
              the payment.
            </DialogDescription>
            <div className="support-contact-card">
              <span className="eyebrow">TENANT SUPPORT · TELEGRAM</span>
              <h2>@abaygaming_support</h2>
              <p>Existing tenant channel · this demo does not send messages.</p>
              <dl className="summary-list compact">
                <div>
                  <dt>Payment reference</dt>
                  <dd>
                    <CopyValue value={p.id} />
                  </dd>
                </div>
                <div>
                  <dt>Support context</dt>
                  <dd>
                    {title(p.kind)} · {p.status}
                  </dd>
                </div>
              </dl>
              <a
                className="support-link"
                href={`https://t.me/abaygaming_support?text=${encodeURIComponent(`Payment support ${p.id}`)}`}
                target="_blank"
                rel="noreferrer"
              >
                Open sample Telegram support <ExternalLink size={15} />
              </a>
            </div>
            <Btn secondary onClick={() => setSupportOpen(false)}>
              Close
            </Btn>
          </DialogContent>
        </Dialog>
      )}
    </div>
  );
}

export function ProviderControls({ p }: { p: Payment }) {
  const { run } = useDemo();
  const active = [
    'HOLD_PENDING',
    'CONFIRMING',
    'PAYOUT_CLAIMED',
    'RECOVERY_PENDING',
    'CANCEL_PENDING',
    'AWAITING_PAYMENT',
  ].includes(p.status);
  if (!active) return null;
  return (
    <div className="simulator">
      <div>
        <Play size={16} />
        <b>Demo provider controls</b>
        <span>Advance the simulated external response</span>
      </div>
      <div className="button-row">
        {p.status === 'HOLD_PENDING' ? (
          <>
            <Btn
              secondary
              onClick={() => run({ type: 'simulate-hold', id: p.id })}
            >
              Confirm balance hold
            </Btn>
            <Btn
              secondary
              onClick={() =>
                run({
                  type: 'simulate-hold',
                  id: p.id,
                  scenario: 'hold-failure',
                })
              }
            >
              Simulate hold failure
            </Btn>
          </>
        ) : p.status === 'AWAITING_PAYMENT' ? (
          <Btn
            secondary
            onClick={() => run({ type: 'simulate-expire', id: p.id })}
          >
            Expire payment window
          </Btn>
        ) : (
          <>
            <Btn onClick={() => run({ type: 'simulate-final', id: p.id })}>
              {p.status === 'CANCEL_PENDING'
                ? 'Confirm funds released'
                : 'Confirm provider success'}
            </Btn>
            {p.kind !== 'withdrawal' && (
              <Btn
                secondary
                onClick={() => run({ type: 'simulate-failure', id: p.id })}
              >
                Simulate definitive failure
              </Btn>
            )}
            {['CONFIRMING', 'PAYOUT_CLAIMED'].includes(p.status) && (
              <Btn
                secondary
                onClick={() => run({ type: 'simulate-timeout', id: p.id })}
              >
                Simulate provider delay
              </Btn>
            )}
          </>
        )}
      </div>
    </div>
  );
}

export function PaymentDetail({
  id,
  close,
}: {
  id: string;
  close: () => void;
}) {
  const { s, realm, actor, agent, action, setS, notice } = useDemo();
  const [revealed, setRevealed] = useState(false);
  useEffect(() => setRevealed(false), [id]);
  const p = s.payments.find((p) => p.id === id);
  if (!p) return null;
  const a = s.agents.find((a) => a.id === p.agent)!;
  const isAgent = realm === 'agent';
  const isStaff = realm === 'backoffice';
  const canAgent = isAgent && agent === p.agent;
  const showStatus =
    realm === 'player' &&
    ['FROZEN_FOR_REVIEW', 'RECOVERY_PENDING', 'PAYOUT_CLAIMED'].includes(
      p.status,
    )
      ? 'PROCESSING'
      : p.status;
  function reveal() {
    setRevealed(!revealed);
    if (!revealed)
      setS((st) => ({
        ...st,
        audit: [
          {
            time: new Date().toISOString(),
            actor,
            text: `${p!.id} · sensitive sample account revealed`,
          },
          ...st.audit,
        ],
      }));
  }
  return (
    <Sheet open={!!id} onOpenChange={(open) => !open && close()}>
      <SheetContent className="payment-sheet">
        <div className="detail-header">
          <span className="eyebrow">{title(p.kind)} DETAILS</span>
          <SheetTitle>{p.id}</SheetTitle>
          <SheetDescription>
            Sample request · PL-1008 · Abay Gaming
          </SheetDescription>
          <Badge value={showStatus} />
        </div>
        <div className="detail-scroll">
          <div className="detail-money">
            <div>
              <small>Requested amount</small>
              <strong>{birr(p.amount)}</strong>
            </div>
            <div>
              <small>Confirmed amount</small>
              <strong>
                {p.status === 'CONFIRMED'
                  ? birr(p.credited ?? p.amount)
                  : 'Pending'}
              </strong>
            </div>
          </div>
          <dl className="summary-list">
            <div>
              <dt>Agent</dt>
              <dd>
                <Avatar name={a.name} small />
                {a.name}
              </dd>
            </div>
            <div>
              <dt>Player</dt>
              <dd>
                {p.name} · {p.player}
              </dd>
            </div>
            <div>
              <dt>Method</dt>
              <dd>{p.method}</dd>
            </div>
            <div>
              <dt>
                {p.kind === 'withdrawal' ? 'Destination' : 'Assigned account'}
              </dt>
              <dd>
                {revealed ? (
                  <CopyValue
                    value={p.kind === 'withdrawal' ? p.destination : p.account}
                  />
                ) : (
                  <button className="text-link" onClick={reveal}>
                    ••••••
                    {(p.kind === 'withdrawal'
                      ? p.destination
                      : p.account
                    ).slice(-4)}{' '}
                    · Reveal
                  </button>
                )}
              </dd>
            </div>
            <div>
              <dt>Assignment version</dt>
              <dd>
                v{p.version} · {p.priorAgents.length} redirects
              </dd>
            </div>
            {p.externalRef && (
              <div>
                <dt>Payment reference</dt>
                <dd>
                  <CopyValue value={p.externalRef} />
                </dd>
              </div>
            )}
            {p.payoutRef && (
              <div>
                <dt>Payout reference</dt>
                <dd>
                  <CopyValue value={p.payoutRef} />
                </dd>
              </div>
            )}
            {p.related && (
              <div>
                <dt>Recovery linked to</dt>
                <dd>{p.related}</dd>
              </div>
            )}
            {p.proof && (
              <div>
                <dt>Payment proof</dt>
                <dd>
                  <button
                    className="text-link"
                    onClick={() => action('proof', p.id)}
                  >
                    <FileCheck size={14} />
                    {p.proof}
                  </button>
                </dd>
              </div>
            )}
          </dl>
          <div className="info-box">
            <LockKeyhole size={17} />
            <span>
              {p.kind === 'withdrawal'
                ? 'The reviewed payout destination is immutable. Pending withdrawals do not reserve agent float.'
                : 'The assigned payment account is an immutable snapshot. Agent presence or account edits do not change it.'}
            </span>
          </div>
          {isAgent && !canAgent && (
            <div className="info-box">
              This belongs to {a.name}. Select that agent in the portal header
              to act.
            </div>
          )}
          {canAgent && p.status === 'PAYMENT_SUBMITTED' && (
            <div className="action-box">
              <h3>Verify the received payment</h3>
              <p>Check your payment account before confirming.</p>
              <Btn onClick={() => action('confirm', p.id)}>
                <CheckCircle2 size={16} /> Confirm exact amount
              </Btn>
              <Btn secondary onClick={() => action('custom', p.id)}>
                Confirm different amount
              </Btn>
              <Btn secondary onClick={() => action('pnf', p.id)}>
                Payment not found
              </Btn>
            </div>
          )}
          {canAgent && p.status === 'AGENT_ASSIGNED' && (
            <div className="action-box">
              <h3>Your next step</h3>
              <Btn onClick={() => action('start', p.id)}>
                Start processing <ArrowRight size={16} />
              </Btn>
              <Btn secondary onClick={() => action('issue', p.id)}>
                Report an issue
              </Btn>
            </div>
          )}
          {canAgent && p.status === 'PROCESSING' && (
            <div className="action-box">
              <h3>Record your payout</h3>
              <p>
                Send the money to the fixed destination, then record its
                reference.
              </p>
              <Btn onClick={() => action('claim', p.id)}>
                Enter payout reference
              </Btn>
              <Btn secondary onClick={() => action('issue', p.id)}>
                Report an issue
              </Btn>
            </div>
          )}
          {isStaff && p.status === 'PAYMENT_SUBMITTED' && (
            <div className="action-box">
              <h3>Resolve on behalf</h3>
              <p>
                Confirming debits this agent’s float. Evidence must show the
                agent received the payment.
              </p>
              <Btn onClick={() => action('on-behalf', p.id)}>
                Propose confirmation
              </Btn>
              <Btn secondary onClick={() => action('pnf', p.id)}>
                Payment not found
              </Btn>
            </div>
          )}
          {isStaff && p.status === 'FROZEN_FOR_REVIEW' && (
            <div className="action-box amber">
              <h3>Evidence-led resolution</h3>
              <p>
                All exits require evidence, demo MFA and an independent second
                reviewer.
              </p>
              <Btn onClick={() => action('frozen-paid', p.id)}>
                Verified paid
              </Btn>
              <Btn secondary onClick={() => action('frozen-redirect', p.id)}>
                Verified unpaid → Redirect
              </Btn>
              <Btn secondary onClick={() => action('frozen-cancel', p.id)}>
                Verified unpaid → Cancel
              </Btn>
            </div>
          )}
          {isStaff &&
            p.kind === 'withdrawal' &&
            ['AGENT_ASSIGNED', 'PROCESSING'].includes(p.status) && (
              <div className="action-box">
                <h3>Staff actions</h3>
                <Btn secondary onClick={() => action('staff-cancel', p.id)}>
                  Cancel with reason
                </Btn>
                {p.status === 'PROCESSING' && (
                  <Btn secondary onClick={() => action('freeze', p.id)}>
                    Freeze for review
                  </Btn>
                )}
              </div>
            )}
          {(p.status === 'EXPIRED' || p.status === 'PAYMENT_NOT_FOUND') &&
            p.kind === 'deposit' &&
            realm === 'agent' && (
              <Btn secondary onClick={() => action('manual', p.id)}>
                Recover a verified late payment
              </Btn>
            )}
          {['PAYOUT_CLAIMED', 'FROZEN_FOR_REVIEW', 'RECOVERY_PENDING'].includes(
            p.status,
          ) &&
            isAgent && (
              <div className="info-box">
                <LockKeyhole size={18} />
                <span>
                  This payment is locked while confirmation or staff review is
                  pending.
                </span>
              </div>
            )}
          {p.reason && realm === 'backoffice' && (
            <Panel title="Recorded reason">
              <p className="padded">{p.reason}</p>
            </Panel>
          )}
          <h3 className="timeline-title">Activity timeline</h3>
          <ol className="timeline">
            {p.timeline
              .filter(
                (e) =>
                  realm === 'backoffice' ||
                  (!['Sara Mekonnen', 'Dawit Bekele'].includes(e.actor) &&
                    !/(frozen|evidence|review|restricted)/i.test(e.text)),
              )
              .map((e, i) => (
                <li key={i}>
                  <i />
                  <div>
                    <b>
                      {realm === 'player' &&
                      e.text.toLowerCase().includes('frozen')
                        ? 'Payment processing'
                        : e.text}
                    </b>
                    <span>
                      {e.actor} · {new Date(e.time).toLocaleTimeString('en-GB')}
                    </span>
                  </div>
                </li>
              ))}
          </ol>
          <ProviderControls p={p} />
        </div>
      </SheetContent>
    </Sheet>
  );
}

export function ActionDialog({
  operation,
  close,
}: {
  operation: { type: string; id?: string } | null;
  close: () => void;
}) {
  const { s, run, agent, realm, actor, nav, notice } = useDemo();
  const p = s.payments.find((p) => p.id === operation?.id);
  const type = operation?.type ?? '';
  const [amount, setAmount] = useState('');
  const [ref, setRef] = useState('');
  const [reason, setReason] = useState('');
  const [evidence, setEvidence] = useState('');
  const [mfa, setMfa] = useState('');
  const [checked, setChecked] = useState(false);
  const [method, setMethod] = useState('Telebirr');
  const [step, setStep] = useState(0);
  const [player, setPlayer] = useState('PL-1008');
  const [err, setErr] = useState('');
  const [proof, setProof] = useState('');
  useEffect(() => {
    setAmount(p ? String(p.amount / 100) : '2000');
    setRef('');
    setReason('');
    setEvidence('');
    setMfa('');
    setChecked(false);
    setMethod(p?.method ?? 'Telebirr');
    setStep(0);
    setPlayer('PL-1008');
    setErr('');
    setProof('');
  }, [operation?.type, operation?.id]);
  if (!operation) return null;
  const dual = type.startsWith('frozen-') || type === 'on-behalf';
  const titles: Record<string, string> = {
    confirm: 'Confirm received payment',
    custom: 'Confirm a different amount',
    pnf: 'Payment not found',
    start: 'Start processing withdrawal',
    claim: 'Record payout reference',
    issue: 'Report a withdrawal issue',
    'player-cancel': 'Cancel this withdrawal?',
    'staff-cancel': 'Cancel with a reason',
    freeze: 'Freeze for staff review',
    'on-behalf': 'Confirm on behalf of agent',
    'frozen-paid': 'Verified paid resolution',
    'frozen-redirect': 'Verified unpaid → Redirect',
    'frozen-cancel': 'Verified unpaid → Cancel',
    manual: 'New manual deposit',
    proof: 'Sample payment evidence',
  };
  const needsReason =
    ['pnf', 'issue', 'staff-cancel', 'freeze', 'manual'].includes(type) || dual;
  const needsRef = ['claim', 'frozen-paid', 'manual'].includes(type);
  const needsMFA = dual || type === 'manual';
  const needsAmount = ['custom', 'on-behalf', 'manual'].includes(type);
  const needCheck = [
    'confirm',
    'custom',
    'claim',
    'start',
    'issue',
    'player-cancel',
    'staff-cancel',
  ].includes(type);

  function submit() {
    setErr('');
    try {
      let cmd: Command = {
        type: '',
        id: p?.id,
        checked,
        reference: ref,
        proof,
        reason,
        amount: needsAmount ? cents(amount) : p?.amount,
        mfa,
        evidence,
      };
      if (type === 'manual') {
        if (player !== 'PL-1008') throw Error('Use sample player PL-1008.');
        cmd = {
          ...cmd,
          type: 'create',
          kind: 'manual',
          method,
          agent,
          checked,
          related: p?.id,
        };
      } else if (dual) {
        cmd = {
          ...cmd,
          type: 'propose',
          action: type === 'on-behalf' ? 'confirm' : type.split('-')[1],
        };
      } else if (type === 'issue') {
        if (!reason) throw Error('Choose an issue reason.');
        cmd.type = reason === 'Agent unable to pay' ? 'redirect' : 'cancel';
      } else if (type === 'player-cancel') {
        cmd.type = 'cancel';
        cmd.reason = 'Player requested cancellation';
        cmd.realm = 'player';
      } else if (type === 'staff-cancel') {
        cmd.type = 'cancel';
      } else cmd.type = type === 'custom' ? 'confirm' : type;
      if (needCheck && !checked)
        throw Error('Read and acknowledge the confirmation before continuing.');
      if (run(cmd, setErr)) {
        close();
        if (dual) nav('approvals', 'backoffice');
        if (type === 'manual') nav('manual', 'agent');
      }
    } catch (e) {
      setErr((e as Error).message);
    }
  }

  return (
    <Dialog open={!!operation} onOpenChange={(open) => !open && close()}>
      <DialogContent className="demo-dialog">
        <DialogTitle>{titles[type] ?? title(type)}</DialogTitle>
        <DialogDescription>
          {type === 'manual'
            ? 'Identify the player and record a verified payment.'
            : p
              ? `${p.id} · ${birr(p.amount)} · ${p.method}`
              : 'Sample-data workflow'}
        </DialogDescription>
        <div className="dialog-scroll">
          {type === 'proof' ? (
            <div className="sample-proof">
              <FileCheck size={42} />
              <h3>Fictional payment receipt</h3>
              <p>{p?.proof || 'sample-receipt.pdf'}</p>
              <dl className="summary-list">
                <div>
                  <dt>Amount</dt>
                  <dd>{birr(p?.amount ?? 0)}</dd>
                </div>
                <div>
                  <dt>Reference</dt>
                  <dd>{p?.externalRef ?? p?.payoutRef}</dd>
                </div>
                <div>
                  <dt>Payment method</dt>
                  <dd>{p?.method}</dd>
                </div>
              </dl>
              <p>For presentation only. No bank receipt has been verified.</p>
            </div>
          ) : (
            <>
              {type === 'manual' && (
                <>
                  <div className="wizard-progress">
                    <span>Step {step + 1} of 3</span>
                    <Progress value={((step + 1) / 3) * 100} />
                  </div>
                  {step === 0 ? (
                    <div className="form-stack">
                      <Field
                        label="Player ID"
                        value={player}
                        onChange={(e) => setPlayer(e.target.value)}
                        hint="Sample identity: PL-1008"
                      />
                      {player === 'PL-1008' && (
                        <div className="player-match">
                          <Avatar name="Abel Mekonnen" />
                          <div>
                            <b>Abel M.</b>
                            <small>PL-1008 · verified sample player</small>
                          </div>
                          <Badge value="ACTIVE" />
                        </div>
                      )}
                      <Tick checked={checked} onChange={setChecked}>
                        I verified this is the correct player.
                      </Tick>
                    </div>
                  ) : step === 1 ? (
                    <div className="form-stack">
                      <Field
                        label="Amount received (ETB)"
                        value={amount}
                        onChange={(e) => setAmount(e.target.value)}
                        inputMode="decimal"
                      />
                      <Picker
                        label="Manual deposit method"
                        value={method}
                        onChange={setMethod}
                        options={methods.slice(0, 3).map((m) => m.name)}
                      />
                      <Field
                        label="External payment reference"
                        value={ref}
                        onChange={(e) => setRef(e.target.value)}
                      />
                      <Field
                        label="Reason and payment details"
                        value={reason}
                        onChange={(e) => setReason(e.target.value)}
                        placeholder="Late payment received after the original request expired"
                      />
                      {p && (
                        <div className="info-box">
                          Recovery linked to {p.id}. The original request
                          remains {title(p.status)}.
                        </div>
                      )}
                      <button
                        className="text-link"
                        onClick={() => setProof('manual-payment-proof.pdf')}
                      >
                        <Upload size={15} />
                        {proof || 'Attach sample proof'}
                      </button>
                    </div>
                  ) : (
                    <div className="form-stack">
                      <dl className="summary-list">
                        <div>
                          <dt>Player</dt>
                          <dd>Abel M. · PL-1008</dd>
                        </div>
                        <div>
                          <dt>Received</dt>
                          <dd>ETB {amount}</dd>
                        </div>
                        <div>
                          <dt>Method</dt>
                          <dd>{method}</dd>
                        </div>
                        <div>
                          <dt>Reference</dt>
                          <dd>{ref}</dd>
                        </div>
                        <div>
                          <dt>Available after finality</dt>
                          <dd>
                            {birr(
                              available(s, agent).available -
                                Number(amount) * 100,
                            )}
                          </dd>
                        </div>
                      </dl>
                      <div className="info-box">
                        This debits your float and credits the player once the
                        demo provider confirms.
                      </div>
                      <MFA value={mfa} setValue={setMfa} />
                    </div>
                  )}
                </>
              )}
              {type !== 'manual' && (
                <>
                  <div
                    className={`info-box ${type === 'freeze' || type === 'pnf' ? 'warn' : ''}`}
                  >
                    <Info size={18} />
                    <span>
                      {type === 'confirm' || type === 'custom'
                        ? 'Verify the actual received amount in your payment account. The player is credited and your float is debited at provider finality.'
                        : type === 'pnf'
                          ? 'This releases the reservation and notifies the player. No money is credited. Keep the payment reference for investigation.'
                          : type === 'start'
                            ? 'Starting processing closes player cancellation. Pay only the fixed destination shown on this withdrawal.'
                            : type === 'claim'
                              ? 'Record the reference from the payout you made. Once claimed, ordinary cancellation and redirection are locked.'
                              : type === 'issue'
                                ? 'If you have already sent money, enter the payout reference instead. Choose the issue and review the resulting action.'
                                : type.includes('cancel')
                                  ? 'The player’s balance becomes available only after the provider confirms release.'
                                  : type === 'freeze'
                                    ? 'This locks the request for review. Staff must verify evidence and use one of three approved resolution paths.'
                                    : type === 'frozen-paid'
                                      ? 'Verified paid credits the agent’s float only at provider finality. A second staff member must approve this exact proposal.'
                                      : type === 'frozen-redirect'
                                        ? 'Verified unpaid reassigns to a new eligible agent. All prior assignees stay excluded; the player hold is retained.'
                                        : 'Evidence must show that the agent received the money. This confirmation debits the agent’s float and requires independent approval.'}
                    </span>
                  </div>
                  {needsAmount && (
                    <>
                      <Field
                        label="Actual received amount (ETB)"
                        value={amount}
                        onChange={(e) => setAmount(e.target.value)}
                        inputMode="decimal"
                      />
                      <div className="amount-chips">
                        <button onClick={() => setAmount('1800')}>
                          Try ETB 1,800
                        </button>
                        <button onClick={() => setAmount('2500')}>
                          Try ETB 2,500
                        </button>
                      </div>
                      <div className="impact-preview">
                        <span>
                          Requested <b>{birr(p!.amount)}</b>
                        </span>
                        <span>
                          Player credit <b>ETB {amount || '0'}</b>
                        </span>
                        <span>
                          Available after confirmation{' '}
                          <b>
                            {birr(
                              available(s, p!.agent).available +
                                p!.amount -
                                (Number(amount) || 0) * 100,
                            )}
                          </b>
                        </span>
                      </div>
                    </>
                  )}
                  {needsRef && (
                    <>
                      <Field
                        label={
                          type === 'claim' || type === 'frozen-paid'
                            ? 'Payout transaction reference'
                            : 'Payment reference'
                        }
                        value={ref}
                        onChange={(e) => setRef(e.target.value)}
                        placeholder="Enter a unique provider reference"
                      />
                      <button
                        className="text-link"
                        onClick={() =>
                          setRef(`OUTDEMO${s.counter}${s.payments.length}`)
                        }
                      >
                        Use a unique sample reference
                      </button>
                      <button
                        className="text-link"
                        onClick={() => setProof('sample-payout-proof.pdf')}
                      >
                        <Upload size={15} />
                        {proof || 'Attach sample payout proof'}
                      </button>
                    </>
                  )}
                  {needsReason &&
                    (type === 'issue' ? (
                      <>
                        <Picker
                          label="Withdrawal issue reason"
                          value={reason}
                          onChange={setReason}
                          options={[
                            { value: '', label: 'Select an issue' },
                            'Agent unable to pay',
                            'Invalid account number',
                            'Account holder name mismatch',
                            'Account not found',
                          ]}
                        />
                        {reason && (
                          <div className="impact-preview">
                            Resulting action:{' '}
                            <Badge
                              value={
                                reason === 'Agent unable to pay'
                                  ? 'REDIRECT'
                                  : 'CANCELLED'
                              }
                            />
                          </div>
                        )}
                      </>
                    ) : (
                      <Field
                        label="Reason"
                        value={reason}
                        onChange={(e) => setReason(e.target.value)}
                        placeholder="Explain the evidence and reason for this action"
                      />
                    ))}
                  {dual && (
                    <Field
                      label="Evidence summary"
                      value={evidence}
                      onChange={(e) => setEvidence(e.target.value)}
                      placeholder="Describe the verified receipt, bank record or investigation"
                      hint="At least 10 characters. Evidence is included in the independent reviewer’s proposal."
                    />
                  )}
                  {needsMFA && <MFA value={mfa} setValue={setMfa} />}
                  {needCheck && (
                    <Tick checked={checked} onChange={setChecked}>
                      {['issue', 'staff-cancel'].includes(type) &&
                      p?.status === 'PROCESSING'
                        ? 'I have NOT sent money for this withdrawal.'
                        : type === 'player-cancel'
                          ? 'I understand my balance is released after provider confirmation.'
                          : type === 'confirm'
                            ? 'I verified this exact amount arrived in my account.'
                            : type === 'custom'
                              ? 'I verified the actual received amount shown above.'
                              : type === 'claim'
                                ? 'I have sent the payout and checked this transaction reference.'
                                : 'I checked the account and understand the next step.'}
                    </Tick>
                  )}
                </>
              )}
              {err && (
                <div className="form-error" role="alert">
                  {err}
                </div>
              )}
              <p className="audit-note">
                <ShieldCheck size={14} />{' '}
                {dual ? 'Independent approval required. ' : ''}This action is
                recorded in the demo audit trail.
              </p>
            </>
          )}
        </div>
        <div className="button-row dialog-footer">
          <Btn secondary onClick={close}>
            {type === 'proof' ? 'Close' : 'Back to payment'}
          </Btn>
          {type !== 'proof' &&
            (type === 'manual' && step < 2 ? (
              <Btn
                disabled={step === 0 && (!checked || player !== 'PL-1008')}
                onClick={() => {
                  try {
                    if (step === 1) {
                      cents(amount);
                      if (ref.trim().length < 6 || !reason)
                        throw Error('Enter a reference and a reason.');
                    }
                    setErr('');
                    setStep((n) => n + 1);
                  } catch (e) {
                    setErr((e as Error).message);
                  }
                }}
              >
                Continue <ArrowRight size={15} />
              </Btn>
            ) : (
              <Btn onClick={submit}>
                {dual
                  ? 'Submit for independent review'
                  : type === 'manual'
                    ? 'Submit manual deposit'
                    : type === 'start'
                      ? 'Start processing'
                      : type.includes('cancel')
                        ? 'Request cancellation'
                        : type === 'claim'
                          ? 'Record payout'
                          : type === 'pnf'
                            ? 'Confirm payment not found'
                            : 'Confirm action'}
              </Btn>
            ))}
        </div>
      </DialogContent>
    </Dialog>
  );
}

export function MFA({
  value,
  setValue,
}: {
  value: string;
  setValue: (v: string) => void;
}) {
  return (
    <div className="mfa-field">
      <label>Demo verification code</label>
      <InputOTP
        maxLength={6}
        value={value}
        onChange={setValue}
        aria-label="Demo verification code"
      >
        <InputOTPGroup>
          {[0, 1, 2, 3, 4, 5].map((i) => (
            <InputOTPSlot key={i} index={i} />
          ))}
        </InputOTPGroup>
      </InputOTP>
      <small>
        Simulated MFA only. Enter{' '}
        <button onClick={() => setValue('123456')}>123456</button>.
      </small>
    </div>
  );
}
