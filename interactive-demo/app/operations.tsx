'use client';

import React, { useEffect, useState } from 'react';

import {
  Activity,
  ArrowUpRight,
  ArrowRight,
  CheckCircle2,
  Clock,
  CreditCard,
  Download,
  FileText,
  Globe,
  Info,
  LockKeyhole,
  Play,
  Plus,
  RefreshCw,
  ShieldCheck,
  Users,
  Wallet,
  Send,
} from 'lucide-react';

import {
  Dialog,
  DialogContent,
  DialogTitle,
  DialogDescription,
} from '@/components/ui/dialog';

import { Switch } from '@/components/ui/switch';

import {
  useDemo,
  Btn,
  Picker,
  Field,
  Tick,
  Panel,
  Badge,
  Avatar,
  DataTable,
  SearchBox,
  Stat,
  Empty,
  download,
} from '@/lib/demo-context';

import {
  available,
  birr,
  money,
  cents,
  title,
  log,
  type RecordRow,
} from '@/lib/demo-engine';

import { screens, menus, scenarios } from '@/lib/demo-catalog';

import { MFA } from './journeys';

export function Management() {
  const { s, setS, page, realm, actor, notice } = useDemo();
  const screen = screens.find((x) => x.id === page)!;
  const key = `${realm === 'platform' ? 'platform' : 'tenant'}:${page}`;
  const rows =
    s.records[key] ??
    (realm === 'platform' && page === 'risk'
      ? [
          {
            id: 'CL-101',
            name: 'Cross-tenant reference cluster',
            detail: '2 tenants · aggregate signal only',
            status: 'HIGH',
            value: '3 matching references',
          },
          {
            id: 'CL-102',
            name: 'Account-token reuse',
            detail: '2 tenants · no player details exposed',
            status: 'IN_REVIEW',
            value: '2 matching tokens',
          },
        ]
      : realm === 'platform' && page === 'users'
        ? [
            {
              id: 'SA-01',
              name: 'Platform administrator',
              detail: 'SaaS realm · WebAuthn enrolled',
              status: 'ACTIVE',
              value: 'Platform administration',
            },
            {
              id: 'SA-02',
              name: 'Platform auditor',
              detail: 'SaaS realm · WebAuthn enrolled',
              status: 'ACTIVE',
              value: 'Read-only audit',
            },
          ]
        : (screen.rows ?? []));
  const [q, setQ] = useState('');
  const [edit, setEdit] = useState<RecordRow | null>(null);
  const [note, setNote] = useState('');
  const [error, setError] = useState('');
  const [step, setStep] = useState(0);
  useEffect(() => {
    setQ('');
    setEdit(null);
  }, [page]);
  const isLocked =
    !!screen.locked || ['hierarchy', 'permissions', 'protected'].includes(page);
  function save() {
    if (!edit) return;
    if (!edit.name.trim() || !note.trim()) {
      setError('Enter a name and a reason for this change.');
      return;
    }
    if (page === 'tenants' && step < 2) {
      setStep((n) => n + 1);
      return;
    }
    setS((st) => {
      const n = structuredClone(st);
      let next = { ...edit, note };
      if (!rows.some((r) => r.id === edit.id)) n.counter++;
      if (page === 'accounts' && rows.some((r) => r.id === edit.id)) {
        next = {
          ...next,
          id: `AC-${++n.counter}`,
          status: 'PENDING',
          detail: `${edit.detail} · new version of ${edit.id}`,
        };
      }
      n.records[key] = rows.some((r) => r.id === next.id)
        ? rows.map((r) => (r.id === next.id ? next : r))
        : [next, ...rows];
      if (page === 'routing' && edit.id === 'RT-4') {
        const v = Number(edit.value);
        if (Number.isInteger(v) && v >= 0 && v <= 10)
          n.settings.maxRedirects = v.toString();
      }
      if (page === 'branding' && edit.id === 'BR-1')
        n.settings.tenantName = edit.name;
      if (page === 'methods')
        n.settings[`method:${edit.name}`] = edit.status === 'ENABLED';
      log(n, `${screen.name} · ${next.id} · ${note}`, actor);
      return n;
    });
    notice(`${screen.name} updated · reason recorded`);
    setEdit(null);
    setError('');
  }

  return (
    <>
      <div className="section-note">
        <Info size={17} />
        {screen.description}
      </div>
      {screen.locked && (
        <div className="info-box">
          <LockKeyhole size={18} />
          <span>{screen.locked}</span>
        </div>
      )}
      <Panel>
        <div className="table-toolbar">
          <SearchBox value={q} onChange={setQ} />
          <span className="muted grow">
            {rows.length} records · sample configuration
          </span>
          <Btn
            secondary
            onClick={() =>
              download(`${page}-sample.csv`, [
                ['ID', 'Name', 'Details', 'Status', 'Value', 'Note'],
                ...rows.map((r) => [
                  r.id,
                  r.name,
                  r.detail,
                  r.status,
                  r.value,
                  r.note ?? '',
                ]),
              ])
            }
          >
            <Download size={15} /> Export
          </Btn>
          {screen.action && !isLocked && (
            <Btn
              onClick={() => {
                setNote('');
                setError('');
                setStep(0);
                setEdit(
                  page === 'tenants' || page === 'accounts' || page === 'users'
                    ? {
                        id: `${page.toUpperCase().slice(0, 2)}-${s.counter + 1}`,
                        name: '',
                        detail:
                          page === 'tenants'
                            ? 'Ethiopia · ETB · Africa/Addis_Ababa'
                            : '',
                        status:
                          page === 'accounts'
                            ? 'PENDING'
                            : page === 'tenants'
                              ? 'ONBOARDING'
                              : 'ACTIVE',
                        value: '',
                      }
                    : structuredClone(rows[0]),
                );
              }}
            >
              <Plus size={15} />
              {screen.action}
            </Btn>
          )}
        </div>
        <DataTable
          heads={['Name / reference', 'Details', 'Status', 'Value', '']}
          rows={rows
            .filter((r) =>
              Object.values(r)
                .join(' ')
                .toLowerCase()
                .includes(q.toLowerCase()),
            )
            .map((r) => [
              <div className="table-label">
                <b>{r.name}</b>
                <small>{r.id}</small>
              </div>,
              r.detail,
              <Badge value={r.status} />,
              r.value,
              <button
                className="text-link"
                onClick={() => {
                  setEdit({ ...r });
                  setNote('');
                  setError('');
                  setStep(0);
                }}
              >
                {isLocked ? 'View' : 'Manage'}
                <ArrowUpRight size={14} />
              </button>,
            ])}
        />
      </Panel>
      <Dialog open={!!edit} onOpenChange={(v) => !v && setEdit(null)}>
        <DialogContent className="demo-dialog">
          <DialogTitle>
            {page === 'tenants' && !rows.some((r) => r.id === edit?.id)
              ? `Onboard tenant · step ${step + 1} of 3`
              : screen.name + ' · ' + (isLocked ? 'record' : 'manage')}
          </DialogTitle>
          <DialogDescription>{edit?.id} · sample data only</DialogDescription>
          {edit && (
            <div className="form-stack">
              <Field
                label={page === 'tenants' ? 'Tenant name' : 'Name / label'}
                value={edit.name}
                disabled={isLocked}
                onChange={(e) => setEdit({ ...edit, name: e.target.value })}
              />
              <Field
                label="Details"
                value={edit.detail}
                disabled={isLocked}
                onChange={(e) => setEdit({ ...edit, detail: e.target.value })}
              />
              <Field
                label="Value / configuration"
                value={edit.value}
                disabled={isLocked || page === 'reasons'}
                onChange={(e) => setEdit({ ...edit, value: e.target.value })}
              />
              {isLocked ? (
                <>
                  <Badge value={edit.status} />
                  <p>{edit.note || screen.locked || screen.description}</p>
                </>
              ) : (
                <>
                  <Picker
                    label="Record status"
                    value={edit.status}
                    onChange={(v) => setEdit({ ...edit, status: v })}
                    options={[
                      ...new Set([
                        edit.status,
                        ...(page === 'accounts'
                          ? ['PENDING', 'APPROVED', 'DISABLED']
                          : page === 'tenants'
                            ? ['ONBOARDING', 'ACTIVE', 'SUSPENDED']
                            : page === 'methods'
                              ? ['ENABLED', 'DISABLED', 'MAINTENANCE']
                              : page === 'risk'
                                ? [
                                    'OPEN',
                                    'IN_REVIEW',
                                    'CONFIRMED',
                                    'DISMISSED',
                                  ]
                                : [
                                    'ACTIVE',
                                    'DISABLED',
                                    'IN_REVIEW',
                                    'COMPLETED',
                                  ]),
                      ]),
                    ]}
                  />
                  <Field
                    label="Reason / audit note"
                    value={note}
                    onChange={(e) => setNote(e.target.value)}
                    placeholder="Why is this change being made?"
                  />
                  {page === 'accounts' && (
                    <div className="info-box">
                      An edit creates a pending account version. Existing
                      payment snapshots remain unchanged.
                    </div>
                  )}
                  {page === 'tenants' && step > 0 && (
                    <div className="info-box">
                      <CheckCircle2 size={17} />
                      <span>
                        {step === 1
                          ? 'Currency ETB · timezone Africa/Addis_Ababa · 8 protected reasons seeded in this demo onboarding preview.'
                          : 'Review complete. Save to add the tenant to this sample registry. No production workspace is provisioned.'}
                      </span>
                    </div>
                  )}
                  {error && <div className="form-error">{error}</div>}
                  <Btn onClick={save}>
                    {page === 'tenants' && step < 2
                      ? 'Continue'
                      : page === 'accounts'
                        ? 'Submit account version'
                        : 'Save changes'}
                  </Btn>
                </>
              )}
            </div>
          )}
        </DialogContent>
      </Dialog>
    </>
  );
}

export function Agents() {
  const { s, setS, actor, notice } = useDemo();
  const [q, setQ] = useState('');
  const [id, setId] = useState('');
  const [status, setStatus] = useState('');
  const [reason, setReason] = useState('');
  const a = s.agents.find((a) => a.id === id);
  return (
    <>
      <div className="stats-grid">
        <Stat
          label="Total agents"
          value={String(s.agents.length)}
          note="Fictional agent network"
          icon={Users}
        />
        <Stat
          label="Online now"
          value={String(s.agents.filter((a) => a.presence).length)}
          note="Available for new assignments"
          icon={Activity}
        />
        <Stat
          label="Network float"
          value={birr(s.agents.reduce((n, a) => n + a.balance, 0))}
          note="Agent ledger balances"
          icon={Wallet}
        />
        <Stat
          label="Available network float"
          value={birr(
            s.agents.reduce((n, a) => n + available(s, a.id).available, 0),
          )}
          note="After reservations and holds"
          icon={ShieldCheck}
        />
      </div>
      <Panel title="Agent network">
        <div className="table-toolbar">
          <SearchBox value={q} onChange={setQ} />
        </div>
        <DataTable
          heads={[
            'Agent',
            'Location',
            'Lifecycle',
            'Presence',
            'Available now',
            '',
          ]}
          rows={s.agents
            .filter((a) => a.name.toLowerCase().includes(q.toLowerCase()))
            .map((a) => [
              <div className="person">
                <Avatar name={a.name} />
                <div>
                  <b>{a.name}</b>
                  <small>
                    AG-{a.id.toUpperCase()} · Rank #{a.rank}
                  </small>
                </div>
              </div>,
              a.location,
              <Badge value={a.status} />,
              <Badge value={a.presence ? 'ACTIVE' : 'BUSY'} />,
              <b>{birr(available(s, a.id).available)}</b>,
              <Btn
                secondary
                onClick={() => {
                  setId(a.id);
                  setStatus(a.status);
                  setReason('');
                }}
              >
                View agent
              </Btn>,
            ])}
        />
      </Panel>
      <Dialog open={!!a} onOpenChange={(v) => !v && setId('')}>
        <DialogContent className="demo-dialog">
          <DialogTitle>{a?.name}</DialogTitle>
          <DialogDescription>
            Profile, lifecycle and float · sample identity
          </DialogDescription>
          {a && (
            <>
              <dl className="summary-list">
                {Object.entries(available(s, a.id)).map(([k, v]) => (
                  <div key={k}>
                    <dt>
                      {k === 'reserved'
                        ? 'Reserved for assigned deposits'
                        : k === 'locked'
                          ? 'Locked pending confirmation'
                          : k === 'available'
                            ? 'Available now'
                            : 'Balance'}
                    </dt>
                    <dd>{birr(v)}</dd>
                  </div>
                ))}
              </dl>
              <Picker
                label="Agent lifecycle status"
                value={status}
                onChange={setStatus}
                options={[
                  'ACTIVE',
                  'PROBATION',
                  'SUSPENDED',
                  'BLOCKED',
                  'RISK_FROZEN',
                ]}
              />
              <Field
                label="Lifecycle change reason"
                value={reason}
                onChange={(e) => setReason(e.target.value)}
                placeholder="Document the reason for this change"
              />
              <Btn
                onClick={() => {
                  if (!reason.trim()) {
                    notice('Enter a lifecycle change reason.');
                    return;
                  }
                  setS((st) => {
                    const n = structuredClone(st);
                    const ag = n.agents.find((x) => x.id === a.id)!;
                    ag.status = status;
                    if (status !== 'ACTIVE') ag.presence = false;
                    if (
                      ['BLOCKED', 'RISK_FROZEN', 'SUSPENDED'].includes(status)
                    ) {
                      n.payments
                        .filter(
                          (p) => p.agent === a.id && p.kind === 'withdrawal',
                        )
                        .forEach((p) => {
                          if (p.status === 'PROCESSING') {
                            p.status = 'FROZEN_FOR_REVIEW';
                            p.version++;
                            p.timeline.push({
                              time: new Date().toISOString(),
                              actor,
                              text: 'Agent restricted during processing · frozen for review',
                            });
                          } else if (p.status === 'AGENT_ASSIGNED') {
                            p.priorAgents.push(a.id);
                            const next = n.agents.find(
                              (x) =>
                                x.status === 'ACTIVE' &&
                                x.presence &&
                                !p.priorAgents.includes(x.id),
                            );
                            p.status = next
                              ? 'AGENT_ASSIGNED'
                              : 'CANCEL_PENDING';
                            if (next) p.agent = next.id;
                            p.version++;
                            p.timeline.push({
                              time: new Date().toISOString(),
                              actor,
                              text: 'Agent restricted before processing · safely reassigned or release requested',
                            });
                          }
                        });
                    }
                    log(n, `${a.name} · lifecycle ${status}: ${reason}`, actor);
                    return n;
                  });
                  notice(
                    'Agent lifecycle updated; existing deposit assignments retained',
                  );
                  setId('');
                }}
              >
                Save lifecycle change
              </Btn>
            </>
          )}
        </DialogContent>
      </Dialog>
    </>
  );
}

export function Approvals() {
  const { s, actor, run, detail } = useDemo();
  const [mfa, setMfa] = useState('');
  const pending = s.approvals.filter((a) => a.status === 'PENDING');
  return (
    <>
      <div className="info-box">
        <ShieldCheck size={19} />
        <span>
          Acting as <b>{actor}</b>. The maker cannot approve their own proposal.
          Use the reviewer selector in the header to switch between Sara and
          Dawit.
        </span>
      </div>
      {pending.length ? (
        <div className="approval-list">
          {pending.map((a) => (
            <Panel
              key={a.id}
              title={`${a.id} · ${a.payment}`}
              action={<Badge value={a.status} />}
            >
              <div className="padded form-stack">
                <dl className="summary-list">
                  <div>
                    <dt>Proposed by</dt>
                    <dd>{a.maker}</dd>
                  </div>
                  <div>
                    <dt>Resolution</dt>
                    <dd>{title(a.action)}</dd>
                  </div>
                  <div>
                    <dt>Amount</dt>
                    <dd>
                      {birr(
                        a.amount ??
                          s.payments.find((p) => p.id === a.payment)!.amount,
                      )}
                    </dd>
                  </div>
                  <div>
                    <dt>Payment version</dt>
                    <dd>v{a.version}</dd>
                  </div>
                  {a.reference && (
                    <div>
                      <dt>Payout reference</dt>
                      <dd>{a.reference}</dd>
                    </div>
                  )}
                </dl>
                <div className="evidence-note">
                  <b>Submitted evidence</b>
                  <p>{a.evidence}</p>
                </div>
                <MFA value={mfa} setValue={setMfa} />
                {a.maker === actor && (
                  <div className="form-error">
                    Self-approval blocked. Select a different reviewer above.
                  </div>
                )}
                <div className="button-row">
                  <Btn
                    disabled={a.maker === actor}
                    onClick={() => run({ type: 'approve', id: a.id, mfa })}
                  >
                    Approve exact proposal
                  </Btn>
                  <Btn
                    secondary
                    disabled={a.maker === actor}
                    onClick={() =>
                      run({
                        type: 'reject',
                        id: a.id,
                        mfa,
                        reason: 'Independent review: evidence insufficient',
                      })
                    }
                  >
                    Reject proposal
                  </Btn>
                  <button
                    className="text-link"
                    onClick={() => detail(a.payment)}
                  >
                    View payment
                  </button>
                </div>
              </div>
            </Panel>
          ))}
        </div>
      ) : (
        <Panel>
          <Empty
            title="Your review queue is clear"
            text="Propose a frozen withdrawal resolution or an on-behalf deposit confirmation to start an independent review."
          />
        </Panel>
      )}
      <Panel title="Review history">
        <DataTable
          heads={['Approval', 'Payment', 'Maker', 'Action', 'Outcome']}
          rows={s.approvals
            .filter((a) => a.status !== 'PENDING')
            .map((a) => [
              a.id,
              a.payment,
              a.maker,
              title(a.action),
              <Badge value={a.status} />,
            ])}
        />
      </Panel>
    </>
  );
}

export function Finance() {
  const { s, setS, realm, actor, agent, page, notice, nav } = useDemo();
  const [selected, setSelected] = useState(agent);
  const [open, setOpen] = useState(false);
  const [kind, setKind] = useState('Top-up');
  const [amount, setAmount] = useState('5000');
  const [target, setTarget] = useState('a2');
  const [ref, setRef] = useState('');
  const [note, setNote] = useState('');
  const [mfa, setMfa] = useState('');
  const [checked, setChecked] = useState(false);
  const [error, setError] = useState('');
  const [stage, setStage] = useState(0);
  useEffect(() => {
    setSelected(agent);
  }, [agent]);
  const owner = realm === 'agent' ? agent : selected;
  const f = available(s, owner);
  const requests = s.records.funding ?? [];
  const transfers = s.records.transfers ?? [];

  function submit() {
    try {
      const n = cents(amount);
      if (!note.trim() || mfa !== '123456' || !checked)
        throw Error(
          'Add a reason, acknowledge the preview and enter demo MFA 123456.',
        );
      if (page === 'transfers') {
        if (s.settings.paused)
          throw Error('Transfers are paused by emergency controls.');
        if (owner !== 'a1' || !['a2', 'a3'].includes(target))
          throw Error(
            'Only Hana can transfer to her direct children in this sample hierarchy.',
          );
        if (n > f.available) throw Error('Insufficient available float.');
        if (
          s.agents.find((a) => a.id === owner)!.status !== 'ACTIVE' ||
          s.agents.find((a) => a.id === target)!.status !== 'ACTIVE'
        )
          throw Error('Both agents must be active.');
      } else {
        if (!ref.trim()) throw Error('Enter the external funding reference.');
        if (
          requests.some(
            (r) =>
              r.owner === owner &&
              r.kind === kind &&
              !['EXECUTED', 'REJECTED', 'WITHDRAWN'].includes(r.status),
          )
        )
          throw Error('One open request per funding kind is allowed.');
        if (requests.some((r) => r.reference === ref.trim()))
          throw Error('This funding reference has already been used.');
        if (kind === 'Cash-out' && n > f.available)
          throw Error('Insufficient available float for cash-out.');
      }
      setS((st) => {
        const next = structuredClone(st);
        const id = `${page === 'transfers' ? 'FT' : 'FR'}-${++next.counter}`;
        if (page === 'transfers') {
          const from = next.agents.find((a) => a.id === owner)!;
          const to = next.agents.find((a) => a.id === target)!;
          from.balance -= n;
          to.balance += n;
          next.ledger.unshift(
            {
              id: `LE-${++next.counter}`,
              agent: owner,
              type: 'Transfer sent',
              amount: -n,
              balance: from.balance,
              ref: id,
              time: new Date().toISOString(),
            },
            {
              id: `LE-${++next.counter}`,
              agent: target,
              type: 'Transfer received',
              amount: n,
              balance: to.balance,
              ref: id,
              time: new Date().toISOString(),
            },
          );
          next.records.transfers = [
            {
              id,
              name: `${from.name} → ${to.name}`,
              detail: note,
              status: 'POSTED',
              value: birr(n),
              amount: String(n),
              owner,
              target,
            },
            ...(next.records.transfers ?? []),
          ];
        } else
          next.records.funding = [
            {
              id,
              name: kind,
              kind,
              detail: note,
              status: 'SUBMITTED',
              value: birr(n),
              amount: String(n),
              owner,
              maker: actor,
              reference: ref.trim(),
              reviewer: '',
              approver: '',
            },
            ...(next.records.funding ?? []),
          ];
        log(
          next,
          `${id} · ${page === 'transfers' ? 'Balanced transfer posted' : kind + ' funding request submitted'} · ${note}`,
          actor,
        );
        return next;
      });
      setOpen(false);
      notice(
        page === 'transfers'
          ? 'Transfer posted · both ledger entries recorded'
          : 'Funding request submitted · float is unchanged',
      );
    } catch (e) {
      setError((e as Error).message);
    }
  }

  function fundingAction(r: RecordRow, action: string) {
    try {
      if (
        ['review', 'approve', 'reject', 'execute'].includes(action) &&
        realm !== 'backoffice'
      )
        throw Error('Switch to the tenant backoffice for finance review.');
      if (action === 'approve' && (r.reviewer === actor || r.maker === actor))
        throw Error(
          'Approval requires a staff member other than the maker and reviewer. Switch reviewer in the header.',
        );
      if (['approve', 'execute'].includes(action) && mfa !== '123456')
        throw Error(
          'Enter demo MFA 123456 before financial approval or execution.',
        );
      const expected: Record<string, string[]> = {
        review: ['SUBMITTED'],
        approve: ['REVIEWING'],
        reject: ['SUBMITTED', 'REVIEWING'],
        execute: ['APPROVED'],
        withdraw: ['SUBMITTED', 'REVIEWING', 'APPROVED'],
      };
      if (!expected[action]?.includes(r.status))
        throw Error('The request state has changed.');
      if (action === 'withdraw' && (realm !== 'agent' || r.owner !== agent))
        throw Error('Only the requesting agent can withdraw this request.');
      const n = Number(r.amount);
      if (
        action === 'execute' &&
        (s.settings.paused ||
          (r.kind === 'Cash-out' && n > available(s, r.owner!).available))
      )
        throw Error(
          'Execution blocked by a pause or insufficient available float.',
        );
      setS((st) => {
        const next = structuredClone(st);
        const req = next.records.funding.find((x) => x.id === r.id)!;
        req.status = (
          {
            review: 'REVIEWING',
            approve: 'APPROVED',
            reject: 'REJECTED',
            execute: 'EXECUTED',
            withdraw: 'WITHDRAWN',
          } as Record<string, string>
        )[action];
        if (action === 'review') req.reviewer = actor;
        if (action === 'approve') req.approver = actor;
        if (action === 'execute') {
          const a = next.agents.find((a) => a.id === r.owner)!;
          const signed = r.kind === 'Cash-out' ? -n : n;
          a.balance += signed;
          next.ledger.unshift({
            id: `LE-${++next.counter}`,
            agent: a.id,
            type: `Funding ${r.kind}`,
            amount: signed,
            balance: a.balance,
            ref: r.id,
            time: new Date().toISOString(),
          });
        }
        log(next, `${r.id} · funding ${action}`, actor);
        return next;
      });
      notice(`Funding ${action} recorded`);
    } catch (e) {
      notice((e as Error).message);
    }
  }

  return (
    <>
      {realm === 'backoffice' && (
        <div className="table-toolbar">
          <span>Agent</span>
          <Picker
            label="Select float owner"
            value={selected}
            onChange={setSelected}
            options={s.agents.map((a) => ({ value: a.id, label: a.name }))}
          />
        </div>
      )}
      <div className="stats-grid">
        <Stat
          label="Balance"
          value={birr(f.balance)}
          note="Posted agent ledger balance"
          icon={Wallet}
        />
        <Stat
          label="Reserved for assigned deposits"
          value={birr(f.reserved)}
          note="Routing exposure · no debit yet"
          icon={Clock}
        />
        <Stat
          label="Locked pending confirmation"
          value={birr(f.locked)}
          note="Awaiting provider finality"
          icon={LockKeyhole}
        />
        <Stat
          label="Available now"
          value={birr(f.available)}
          note="Balance − reserved − locked"
          icon={CheckCircle2}
        />
      </div>
      {page === 'float' ? (
        <Panel
          title="Float ledger"
          action={
            <Btn
              secondary
              onClick={() =>
                download('agent-float-ledger.csv', [
                  ['Entry', 'Type', 'Amount ETB', 'Balance ETB', 'Reference'],
                  ...s.ledger
                    .filter((l) => l.agent === owner)
                    .map((l) => [
                      l.id,
                      l.type,
                      money(l.amount),
                      money(l.balance),
                      l.ref,
                    ]),
                ])
              }
            >
              <Download size={15} /> Export statement
            </Btn>
          }
        >
          <DataTable
            heads={['Entry', 'Type', 'Reference', 'Movement', 'Balance after']}
            rows={s.ledger
              .filter((l) => l.agent === owner)
              .map((l) => [
                l.id,
                l.type,
                l.ref,
                <b className={l.amount >= 0 ? 'positive' : 'negative'}>
                  {l.amount >= 0 ? '+' : ''}
                  {birr(l.amount)}
                </b>,
                birr(l.balance),
              ])}
          />
          <div className="padded muted">
            The opening row is a seeded snapshot. New demo operations append
            signed ledger entries. Pending withdrawals do not increase
            Available.
          </div>
        </Panel>
      ) : page === 'funding' ? (
        <>
          <Panel
            title="Funding requests"
            action={
              <Btn
                onClick={() => {
                  if (realm !== 'agent') {
                    nav('funding', 'agent');
                    notice('Funding requests originate in the agent portal.');
                    return;
                  }
                  setOpen(true);
                  setError('');
                  setStage(0);
                  setMfa('');
                  setChecked(false);
                }}
              >
                <Plus size={15} /> Request funding
              </Btn>
            }
          >
            <DataTable
              heads={[
                'Request',
                'Kind / agent',
                'Reference',
                'Amount',
                'Status',
                'Next action',
              ]}
              rows={requests
                .filter((r) => realm !== 'agent' || r.owner === agent)
                .map((r) => [
                  r.id,
                  <div className="table-label">
                    <b>{r.name}</b>
                    <small>
                      {s.agents.find((a) => a.id === r.owner)?.name}
                    </small>
                  </div>,
                  r.reference,
                  r.value,
                  <Badge value={r.status} />,
                  <div className="button-row">
                    {realm === 'backoffice' && (
                      <>
                        {r.status === 'SUBMITTED' && (
                          <Btn
                            secondary
                            onClick={() => fundingAction(r, 'review')}
                          >
                            Claim review
                          </Btn>
                        )}
                        {r.status === 'REVIEWING' && (
                          <Btn
                            secondary
                            onClick={() => fundingAction(r, 'approve')}
                          >
                            Approve
                          </Btn>
                        )}
                        {r.status === 'APPROVED' && (
                          <Btn onClick={() => fundingAction(r, 'execute')}>
                            Execute
                          </Btn>
                        )}
                        {['SUBMITTED', 'REVIEWING'].includes(r.status) && (
                          <button
                            className="text-link"
                            onClick={() => fundingAction(r, 'reject')}
                          >
                            Reject
                          </button>
                        )}
                      </>
                    )}
                    {realm === 'agent' &&
                      !['EXECUTED', 'REJECTED', 'WITHDRAWN'].includes(
                        r.status,
                      ) && (
                        <Btn
                          secondary
                          onClick={() => fundingAction(r, 'withdraw')}
                        >
                          Withdraw request
                        </Btn>
                      )}
                  </div>,
                ])}
            />
          </Panel>
          {realm === 'backoffice' && (
            <Panel title="Finance verification">
              <div className="padded form-stack">
                <p>
                  Acting as {actor}. The reviewer cannot approve the same
                  request. Switch to the other reviewer in the header after
                  claiming review.
                </p>
                <MFA value={mfa} setValue={setMfa} />
              </div>
            </Panel>
          )}
        </>
      ) : (
        <Panel
          title="Parent–child transfers"
          action={
            <Btn
              disabled={owner !== 'a1'}
              onClick={() => {
                setOpen(true);
                setError('');
                setStage(0);
                setMfa('');
                setChecked(false);
              }}
            >
              <Plus size={15} /> New transfer
            </Btn>
          }
        >
          <div className="padded muted">
            Hana may send float to direct children Dawit and Meron. Gross
            transfers are internal movements, excluded from funding totals and
            revenue.
          </div>
          <DataTable
            heads={['Transfer', 'From → to', 'Amount', 'Status', 'Note']}
            rows={transfers
              .filter(
                (r) =>
                  realm !== 'agent' || r.owner === agent || r.target === agent,
              )
              .map((r) => [
                r.id,
                r.name,
                r.value,
                <Badge value={r.status} />,
                r.detail,
              ])}
          />
        </Panel>
      )}
      <Dialog open={open} onOpenChange={setOpen}>
        <DialogContent className="demo-dialog">
          <DialogTitle>
            {page === 'transfers' ? 'Transfer float' : 'Funding request'} ·{' '}
            {stage === 0 ? 'Details' : 'Review'}
          </DialogTitle>
          <DialogDescription>
            Sample operation · {s.agents.find((a) => a.id === owner)?.name}
          </DialogDescription>
          <div className="form-stack">
            {stage === 0 ? (
              <>
                {page === 'transfers' ? (
                  <Picker
                    label="Direct child recipient"
                    value={target}
                    onChange={setTarget}
                    options={s.agents
                      .filter((a) => ['a2', 'a3'].includes(a.id))
                      .map((a) => ({ value: a.id, label: a.name }))}
                  />
                ) : (
                  <Picker
                    label="Funding kind"
                    value={kind}
                    onChange={setKind}
                    options={['Top-up', 'Cash-out']}
                  />
                )}
                <Field
                  label="Amount (ETB)"
                  value={amount}
                  onChange={(e) => setAmount(e.target.value)}
                  inputMode="decimal"
                />
                {page !== 'transfers' && (
                  <Field
                    label="External funding reference"
                    value={ref}
                    onChange={(e) => setRef(e.target.value)}
                    placeholder="FUND-DEMO-001"
                  />
                )}
                <Field
                  label="Reason / evidence note"
                  value={note}
                  onChange={(e) => setNote(e.target.value)}
                />
                <Btn
                  onClick={() => {
                    try {
                      cents(amount);
                      setError('');
                      setStage(1);
                    } catch (e) {
                      setError((e as Error).message);
                    }
                  }}
                >
                  Review request <ArrowRight size={15} />
                </Btn>
              </>
            ) : (
              <>
                <dl className="summary-list">
                  <div>
                    <dt>Amount</dt>
                    <dd>ETB {amount}</dd>
                  </div>
                  <div>
                    <dt>Action</dt>
                    <dd>
                      {page === 'transfers'
                        ? 'Send float to ' +
                          s.agents.find((a) => a.id === target)?.name
                        : kind}
                    </dd>
                  </div>
                  <div>
                    <dt>Available impact</dt>
                    <dd>
                      {page === 'transfers'
                        ? `− ETB ${amount}`
                        : 'No change until EXECUTED'}
                    </dd>
                  </div>
                </dl>
                <MFA value={mfa} setValue={setMfa} />
                <Tick checked={checked} onChange={setChecked}>
                  I checked the amount and understand the balance impact.
                </Tick>
                <div className="button-row">
                  <Btn secondary onClick={() => setStage(0)}>
                    Back
                  </Btn>
                  <Btn onClick={submit}>
                    {page === 'transfers'
                      ? 'Confirm transfer'
                      : 'Submit request'}
                  </Btn>
                </div>
              </>
            )}
            {error && <div className="form-error">{error}</div>}
          </div>
        </DialogContent>
      </Dialog>
    </>
  );
}

export function Reports() {
  const { s } = useDemo();
  const [basis, setBasis] = useState('Provider finality');
  const [day, setDay] = useState('2026-09-05 · FINAL');
  const [rev, setRev] = useState('Revision 2 (current)');
  const isCurrent = day.includes('09-06'),
    zero = day.includes('09-04');
  const rows = zero
    ? []
    : isCurrent
      ? s.payments.filter(
          (p) =>
            p.kind !== 'manual' &&
            (basis === 'Request creation' || p.status === 'CONFIRMED'),
        )
      : [1, 2, 3, 4, 5].map((n) => ({
          id: `WD-FIXTURE-${n}`,
          kind: 'withdrawal',
          amount: 200000,
          credited: undefined,
          status: n === 5 ? 'CANCELLED' : 'CONFIRMED',
          method: 'Telebirr',
        }));
  const requested = rows.reduce((n, p) => n + p.amount, 0);
  const confirmed = rows
    .filter((p) => p.status === 'CONFIRMED')
    .reduce((n, p) => n + (p.credited ?? p.amount), 0);
  return (
    <>
      <div className="table-toolbar report-controls">
        <Picker
          label="Statement day"
          value={day}
          onChange={setDay}
          options={[
            '2026-09-06 · OPEN',
            '2026-09-05 · FINAL',
            '2026-09-04 · FINAL (zero activity)',
            '2026-09-03 · CLOSING',
          ]}
        />
        <Picker
          label="Report time basis"
          value={basis}
          onChange={setBasis}
          options={['Provider finality', 'Request creation']}
        />
        <Picker
          label="Statement revision"
          value={rev}
          onChange={setRev}
          options={['Revision 2 (current)', 'Revision 1 (superseded)']}
        />
        <Btn
          secondary
          disabled={day.includes('CLOSING')}
          onClick={() =>
            download('lalapay-statement.csv', [
              ['Lalapay sample statement', day, rev],
              ['Timezone', 'Africa/Addis_Ababa'],
              ['Date basis', basis],
              ['Source', 'Player requests; manual deposits excluded'],
              ['Currency', 'ETB'],
              ['Reference', 'Status', 'Requested ETB', 'Confirmed ETB'],
              ...rows.map((p) => [
                p.id,
                p.status,
                money(p.amount),
                p.status === 'CONFIRMED'
                  ? money(p.credited ?? p.amount)
                  : '0.00',
              ]),
            ])
          }
        >
          <Download size={15} />
          {isCurrent ? 'Export provisional' : 'Download statement'}
        </Btn>
      </div>
      <div className="info-box">
        <Info size={18} />
        <span>
          {day.includes('CLOSING')
            ? 'Still closing: provider completeness is uncertain. Final export is unavailable; support case OPS-102 is open.'
            : isCurrent
              ? 'OPEN · provisional sample data. This is not a final statement.'
              : zero
                ? 'FINAL · valid zero-activity artifact, with zero-valued totals.'
                : rev.includes('superseded')
                  ? 'SUPERSEDED · prior saved revision retained for comparison. Revision 2 corrected the display label; wallet operations were not repeated.'
                  : 'FINAL · revision 2 supersedes revision 1. Published 6 September 2026, 02:00 EAT. Correction does not repeat a wallet operation.'}
        </span>
      </div>
      <div className="stats-grid">
        <Stat
          label="Requested amount"
          value={birr(requested)}
          note="Request creation basis"
          icon={FileText}
        />
        <Stat
          label="Confirmed amount"
          value={birr(confirmed)}
          note="Provider finality basis"
          icon={CheckCircle2}
        />
        <Stat
          label="Cancelled amount"
          value={birr(
            rows
              .filter((p) => p.status === 'CANCELLED')
              .reduce((n, p) => n + p.amount, 0),
          )}
          note="Terminal cancellation events"
          icon={ArrowUpRight}
        />
        <Stat
          label="Statement status"
          value={
            day.includes('CLOSING') ? 'CLOSING' : isCurrent ? 'OPEN' : 'FINAL'
          }
          note="Currency ETB · persisted day boundary"
          icon={ShieldCheck}
        />
      </div>
      <Panel title="Daily statement">
        <div className="padded report-metadata">
          Source:{' '}
          {isCurrent
            ? 'Current demo workspace'
            : 'Canonical five-withdrawal sample'}{' '}
          · Basis: {basis} · Timezone: Africa/Addis_Ababa
          <br />
          UTC interval:{' '}
          {day.slice(0, 10) === '2026-09-05'
            ? '2026-09-04 21:00 → 2026-09-05 21:00'
            : 'Tenant-local day, 21:00 UTC previous day → 21:00 UTC selected day'}{' '}
          · [from, to) · Manual deposits and unfinalized exceptions remain
          separate.
        </div>
        {day.includes('CLOSING') ? (
          <Empty
            title="Still closing"
            text="The final statement will become available when completeness is proven."
          />
        ) : (
          <DataTable
            heads={['Reference', 'Status', 'Requested ETB', 'Confirmed ETB']}
            rows={rows.map((p) => [
              p.id,
              <Badge value={p.status} />,
              money(p.amount),
              p.status === 'CONFIRMED' ? money(p.credited ?? p.amount) : '0.00',
            ])}
          />
        )}
      </Panel>
    </>
  );
}

export function Settings() {
  const { s, setS, page, realm, actor, agent, notice, nav } = useDemo();
  const [reason, setReason] = useState('');
  const [confirmation, setConfirmation] = useState('');
  function setting(key: string, v: string | boolean) {
    setS((st) => {
      const n = structuredClone(st);
      n.settings[key] = v;
      log(n, `${page} · ${key}: ${String(v)}`, actor);
      return n;
    });
    notice('Saved to the demo workspace');
  }
  if (page === 'presence')
    return (
      <Panel title="Your availability">
        <div className="padded form-stack">
          <h2>
            {s.agents.find((a) => a.id === agent)?.presence
              ? 'You are active'
              : 'You are busy'}
          </h2>
          <p>
            Busy agents receive no new assignments. Existing deposit account
            snapshots and active work stay unchanged.
          </p>
          <Btn
            onClick={() => {
              const a = s.agents.find((a) => a.id === agent)!;
              if (a.status !== 'ACTIVE') {
                notice('This agent is not active.');
                return;
              }
              setS((st) => ({
                ...st,
                agents: st.agents.map((x) =>
                  x.id === agent ? { ...x, presence: !x.presence } : x,
                ),
                audit: [
                  {
                    time: new Date().toISOString(),
                    actor,
                    text: `Presence switched to ${a.presence ? 'Busy' : 'Active'}`,
                  },
                  ...st.audit,
                ],
              }));
            }}
          >
            {s.agents.find((a) => a.id === agent)?.presence
              ? 'Go busy'
              : 'Go active'}
          </Btn>
          <DataTable
            heads={['Time', 'Presence event']}
            rows={s.audit
              .filter((e) => e.actor === actor && /presence/i.test(e.text))
              .map((e) => [
                new Date(e.time).toLocaleTimeString('en-GB'),
                e.text,
              ])}
          />
        </div>
      </Panel>
    );
  if (page === 'notifications')
    return (
      <>
        <Panel title="Notification preferences">
          <div className="settings-rows">
            {[
              'Payment assigned',
              'Payment outcome',
              'SLA warning',
              'Funding update',
            ].map((label) => (
              <div key={label}>
                <div>
                  <b>{label}</b>
                  <p>In-app notifications for {label.toLowerCase()} events.</p>
                </div>
                <Switch
                  aria-label={label}
                  checked={s.settings[`notify:${label}`] !== false}
                  onCheckedChange={(v) => setting(`notify:${label}`, v)}
                />
              </div>
            ))}
            <div>
              <div>
                <b>Security & mandatory review alerts</b>
                <p>Required operational notifications cannot be disabled.</p>
              </div>
              <LockKeyhole size={18} />
            </div>
          </div>
        </Panel>
        <Panel
          title="Recent notifications"
          action={
            <Btn secondary onClick={() => setting('notificationsRead', true)}>
              Mark all read
            </Btn>
          }
        >
          <DataTable
            heads={['Notification', 'Actor', 'State']}
            rows={s.audit
              .slice(0, 10)
              .map((e) => [
                e.text,
                e.actor,
                <Badge value={s.settings.notificationsRead ? 'READ' : 'NEW'} />,
              ])}
          />
        </Panel>
      </>
    );

  if (page === 'telegram')
    return (
      <Panel title="Telegram connection">
        <div className="connection-panel">
          <div className="connection-icon">
            <Send size={34} />
          </div>
          <h2>
            {s.settings.telegram
              ? 'Sample Telegram connected'
              : 'Connect your Telegram'}
          </h2>
          <p>
            {s.settings.telegram
              ? '@hana_demo · Fictional connection stored in this browser.'
              : 'Simulate linking an account to receive agent payment notifications.'}
          </p>
          <Badge value={s.settings.telegram ? 'ACTIVE' : 'DISCONNECTED'} />
          <div className="code-preview">Demo link code: LALA-847291</div>
          <Btn onClick={() => setting('telegram', !s.settings.telegram)}>
            {s.settings.telegram
              ? 'Disconnect sample account'
              : 'Simulate successful connection'}
          </Btn>
          <small>This demo does not contact Telegram or send messages.</small>
        </div>
      </Panel>
    );

  if (page === 'impersonation')
    return (
      <Panel title="Enter a tenant workspace">
        <div className="padded form-stack">
          <div className="info-box">
            <ShieldCheck size={20} />
            Cross-tenant access is explicit and recorded. A banner stays visible
            while impersonating.
          </div>
          <Field label="Target tenant" value="Abay Gaming · TN-001" readOnly />
          <Field
            label="Reason for access"
            value={reason}
            onChange={(e) => setReason(e.target.value)}
            placeholder="Investigate a sample tenant support issue"
          />
          <Btn
            onClick={() => {
              if (reason.trim().length < 8) {
                notice('Describe the access reason in at least 8 characters.');
                return;
              }
              setS((st) => {
                const n = structuredClone(st);
                n.settings.impersonating = true;
                n.settings.impersonationReason = reason;
                log(
                  n,
                  `Entered sample Abay Gaming impersonation: ${reason}`,
                  actor,
                );
                return n;
              });
              nav('overview', 'backoffice');
            }}
          >
            Enter sample tenant session
          </Btn>
        </div>
      </Panel>
    );

  if (page === 'emergency')
    return (
      <Panel
        title={
          realm === 'platform'
            ? 'Platform emergency controls'
            : 'Tenant emergency controls'
        }
      >
        <div className="padded form-stack">
          <Badge value={s.settings.paused ? 'PAUSED' : 'ACTIVE'} />
          <h2>
            {s.settings.paused
              ? 'New payments are paused'
              : 'Payments are operating normally'}
          </h2>
          <div className="info-box">
            <ShieldCheck size={19} />
            <span>
              Scope:{' '}
              {realm === 'platform' ? 'all sample tenants' : 'Abay Gaming'} ·
              both directions. Existing frozen cases remain available for
              evidence-backed resolution. A pause never automatically cancels
              frozen withdrawals.
            </span>
          </div>
          <Field
            label="Reason"
            value={reason}
            onChange={(e) => setReason(e.target.value)}
            placeholder="Describe why payments should pause or resume"
          />
          <Field
            label={`Type ${s.settings.paused ? 'RESUME' : 'PAUSE'} to confirm`}
            value={confirmation}
            onChange={(e) => setConfirmation(e.target.value)}
          />
          <Btn
            danger={!s.settings.paused}
            onClick={() => {
              if (
                !reason.trim() ||
                confirmation !== (s.settings.paused ? 'RESUME' : 'PAUSE')
              ) {
                notice('Enter a reason and the exact confirmation word.');
                return;
              }
              setting('paused', !s.settings.paused);
              setReason('');
              setConfirmation('');
            }}
          >
            {s.settings.paused ? 'Resume new payments' : 'Pause new payments'}
          </Btn>
        </div>
      </Panel>
    );

  return (
    <Panel title="Feature controls">
      <div className="settings-rows">
        {[
          ['deposits', 'Player deposits', 'Allow new routed deposit requests.'],
          [
            'withdrawals',
            'Player withdrawals',
            'Allow new withdrawal requests.',
          ],
          [
            'customization',
            'Different-amount confirmation',
            'Allow verified received amounts to differ from the request.',
          ],
          [
            'manual',
            'Manual deposits',
            'Allow agents to record verified manual credits.',
          ],
        ].map(([key, label, desc]) => (
          <div key={key}>
            <div>
              <b>{label}</b>
              <p>{desc}</p>
            </div>
            <Switch
              checked={!!s.settings[key]}
              onCheckedChange={(v) => setting(key, v)}
              aria-label={label}
            />
          </div>
        ))}
      </div>
      <div className="padded info-box">
        In-flight requests keep their existing state. These are browser-local
        demo controls; production authorization and policy checks are simulated.
      </div>
    </Panel>
  );
}

export function Health({ compact = false }: { compact?: boolean }) {
  const { notice } = useDemo();
  const rows = [
    ['Demo provider', '124 ms response'],
    ['Database fixture', 'Local sample data'],
    ['Callback queue', '0 delayed callbacks'],
    ['Outbox', '0 pending events'],
    ['Realtime demo', 'Shared browser state'],
  ];
  const body = (
    <div className="health-rows">
      {rows.slice(0, compact ? 4 : 5).map(([name, detail]) => (
        <div key={name}>
          <span className="live-dot" />
          <div>
            <b>{name}</b>
            <small>{detail}</small>
          </div>
          <Badge value="HEALTHY" />
        </div>
      ))}
    </div>
  );
  return compact ? (
    body
  ) : (
    <>
      <div className="health-banner">
        <CheckCircle2 size={32} />
        <div>
          <h2>All demo systems operational</h2>
          <p>
            Illustrative health metrics · no production infrastructure is
            connected.
          </p>
        </div>
        <Btn
          secondary
          onClick={() =>
            notice('Demo health checks refreshed: all fixture services healthy')
          }
        >
          <RefreshCw size={16} /> Run checks
        </Btn>
      </div>
      <div className="two-columns">
        <Panel title="Service health">{body}</Panel>
        <Panel title="Operational thresholds">
          <DataTable
            heads={['Indicator', 'Sample value', 'Threshold']}
            rows={[
              ['Provider callback lag', '0 s', '30 s'],
              ['Queue backlog', '0', '100'],
              ['No-agent rate', '0.8%', '5%'],
              ['Frozen review escalation', 'P2 after 30 min', 'P1 after 2 h'],
            ]}
          />
        </Panel>
      </div>
    </>
  );
}

export function Commercial({ compact = false }: { compact?: boolean }) {
  const [source, setSource] = useState('Not configured');
  return (
    <Panel
      title="Commercial performance"
      action={
        <Picker
          label="Commercial data scenario"
          value={source}
          onChange={setSource}
          options={[
            'Not configured',
            'Available sample',
            'Stale',
            'Unavailable',
          ]}
        />
      }
    >
      <div className="padded">
        <div className="section-note">
          Billing and recurring contracts are separate from payment volume.
          Source:{' '}
          {source === 'Available sample'
            ? 'fictional invoices, receipts and contract fixture'
            : 'no live billing integration'}
          .
        </div>
        <div className="stats-grid">
          {[
            ['Billed fees', 'ETB 3,000.00', 'Invoice issuance basis'],
            [
              'Collected payments',
              'ETB 0.00',
              'Complete receipt fixture · true zero',
            ],
            ['Outstanding invoices', 'ETB 3,000.00', 'As of 6 September 2026'],
            [
              'Monthly recurring revenue',
              'ETB 1,000.00',
              'Monthly contract · excludes ETB 500 setup',
            ],
          ].map(([label, value, note]) => (
            <Stat
              key={label}
              label={label}
              value={
                source === 'Not configured'
                  ? 'Not configured'
                  : source === 'Unavailable'
                    ? 'Unavailable'
                    : value
              }
              note={
                source === 'Stale'
                  ? 'Stale · last success 5 Sep 2026, 18:00'
                  : source === 'Not configured'
                    ? 'Requires an approved billing source'
                    : note
              }
              icon={Wallet}
            />
          ))}
        </div>
      </div>
    </Panel>
  );
}

export function Guide() {
  const { nav, scenario } = useDemo();
  const [q, setQ] = useState('');
  return (
    <>
      <div className="guide-intro">
        <div>
          <span className="pill">YOUR COMPLETE DEMO WORKSPACE</span>
          <h2>Explore the full payment story.</h2>
          <p>
            Four connected roles. Real interactions with fictional money.
            <br />
            Start a scenario below, follow the prompts, and switch perspectives
            along the way.
          </p>
        </div>
        <div className="guide-numbers">
          <strong>
            4<span>role experiences</span>
          </strong>
          <strong>
            {screens.length}
            <span>screen destinations</span>
          </strong>
          <strong>
            {scenarios.length}
            <span>guided scenarios</span>
          </strong>
        </div>
      </div>
      <div className="role-cards">
        {[
          [
            'player',
            'Player checkout',
            'Create deposits and withdrawals. Track outcomes.',
          ],
          [
            'agent',
            'Agent portal',
            'Verify received money and record payouts.',
          ],
          [
            'backoffice',
            'Tenant backoffice',
            'Review cases, approvals and financial operations.',
          ],
          [
            'platform',
            'Platform admin',
            'Manage tenants, catalogs and platform boundaries.',
          ],
        ].map(([r, label, desc]) => (
          <button
            key={r}
            onClick={() =>
              nav(
                r === 'player' ? 'checkout' : 'overview',
                r as 'player' | 'agent' | 'backoffice' | 'platform',
              )
            }
          >
            <span className="role-icon">
              {r === 'player' ? (
                <CreditCard />
              ) : r === 'agent' ? (
                <Users />
              ) : r === 'backoffice' ? (
                <ShieldCheck />
              ) : (
                <Globe />
              )}
            </span>
            <b>{label}</b>
            <p>{desc}</p>
            <ArrowUpRight size={19} />
          </button>
        ))}
      </div>
      <div className="panel-heading">
        <h2>Pick a journey</h2>
        <SearchBox value={q} onChange={setQ} placeholder="Find a scenario…" />
      </div>
      <div className="scenario-grid">
        {scenarios
          .filter((x) => x.join(' ').toLowerCase().includes(q.toLowerCase()))
          .map(([key, label, desc], i) => (
            <button
              key={key}
              className="scenario-card"
              onClick={() => scenario(key)}
            >
              <div>
                <span className="scenario-index">
                  {String(i + 1).padStart(2, '0')}
                </span>
                <Play size={16} />
              </div>
              <h3>{label}</h3>
              <p>{desc}</p>
              <span className="text-link">
                Run scenario <ArrowRight size={14} />
              </span>
            </button>
          ))}
      </div>
      <Panel title="How this demo works">
        <div className="demo-explanation">
          <div>
            <b>Connected state</b>
            <p>
              A payment’s status, agent float, player balance, ledger,
              notifications and audit update together. Changes survive reload in
              this browser.
            </p>
          </div>
          <div>
            <b>Provider simulation</b>
            <p>
              Use the clearly labelled provider controls to confirm holds,
              introduce delays and complete payments. No bank or wallet is
              connected.
            </p>
          </div>
          <div>
            <b>Independent review</b>
            <p>
              Propose as Sara, switch to Dawit, then approve. Demo MFA is
              123456. Real identity verification and backend security are
              outside this prototype.
            </p>
          </div>
          <div>
            <b>Reset anytime</b>
            <p>
              Use Reset demo in the top bar to restore the sample workspace.
              Policy-disabled features stay clearly labelled in their
              workbenches.
            </p>
          </div>
        </div>
      </Panel>
      <Panel title="Screen coverage">
        <div className="coverage-grid">
          {Object.entries(menus).map(([role, ids]) => (
            <div key={role}>
              <b>{title(role)}</b>
              <p>
                {ids
                  .map((id) => screens.find((x) => x.id === id)!.name)
                  .join(' · ')}
              </p>
            </div>
          ))}
        </div>
      </Panel>
    </>
  );
}
