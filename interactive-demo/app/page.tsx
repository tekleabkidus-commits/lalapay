'use client';

import React, { useState, useEffect, useRef } from 'react';

import {
  Activity,
  ArrowDownLeft,
  ArrowUpRight,
  ArrowRight,
  BarChart3,
  Bell,
  Check,
  ChevronDown,
  CircleCheck,
  Clock,
  CreditCard,
  Download,
  ExternalLink,
  FileText,
  Globe,
  HelpCircle,
  LayoutDashboard,
  LifeBuoy,
  LockKeyhole,
  LogOut,
  Play,
  Plus,
  RefreshCw,
  Search,
  Settings2,
  Send,
  ShieldCheck,
  Sparkles,
  Users,
  Wallet,
  X,
  Zap,
} from 'lucide-react';

import {
  SidebarProvider,
  Sidebar,
  SidebarHeader,
  SidebarContent,
  SidebarFooter,
  SidebarMenu,
  SidebarMenuItem,
  SidebarMenuButton,
  SidebarGroup,
  SidebarGroupLabel,
  SidebarTrigger,
  useSidebar,
} from '@/components/ui/sidebar';

import { Tabs, TabsList, TabsTrigger } from '@/components/ui/tabs';

import {
  AlertDialog,
  AlertDialogContent,
  AlertDialogTitle,
  AlertDialogDescription,
} from '@/components/ui/alert-dialog';

import { Switch } from '@/components/ui/switch';

import {
  DemoContext,
  useDemo,
  Btn,
  Picker,
  Panel,
  Stat,
  Badge,
  Avatar,
  DataTable,
  SearchBox,
  ArrowLink,
  download,
  Empty,
  CopyValue,
} from '@/lib/demo-context';

import {
  seed,
  execute,
  available,
  held,
  birr,
  money,
  title,
  log,
  terminal,
  type Realm,
  type DemoState,
  type Command,
  type Payment,
  type SupportNote,
} from '@/lib/demo-engine';

import { screens, menus, scenarios } from '@/lib/demo-catalog';

import { Checkout, PaymentDetail, ActionDialog } from './journeys';
import { ApiCredentials } from './api-credentials';

import {
  Management,
  Finance,
  Reports,
  Settings,
  Health,
  Approvals,
  Agents,
  Guide,
  Commercial,
} from './operations';

const realmLabels = {
  backoffice: 'Tenant backoffice',
  agent: 'Agent portal',
  player: 'Player checkout',
  platform: 'Platform admin',
};

const icons: Record<string, React.ElementType> = {
  overview: LayoutDashboard,
  deposits: ArrowDownLeft,
  withdrawals: ArrowUpRight,
  manual: FileText,
  frozen: ShieldCheck,
  approvals: CircleCheck,
  agents: Users,
  accounts: CreditCard,
  float: Wallet,
  funding: Plus,
  transfers: ArrowRight,
  reports: BarChart3,
  risk: ShieldCheck,
  support: LifeBuoy,
  audit: Clock,
  guide: Play,
  checkout: CreditCard,
  health: Activity,
  tenants: Globe,
};

export default function Home() {
  const [s, setS] = useState<DemoState>(seed);
  const [ready, setReady] = useState(false);
  const [realm, setRealm] = useState<Realm>('backoffice');
  const [page, setPage] = useState('overview');
  const [agent, setAgent] = useState('a1');
  const [reviewer, setReviewer] = useState('Sara Mekonnen');
  const [selected, setSelected] = useState('');
  const [operation, setOperation] = useState<{
    type: string;
    id?: string;
  } | null>(null);
  const [message, setMessage] = useState('');
  const [reset, setReset] = useState(false);
  const [globalSearch, setGlobalSearch] = useState('');
  const loaded = useRef(false);
  const actor =
    realm === 'agent'
      ? (s.agents.find((a) => a.id === agent)?.name ?? 'Hana Tesfaye')
      : realm === 'player'
        ? 'Abel M.'
        : realm === 'platform'
          ? 'Platform administrator'
          : reviewer;

  useEffect(() => {
    try {
      const raw = localStorage.getItem('lalapay-demo-v3');
      if (raw) {
        const saved = JSON.parse(raw);
        if (
          saved.schema === 3 &&
          Array.isArray(saved.payments) &&
          Array.isArray(saved.agents)
        )
          setS(saved);
      }
    } catch {}
    loaded.current = true;
    setReady(true);
    const route = () => {
      const [r, p] = location.hash.replace('#', '').split('/');
      if (r in realmLabels) {
        setRealm(r as Realm);
        setPage(
          menus[r as Realm].includes(p)
            ? p
            : r === 'player'
              ? 'checkout'
              : 'overview',
        );
      }
    };
    route();
    window.addEventListener('hashchange', route);
    return () => window.removeEventListener('hashchange', route);
  }, []);

  useEffect(() => {
    if (loaded.current)
      try {
        localStorage.setItem('lalapay-demo-v3', JSON.stringify(s));
      } catch {
        setMessage(
          'Browser storage is unavailable. This session still works, but changes may not survive reload.',
        );
      }
  }, [s]);

  useEffect(() => {
    if (message) {
      const t = setTimeout(() => setMessage(''), 6500);
      return () => clearTimeout(t);
    }
  }, [message]);

  function nav(p: string, r: Realm = realm) {
    setRealm(r);
    setPage(p);
    location.hash = `${r}/${p}`;
    setSelected('');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  function run(c: Command, onError?: (message: string) => void) {
    try {
      const next = execute(s, { realm, actor, agent, ...c });
      setS(next);
      setMessage('Saved · shared workspace updated');
      return true;
    } catch (e) {
      onError?.(
        e instanceof Error ? e.message : 'Unable to complete this action.',
      );
      setMessage(
        e instanceof Error ? e.message : 'Unable to complete this action.',
      );
      return false;
    }
  }

  function scenario(key: string) {
    if (key === 'manual') {
      nav('manual', 'agent');
      setOperation({ type: 'manual' });
      return;
    }
    if (key === 'funding' || key === 'transfer') {
      nav(key === 'funding' ? 'funding' : 'transfers', 'agent');
      return;
    }
    try {
      let state = s;
      const withdrawal = [
        'withdrawal',
        'player-cancel',
        'invalid-account',
        'redirect',
        'payout-duplicate',
        'hold-failure',
        'recovery',
        'frozen-paid',
        'frozen-redirect',
        'frozen-cancel',
      ].includes(key);
      state = execute(state, {
        type: 'create',
        kind: withdrawal ? 'withdrawal' : 'deposit',
        amount: 200000,
        method: 'Telebirr',
        destination: '0911223344',
        scenario: key === 'no-agent' ? 'no-agent' : undefined,
        realm: 'player',
      });
      const id = state.lastPayment;
      if (
        [
          'custom-down',
          'custom-up',
          'insufficient',
          'pnf',
          'provider-delay',
          'on-behalf',
        ].includes(key)
      )
        state = execute(state, {
          type: 'submit',
          id,
          reference: `DEMO${state.counter}`,
          realm: 'player',
        });
      if (
        [
          'frozen-paid',
          'frozen-redirect',
          'frozen-cancel',
          'recovery',
          'payout-duplicate',
        ].includes(key)
      ) {
        state = execute(state, { type: 'simulate-hold', id });
        state = execute(state, {
          type: 'start',
          id,
          realm: 'agent',
          agent: state.payments.find((p) => p.id === id)!.agent,
        });
      }
      if (key.startsWith('frozen'))
        state = execute(state, {
          type: 'freeze',
          id,
          realm: 'backoffice',
          reason: 'Conflicting payout evidence; review required.',
        });
      if (key === 'recovery') {
        state = execute(state, {
          type: 'claim',
          id,
          reference: `OUTDEMO${state.counter}`,
          realm: 'agent',
          agent: state.payments.find((p) => p.id === id)!.agent,
        });
        state = execute(state, { type: 'simulate-timeout', id });
      }
      if (key === 'provider-delay') {
        state = execute(state, {
          type: 'confirm',
          id,
          checked: true,
          agent: state.payments.find((p) => p.id === id)!.agent,
        });
        state = execute(state, { type: 'simulate-timeout', id });
      }
      if (key === 'hold-failure')
        state = execute(state, {
          type: 'simulate-hold',
          id,
          scenario: 'hold-failure',
        });
      if (key === 'expiry')
        state = execute(state, { type: 'simulate-expire', id });
      if (key === 'insufficient') {
        const p = state.payments.find((p) => p.id === id)!;
        const f = available(state, p.agent);
        state.agents.find((a) => a.id === p.agent)!.balance -= Math.max(
          0,
          f.available - 10000,
        );
      }
      state.settings.scenario = key;
      setS(state);
      nav(
        key.startsWith('frozen')
          ? 'frozen'
          : key === 'on-behalf'
            ? 'deposits'
            : 'checkout',
        key.startsWith('frozen') || key === 'on-behalf'
          ? 'backoffice'
          : 'player',
      );
      if (key.startsWith('frozen') || key === 'on-behalf') setSelected(id);
      setMessage(
        `Scenario ready: ${scenarios.find((x) => x[0] === key)?.[1] ?? key}`,
      );
    } catch (e) {
      setMessage(
        e instanceof Error
          ? e.message
          : 'Scenario unavailable. Reset demo data to try again.',
      );
    }
  }

  const context = {
    s,
    setS,
    realm,
    actor,
    agent,
    page,
    nav,
    run,
    notice: setMessage,
    detail: (id: string) => {
      setSelected(id);
      const p = s.payments.find((p) => p.id === id);
      if (p) setAgent(p.agent);
    },
    action: (type: string, id?: string) => {
      if (type === 'manual') {
        const p = s.payments.find((p) => p.id === id);
        if (p) setAgent(p.agent);
        if (realm !== 'agent') nav('manual', 'agent');
      }
      setOperation({ type, id });
    },
    scenario,
  };
  const screen = screens.find((x) => x.id === page) ?? screens[0];

  return (
    <DemoContext.Provider value={context}>
      <SidebarProvider>
        <SideNavigation />
        <div className="app-main">
          <div className="demo-strip">
            <span>
              <span className="live-dot" /> Interactive demo <em>·</em>{' '}
              Fictional data. No real money moves.
            </span>
            <button onClick={() => setReset(true)}>
              <RefreshCw size={13} /> Reset demo
            </button>
          </div>
          <header className="topbar">
            <div className="breadcrumb">
              <SidebarTrigger />
              <span>
                {realm === 'platform'
                  ? 'Platform'
                  : realm === 'player'
                    ? 'Abay Gaming'
                    : 'Workspace'}
              </span>
              <span className="slash">/</span>
              <strong>{screen.name}</strong>
            </div>
            <div className="top-actions">
              {realm === 'agent' && (
                <label className="agent-presence">
                  <span>
                    {s.agents.find((a) => a.id === agent)?.presence
                      ? 'Active'
                      : 'Busy'}
                  </span>
                  <Switch
                    aria-label="Agent active presence"
                    checked={!!s.agents.find((a) => a.id === agent)?.presence}
                    onCheckedChange={(v) => {
                      if (
                        s.agents.find((a) => a.id === agent)?.status !==
                        'ACTIVE'
                      ) {
                        setMessage(
                          'This agent must be active before becoming available.',
                        );
                        return;
                      }
                      setS((st) => ({
                        ...st,
                        agents: st.agents.map((a) =>
                          a.id === agent ? { ...a, presence: v } : a,
                        ),
                        audit: [
                          {
                            time: new Date().toISOString(),
                            actor,
                            text: `Agent presence: ${v ? 'Active' : 'Busy'}`,
                          },
                          ...st.audit,
                        ],
                      }));
                    }}
                  />
                </label>
              )}
              <Picker
                label="Switch demo role"
                value={realm}
                options={Object.entries(realmLabels).map(([value, label]) => ({
                  value,
                  label,
                }))}
                onChange={(v) =>
                  nav(v === 'player' ? 'checkout' : 'overview', v as Realm)
                }
              />
              {realm !== 'player' && (
                <button
                  className="icon-button bell"
                  aria-label="Open notifications"
                  onClick={() =>
                    nav(realm === 'platform' ? 'audit' : 'notifications')
                  }
                >
                  <Bell size={19} />
                  <i />
                </button>
              )}
              <Avatar name={actor} small />
            </div>
          </header>
          {realm === 'backoffice' && s.settings.impersonating && (
            <div className="warning-bar">
              <ShieldCheck size={16} /> Impersonating Abay Gaming ·{' '}
              {String(s.settings.impersonationReason)}
              <button
                onClick={() => {
                  setS((st) => ({
                    ...st,
                    settings: { ...st.settings, impersonating: false },
                    audit: [
                      {
                        time: new Date().toISOString(),
                        actor: 'Platform administrator',
                        text: 'Exited sample Abay Gaming impersonation',
                      },
                      ...st.audit,
                    ],
                  }));
                  nav('impersonation', 'platform');
                }}
              >
                Exit session
              </button>
            </div>
          )}
          {s.settings.paused && (
            <div className="warning-bar">
              New payments are paused. Frozen reviews and provider completion
              remain available.
            </div>
          )}
          <main
            className={`workspace ${realm === 'player' ? 'player-workspace' : ''}`}
          >
            <div className="page-header">
              <div>
                <div className="eyebrow">
                  {realm === 'platform'
                    ? 'LALAPAY PLATFORM'
                    : realm === 'agent'
                      ? `AGENT WORKSPACE · ${s.agents.find((a) => a.id === agent)?.name.toUpperCase()}`
                      : realm === 'player'
                        ? 'SECURE PAYMENT EXPERIENCE'
                        : 'ABAY GAMING · PAYMENT OPERATIONS'}
                </div>
                <h1>
                  {page === 'overview'
                    ? realm === 'agent'
                      ? 'Ready for a productive day.'
                      : realm === 'platform'
                        ? 'Your platform, in perspective.'
                        : 'Your operations, at a glance.'
                    : screen.name}
                </h1>
                <p>
                  {page === 'overview'
                    ? 'Sunday, 6 September 2026 · All amounts in Ethiopian birr (ETB)'
                    : screen.description}
                </p>
              </div>
              <div className="page-actions">
                {realm === 'agent' ? (
                  <Picker
                    label="Demo agent identity"
                    value={agent}
                    options={s.agents.map((a) => ({
                      value: a.id,
                      label: a.name,
                    }))}
                    onChange={setAgent}
                  />
                ) : realm === 'backoffice' &&
                  ['approvals', 'frozen', 'funding', 'support'].includes(
                    page,
                  ) ? (
                  <Picker
                    label="Independent reviewer identity"
                    value={reviewer}
                    onChange={setReviewer}
                    options={['Sara Mekonnen', 'Dawit Bekele']}
                  />
                ) : (
                  <Btn secondary onClick={() => nav('guide')}>
                    <Play size={15} /> Demo studio
                  </Btn>
                )}
                {page === 'overview' && (
                  <Btn
                    onClick={() => {
                      setS((st) => ({ ...st, lastPayment: '' }));
                      nav('checkout', 'player');
                    }}
                  >
                    <Plus size={16} /> New payment
                  </Btn>
                )}
              </div>
            </div>
            {page === 'overview' ? (
              <Overview />
            ) : ['deposits', 'withdrawals', 'manual', 'frozen'].includes(
                page,
              ) ? (
              <Payments />
            ) : page === 'checkout' ? (
              <Checkout />
            ) : page === 'agents' ? (
              <Agents />
            ) : page === 'approvals' ? (
              <Approvals />
            ) : ['float', 'funding', 'transfers'].includes(page) ? (
              <Finance />
            ) : page === 'reports' ? (
              <Reports />
            ) : page === 'health' ? (
              <Health />
            ) : [
                'settings',
                'emergency',
                'notifications',
                'telegram',
                'impersonation',
              ].includes(page) ||
              (page === 'presence' && realm === 'agent') ? (
              <Settings />
            ) : page === 'api-credentials' ? (
              <ApiCredentials />
            ) : page === 'commercial' ? (
              <Commercial />
            ) : page === 'guide' ? (
              <Guide />
            ) : page === 'support' ? (
              <Support initial={globalSearch} />
            ) : page === 'audit' ? (
              <Audit />
            ) : page === 'performance' ? (
              <Performance />
            ) : (
              <Management />
            )}
            <footer className="workspace-footer">
              <span>
                <span className="live-dot" /> Demo workspace connected{' '}
                <span className="footer-divider">·</span>{' '}
                {ready ? 'Changes saved in this browser' : 'Connecting'}
              </span>
              <button
                onClick={() =>
                  setMessage(
                    'Refreshed · all screens use the current shared sample state',
                  )
                }
              >
                <RefreshCw size={13} /> Refresh
              </button>
              <span className="powered">
                Powered by <b>lalapay</b>
              </span>
            </footer>
          </main>
        </div>
      </SidebarProvider>
      <PaymentDetail id={selected} close={() => setSelected('')} />
      <ActionDialog operation={operation} close={() => setOperation(null)} />
      <AlertDialog open={reset} onOpenChange={setReset}>
        <AlertDialogContent className="demo-dialog">
          <AlertDialogTitle>Reset the demo workspace?</AlertDialogTitle>
          <AlertDialogDescription>
            This replaces your local demo payments, settings and approvals with
            the original fictional samples.
          </AlertDialogDescription>
          <div className="button-row">
            <Btn secondary onClick={() => setReset(false)}>
              Keep exploring
            </Btn>
            <Btn
              danger
              onClick={() => {
                setS(seed());
                setSelected('');
                setOperation(null);
                setReset(false);
                setMessage('Sample data restored');
              }}
            >
              Reset sample data
            </Btn>
          </div>
        </AlertDialogContent>
      </AlertDialog>
      {message && (
        <div className="toast" role="status">
          <CircleCheck size={19} />
          <span>{message}</span>
          <button
            aria-label="Dismiss notification"
            onClick={() => setMessage('')}
          >
            <X size={16} />
          </button>
        </div>
      )}
    </DemoContext.Provider>
  );
}

function SideNavigation() {
  const { realm, page, nav, s, agent } = useDemo();
  const { setOpenMobile } = useSidebar();
  let prev = '';
  return (
    <Sidebar className="app-sidebar">
      <SidebarHeader>
        <button
          className="brand"
          onClick={() => nav(realm === 'player' ? 'checkout' : 'overview')}
        >
          lalapay<span>↗</span>
        </button>
        <div className="tenant-card">
          <div className="tenant-symbol">
            {realm === 'platform' ? 'L' : 'A'}
          </div>
          <div>
            <b>{realm === 'platform' ? 'Lalapay platform' : 'Abay Gaming'}</b>
            <small>
              {realm === 'platform' ? 'Platform workspace' : 'Ethiopia · ETB'}
            </small>
          </div>
          <ChevronDown size={15} />
        </div>
      </SidebarHeader>
      <SidebarContent>
        <SidebarMenu>
          {menus[realm].map((id) => {
            const x = screens.find((x) => x.id === id)!;
            const group = x.group !== prev ? x.group : '';
            prev = x.group;
            const Icon = icons[id] ?? Settings2;
            const count =
              id === 'frozen'
                ? s.payments.filter((p) => p.status === 'FROZEN_FOR_REVIEW')
                    .length
                : id === 'approvals'
                  ? s.approvals.filter((a) => a.status === 'PENDING').length
                  : 0;
            return (
              <React.Fragment key={id}>
                {group && (
                  <SidebarGroupLabel className="nav-label">
                    {group}
                  </SidebarGroupLabel>
                )}
                <SidebarMenuItem>
                  <SidebarMenuButton
                    className="nav-item"
                    isActive={page === id}
                    onClick={() => {
                      nav(id);
                      setOpenMobile(false);
                    }}
                  >
                    <Icon size={18} />
                    <span>{x.name}</span>
                    {count > 0 && <b className="nav-count">{count}</b>}
                  </SidebarMenuButton>
                </SidebarMenuItem>
              </React.Fragment>
            );
          })}
        </SidebarMenu>
      </SidebarContent>
      <SidebarFooter>
        <div className="sidebar-help">
          <span className="help-icon">
            <Sparkles size={18} />
          </span>
          <b>See the whole journey.</b>
          <p>Every role. Every payment step.</p>
          <button onClick={() => nav('guide')}>
            Open demo studio <ArrowUpRight size={15} />
          </button>
        </div>
        <div className="sidebar-account">
          <Avatar
            name={
              realm === 'agent'
                ? s.agents.find((a) => a.id === agent)!.name
                : 'Sara Mekonnen'
            }
            small
          />
          <div>
            <b>{realm === 'agent' ? 'Agent access' : 'Demo workspace'}</b>
            <small>Sample environment</small>
          </div>
          <span className="live-dot" />
        </div>
      </SidebarFooter>
    </Sidebar>
  );
}

function Overview() {
  const { s, realm, agent, nav, detail } = useDemo();
  const ps =
    realm === 'agent'
      ? s.payments.filter((p) => p.agent === agent)
      : s.payments;
  const confirmed = ps.filter(
    (p) => p.status === 'CONFIRMED' && p.kind !== 'manual',
  );
  const dep = confirmed
    .filter((p) => p.kind === 'deposit')
    .reduce((n, p) => n + (p.credited ?? p.amount), 0);
  const wd = confirmed
    .filter((p) => p.kind === 'withdrawal')
    .reduce((n, p) => n + p.amount, 0);
  const rate = ps.filter((p) => terminal(p)).length
    ? Math.round(
        (confirmed.length /
          ps.filter((p) => terminal(p) && p.kind !== 'manual').length) *
          100,
      )
    : 0;
  const f = available(s, agent);
  const allFloat = s.agents.reduce(
    (n, a) => n + available(s, a.id).available,
    0,
  );
  const attention = ps.filter((p) =>
    ['FROZEN_FOR_REVIEW', 'PAYMENT_SUBMITTED', 'RECOVERY_PENDING'].includes(
      p.status,
    ),
  );
  if (realm === 'platform')
    return (
      <>
        <div className="stats-grid">
          <Stat
            label="Onboarded tenants"
            value="2"
            note="Production lifecycle fixture"
            icon={Globe}
          />
          <Stat
            label="Active tenants"
            value="2"
            note="Created requests in sample window"
            icon={Activity}
          />
          <Stat
            label="Payment volume"
            value="ETB 1,245,600"
            note="Finality basis · production sample"
            icon={BarChart3}
          />
          <Stat
            label="Commercial data"
            value="Not configured"
            note="Billing source is not connected"
            icon={Wallet}
          />
        </div>
        <div className="two-columns">
          <Panel
            title="Tenant activity"
            action={
              <ArrowLink onClick={() => nav('tenants')}>
                Manage tenants
              </ArrowLink>
            }
          >
            <DataTable
              heads={['Tenant', 'Status', 'Last activity']}
              rows={[
                [<b>Abay Gaming</b>, <Badge value="ACTIVE" />, '2 min ago'],
                [<b>Blue Nile Play</b>, <Badge value="ACTIVE" />, '11 min ago'],
                [
                  <b>Rift Valley Games</b>,
                  <Badge value="ONBOARDING" />,
                  'No activity yet',
                ],
              ]}
            />
          </Panel>
          <Panel title="Platform health">
            <Health compact />
          </Panel>
        </div>
        <Commercial compact />
      </>
    );

  return (
    <>
      <div className="stats-grid">
        <Stat
          label="Confirmed deposits"
          value={birr(dep)}
          note="Provider-final credits · excludes manual"
          icon={ArrowDownLeft}
        />
        <Stat
          label="Confirmed withdrawals"
          value={birr(wd)}
          note="Payouts finalized by the provider"
          icon={ArrowUpRight}
          tone="blue"
        />
        <Stat
          label={
            realm === 'agent' ? 'Available now' : 'Network available float'
          }
          value={birr(realm === 'agent' ? f.available : allFloat)}
          note={
            realm === 'agent'
              ? 'After deposit reservations and holds'
              : `${s.agents.length} agents across the network`
          }
          icon={Wallet}
        />
        <Stat
          label="Completion rate"
          value={`${rate}%`}
          note={`${confirmed.length} confirmed / ${ps.filter((p) => terminal(p) && p.kind !== 'manual').length} terminal requests`}
          icon={CircleCheck}
          tone="violet"
        />
      </div>
      <div className="overview-grid">
        <Panel
          title="Payment activity"
          className="chart-panel"
          action={
            <span className="chart-period">
              Last 7 days · illustrative trend
            </span>
          }
        >
          <div className="chart-summary">
            <strong>
              ETB 447,050<span>sample weekly volume</span>
            </strong>
            <div className="legend">
              <span>
                <i /> Deposits
              </span>
              <span>
                <i className="withdrawal" /> Withdrawals
              </span>
            </div>
          </div>
          <ActivityChart />
        </Panel>
        <section className="journey-card">
          <div className="journey-card-top">
            <span className="pill">EXPERIENCE LALAPAY</span>
            <Zap size={20} />
          </div>
          <h2>
            One payment.
            <br />
            Every perspective.
          </h2>
          <p>
            Follow a player’s payment through your agent network and backoffice.
          </p>
          <div className="journey-track">
            <span>
              <CreditCard size={19} />
              <small>Player</small>
            </span>
            <i />
            <span>
              <Users size={19} />
              <small>Agent</small>
            </span>
            <i />
            <span>
              <CircleCheck size={19} />
              <small>Confirmed</small>
            </span>
          </div>
          <button onClick={() => nav('checkout', 'player')}>
            Try a payment journey <ArrowUpRight size={18} />
          </button>
        </section>
      </div>
      <div className="health-strip">
        <span>
          <span className="live-dot" />
          <b>Systems operational</b>
        </span>
        <span>
          Demo provider <b>Healthy</b>
        </span>
        <span>
          Online agents{' '}
          <b>
            {s.agents.filter((a) => a.presence).length} / {s.agents.length}
          </b>
        </span>
        <span>
          Callback latency <b>124 ms</b>
        </span>
        <ArrowLink onClick={() => nav('health')}>System health</ArrowLink>
      </div>
      <div className="two-columns lower-grid">
        <Panel
          title="Recent transactions"
          action={
            <ArrowLink onClick={() => nav('deposits')}>
              View all transactions
            </ArrowLink>
          }
        >
          <PaymentTable payments={ps.slice(0, 6)} compact />
        </Panel>
        <Panel
          title="Needs your attention"
          action={<span className="count-pill">{attention.length}</span>}
        >
          <div className="attention-list">
            {attention.slice(0, 4).map((p) => (
              <button key={p.id} onClick={() => detail(p.id)}>
                <span
                  className={`attention-icon ${p.status === 'FROZEN_FOR_REVIEW' ? 'amber' : ''}`}
                >
                  {p.kind === 'deposit' ? (
                    <ArrowDownLeft size={17} />
                  ) : (
                    <ShieldCheck size={17} />
                  )}
                </span>
                <div>
                  <b>
                    {p.status === 'FROZEN_FOR_REVIEW'
                      ? 'Withdrawal needs review'
                      : p.status === 'RECOVERY_PENDING'
                        ? 'Waiting for provider'
                        : 'Payment awaiting confirmation'}
                  </b>
                  <small>
                    {p.id} · {birr(p.amount)}
                  </small>
                </div>
                <ArrowUpRight size={16} />
              </button>
            ))}
          </div>
          <div className="attention-footer">
            <ShieldCheck size={16} />
            <p>Review actions are recorded in the audit trail.</p>
          </div>
        </Panel>
      </div>
    </>
  );
}

function ActivityChart() {
  const [day, setDay] = useState<number | null>(null);
  const ds = [38, 48, 33, 72, 55, 85, 65],
    ws = [20, 34, 25, 48, 38, 57, 41];
  return (
    <div
      className="activity-chart"
      aria-label="Illustrative seven-day deposit and withdrawal chart"
    >
      <div className="chart-labels">
        {['100k', '75k', '50k', '25k', '0'].map((x) => (
          <span key={x}>{x}</span>
        ))}
      </div>
      <div className="bars">
        {ds.map((v, i) => (
          <button
            key={i}
            className="bar-day"
            aria-label={`${['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'][i]}: deposits ${v}000 ETB, withdrawals ${ws[i]}000 ETB`}
            onMouseEnter={() => setDay(i)}
            onMouseLeave={() => setDay(null)}
            onFocus={() => setDay(i)}
            onBlur={() => setDay(null)}
          >
            <div className="bar-pair">
              <i style={{ height: `${v}%` }} />
              <i style={{ height: `${ws[i]}%` }} />
            </div>
            <span>{['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'][i]}</span>
            {day === i && (
              <b className="chart-tooltip">
                Deposits {v}k<br />
                Withdrawals {ws[i]}k
              </b>
            )}
          </button>
        ))}
      </div>
    </div>
  );
}

export function PaymentTable({
  payments,
  compact = false,
}: {
  payments: Payment[];
  compact?: boolean;
}) {
  const { s, detail } = useDemo();
  return (
    <DataTable
      heads={
        compact
          ? ['Transaction', 'Amount', 'Status', '']
          : [
              'Reference / player',
              'Requested',
              'Credited',
              'Method',
              'Agent',
              'Status',
              '',
            ]
      }
      rows={payments.map((p) => {
        const ref = (
          <button className="table-ref" onClick={() => detail(p.id)}>
            <span
              className={`transaction-icon ${p.kind === 'withdrawal' ? 'out' : ''}`}
            >
              {p.kind === 'withdrawal' ? (
                <ArrowUpRight size={16} />
              ) : (
                <ArrowDownLeft size={16} />
              )}
            </span>
            <span>
              <b>{p.id}</b>
              <small>
                {compact ? title(p.kind) : `${p.player} · ${p.name}`}
              </small>
            </span>
          </button>
        );
        const view = (
          <button
            className="row-open"
            aria-label={`Open ${p.id}`}
            onClick={() => detail(p.id)}
          >
            <ArrowUpRight size={17} />
          </button>
        );
        return compact
          ? [
              ref,
              <b className="numeric">{birr(p.amount)}</b>,
              <Badge value={p.status} />,
              view,
            ]
          : [
              ref,
              <b className="numeric">{birr(p.amount)}</b>,
              p.status === 'CONFIRMED' ? birr(p.credited ?? p.amount) : '—',
              <span className="method-cell">
                <i>{p.method.slice(0, 1)}</i>
                {p.method}
              </span>,
              s.agents.find((a) => a.id === p.agent)?.name,
              <Badge value={p.status} />,
              view,
            ];
      })}
    />
  );
}

function Payments() {
  const { s, setS, realm, agent, page, nav, action } = useDemo();
  const [q, setQ] = useState('');
  const [filter, setFilter] = useState('All statuses');
  const [method, setMethod] = useState('All methods');
  const [num, setNum] = useState(1);
  useEffect(() => {
    setQ('');
    setFilter('All statuses');
    setMethod('All methods');
    setNum(1);
  }, [page]);
  const base = s.payments.filter(
    (p) =>
      (realm !== 'agent' || p.agent === agent) &&
      (page === 'frozen'
        ? p.status === 'FROZEN_FOR_REVIEW'
        : p.kind ===
          (page === 'manual'
            ? 'manual'
            : page === 'deposits'
              ? 'deposit'
              : 'withdrawal')),
  );
  const rows = base.filter(
    (p) =>
      (filter === 'All statuses' || p.status === filter) &&
      (method === 'All methods' || p.method === method) &&
      JSON.stringify(p).toLowerCase().includes(q.toLowerCase()),
  );
  return (
    <>
      <div className="mini-stat-row">
        <span>
          Total requests <b>{base.length}</b>
        </span>
        <span>
          Confirmed <b>{base.filter((p) => p.status === 'CONFIRMED').length}</b>
        </span>
        <span>
          In progress <b>{base.filter((p) => !terminal(p)).length}</b>
        </span>
        <span>
          Requested <b>{birr(base.reduce((n, p) => n + p.amount, 0))}</b>
        </span>
      </div>
      <Panel>
        <div className="table-toolbar">
          <SearchBox
            value={q}
            onChange={(v) => {
              setQ(v);
              setNum(1);
            }}
          />
          <Picker
            label="Filter status"
            value={filter}
            onChange={(v) => {
              setFilter(v);
              setNum(1);
            }}
            options={['All statuses', ...new Set(base.map((p) => p.status))]}
          />
          <Picker
            label="Filter payment method"
            value={method}
            onChange={(v) => {
              setMethod(v);
              setNum(1);
            }}
            options={[
              'All methods',
              'Telebirr',
              'CBE Birr',
              'M-Pesa',
              'Bank transfer',
            ]}
          />
          <Btn
            secondary
            onClick={() =>
              download(`${page}-sample.csv`, [
                [
                  'Reference',
                  'Kind',
                  'Status',
                  'Requested ETB',
                  'Credited ETB',
                  'Method',
                ],
                ...rows.map((p) => [
                  p.id,
                  p.kind,
                  p.status,
                  money(p.amount),
                  p.status === 'CONFIRMED' ? money(p.credited ?? p.amount) : '',
                  p.method,
                ]),
              ])
            }
          >
            <Download size={15} /> Export
          </Btn>
          <Btn
            onClick={() =>
              page === 'manual'
                ? action('manual')
                : (setS((st) => ({ ...st, lastPayment: '' })),
                  nav('checkout', 'player'))
            }
          >
            <Plus size={15} />
            {page === 'manual' ? 'Manual deposit' : 'New payment'}
          </Btn>
        </div>
        <PaymentTable payments={rows.slice((num - 1) * 8, num * 8)} />
        <div className="table-pagination">
          <span>
            Showing {rows.length ? Math.min((num - 1) * 8 + 1, rows.length) : 0}
            –{Math.min(num * 8, rows.length)} of {rows.length} transactions
          </span>
          <div>
            <Btn
              secondary
              disabled={num === 1}
              onClick={() => setNum((n) => n - 1)}
            >
              Previous
            </Btn>
            <Btn
              secondary
              disabled={num * 8 >= rows.length}
              onClick={() => setNum((n) => n + 1)}
            >
              Next
            </Btn>
          </div>
        </div>
      </Panel>
      {page === 'manual' && (
        <p className="footnote">
          Manual deposits stay separate from routed deposit performance. An
          expired or missing-payment request can be linked for recovery.
        </p>
      )}
    </>
  );
}

function Audit() {
  const { s, realm } = useDemo();
  const [q, setQ] = useState('');
  const rows = s.audit.filter(
    (e) =>
      (realm !== 'platform' ||
        e.actor === 'Platform administrator' ||
        e.actor === 'System') &&
      `${e.text} ${e.actor}`.toLowerCase().includes(q.toLowerCase()),
  );
  return (
    <Panel
      title={realm === 'platform' ? 'Platform audit' : 'Workspace activity'}
      action={
        <Btn
          secondary
          onClick={() =>
            download('audit-sample.csv', [
              ['Time', 'Actor', 'Event'],
              ...rows.map((e) => [e.time, e.actor, e.text]),
            ])
          }
        >
          <Download size={15} /> Export
        </Btn>
      }
    >
      <div className="table-toolbar">
        <SearchBox value={q} onChange={setQ} />
      </div>
      <DataTable
        heads={['Time', 'Actor', 'Event']}
        rows={rows.map((e) => [
          new Date(e.time).toLocaleTimeString('en-GB'),
          <b>{e.actor}</b>,
          e.text,
        ])}
      />
    </Panel>
  );
}

function Support({ initial }: { initial: string }) {
  const { s, realm, actor, setS, notice } = useDemo();
  const [q, setQ] = useState(initial);
  const [selectedId, setSelectedId] = useState('');
  const [revealed, setRevealed] = useState(false);
  const [note, setNote] = useState('');
  const [noteError, setNoteError] = useState('');
  const matches = s.payments.filter((p) =>
    `${p.id} ${p.player} ${p.playerPhone ?? ''} ${p.externalRef ?? ''} ${p.providerRef ?? ''} ${p.payoutRef ?? ''} ${p.agent} ${s.agents.find((a) => a.id === p.agent)?.name ?? ''} ${p.account} ${p.destination} ${money(p.amount)} ${p.method} ${p.created}`
      .toLowerCase()
      .includes(q.toLowerCase()),
  );
  const selected = s.payments.find((p) => p.id === selectedId);
  const notes = (s.supportNotes ?? []).filter(
    (n) => n.paymentId === selectedId,
  );
  const playerContext = selected
    ? s.payments.filter((p) => p.player === selected.player)
    : [];
  const canRevealSensitive = actor === 'Sara Mekonnen';
  const providerOutcome = selected
    ? selected.status === 'CONFIRMED'
      ? 'Succeeded'
      : ['FAILED_PROVIDER', 'HOLD_FAILED', 'PAYMENT_NOT_FOUND'].includes(
            selected.status,
          )
        ? 'Failed / released'
        : 'Attempted · awaiting finality'
    : '';
  const mask = (value?: string) =>
    value ? `••••••${value.slice(-4)}` : 'Not recorded';
  useEffect(() => {
    setRevealed(false);
    setNote('');
    setNoteError('');
  }, [selectedId]);
  useEffect(() => {
    if (!q) {
      setSelectedId('');
      return;
    }
    if (!matches.some((p) => p.id === selectedId))
      setSelectedId(matches.length === 1 ? matches[0].id : '');
  }, [q]);
  if (realm !== 'backoffice')
    return (
      <Panel title="Payment support">
        <div className="support-contact">
          <div className="info-box">
            <LifeBuoy size={18} />
            <span>
              Payment support is handled through the tenant’s existing Telegram
              channel. Include the payment reference so staff can investigate
              it.
            </span>
          </div>
          <div className="support-contact-card">
            <span className="eyebrow">TENANT SUPPORT CHANNEL</span>
            <h2>@abaygaming_support</h2>
            <p>Existing Telegram support · sample contact for this demo</p>
            <a
              className="support-link"
              href={`https://t.me/abaygaming_support?text=${encodeURIComponent(`Payment support ${s.lastPayment || 'your payment reference'}`)}`}
              target="_blank"
              rel="noreferrer"
              onClick={() => notice('Demo only · no Telegram message was sent')}
            >
              <Send size={15} /> Open sample support link{' '}
              <ExternalLink size={15} />
            </a>
          </div>
          <div className="info-box">
            <LockKeyhole size={17} />
            <span>
              There is no player-agent chat inside the payment product.
            </span>
          </div>
        </div>
      </Panel>
    );
  function addNote() {
    if (!selected) return;
    if (note.trim().length < 8) {
      setNoteError(
        'Add at least 8 characters so the investigation note is useful.',
      );
      return;
    }
    setS((st) => {
      const n = structuredClone(st);
      const entry: SupportNote = {
        id: `SN-${++n.counter}`,
        paymentId: selected.id,
        text: note.trim(),
        actor,
        created: new Date().toISOString(),
      };
      n.supportNotes = [...(n.supportNotes ?? []), entry];
      log(n, `${selected.id} · support case note appended`, actor);
      return n;
    });
    setNote('');
    setNoteError('');
    notice('Case note appended and recorded in the audit trail.');
  }
  return (
    <div className="support-layout">
      <Panel title="Support lookup">
        <div className="support-search">
          <SearchBox
            value={q}
            onChange={setQ}
            placeholder="Search DP-, WD-, MD-, player, provider or agent reference"
          />
          <p>
            Tenant-scoped search. Results are masked by default; open one for
            its read-only timeline and linked records.
          </p>
        </div>
        {q ? (
          <DataTable
            heads={['Reference / player', 'Type', 'Status', 'Agent', '']}
            rows={matches.map((p) => [
              <button className="table-ref" onClick={() => setSelectedId(p.id)}>
                <span>
                  <b>{p.id}</b>
                  <small>
                    {p.player} ·{' '}
                    {p.externalRef ?? p.payoutRef ?? 'No provider ref'}
                  </small>
                </span>
              </button>,
              title(p.kind),
              <Badge value={p.status} />,
              s.agents.find((a) => a.id === p.agent)?.name ?? p.agent,
              <Btn secondary onClick={() => setSelectedId(p.id)}>
                Open timeline
              </Btn>,
            ])}
          />
        ) : (
          <Empty
            title="Every payment has a story"
            text="Enter a reference such as DP-240801, WD-240808 or player PL-1008."
          />
        )}
      </Panel>
      {selected && (
        <div className="support-detail-stack">
          <Panel title={`${title(selected.kind)} · ${selected.id}`}>
            <div className="support-detail-head">
              <Badge value={selected.status} />
              <span>Read-only investigation view · tenant TN-001</span>
            </div>
            <dl className="summary-list">
              <div>
                <dt>Player</dt>
                <dd>
                  {selected.player} · {selected.name}
                </dd>
              </div>
              <div>
                <dt>Amount</dt>
                <dd>{birr(selected.amount)}</dd>
              </div>
              <div>
                <dt>Method</dt>
                <dd>{selected.method}</dd>
              </div>
              <div>
                <dt>Agent</dt>
                <dd>
                  {s.agents.find((a) => a.id === selected.agent)?.name ??
                    selected.agent}
                </dd>
              </div>
              <div>
                <dt>Player phone</dt>
                <dd>
                  {revealed
                    ? (selected.playerPhone ?? 'Not recorded')
                    : mask(selected.playerPhone)}
                </dd>
              </div>
              <div>
                <dt>
                  {selected.kind === 'withdrawal'
                    ? 'Destination'
                    : 'Assigned account'}
                </dt>
                <dd>
                  {canRevealSensitive && revealed ? (
                    <CopyValue
                      value={
                        selected.kind === 'withdrawal'
                          ? selected.destination
                          : selected.account
                      }
                    />
                  ) : (
                    <span className="masked-value">
                      ••••••
                      {(selected.kind === 'withdrawal'
                        ? selected.destination
                        : selected.account
                      ).slice(-4)}
                    </span>
                  )}
                </dd>
              </div>
              <div>
                <dt>Provider reference</dt>
                <dd>
                  {revealed
                    ? (selected.providerRef ??
                      selected.externalRef ??
                      selected.payoutRef ??
                      'Not recorded')
                    : mask(
                        selected.providerRef ??
                          selected.externalRef ??
                          selected.payoutRef,
                      )}
                </dd>
              </div>
            </dl>
            <div className="info-box">
              <LockKeyhole size={17} />
              <span>
                Sensitive fields stay masked unless this staff session has the
                support_lookup.view_sensitive grant. Each reveal is audited.
              </span>
              {!revealed && canRevealSensitive && (
                <Btn
                  secondary
                  onClick={() => {
                    setRevealed(true);
                    setS((st) => {
                      const n = structuredClone(st);
                      log(
                        n,
                        `${selected.id} · support sensitive fields revealed`,
                        actor,
                      );
                      return n;
                    });
                  }}
                >
                  Reveal fields
                </Btn>
              )}
              {revealed && (
                <Btn secondary onClick={() => setRevealed(false)}>
                  Mask fields
                </Btn>
              )}
              {!canRevealSensitive && (
                <span className="muted">
                  Sensitive access is not granted to this staff session.
                </span>
              )}
            </div>
            <dl className="summary-list support-operational-list">
              <div>
                <dt>Submission record</dt>
                <dd>
                  {selected.kind === 'deposit'
                    ? selected.externalRef
                      ? `Submitted · ${revealed ? selected.externalRef : mask(selected.externalRef)}`
                      : 'Awaiting player reference'
                    : 'Not applicable'}
                </dd>
              </div>
              <div>
                <dt>Claim record</dt>
                <dd>
                  {selected.kind === 'withdrawal'
                    ? selected.payoutRef
                      ? `Payout claimed · ${revealed ? selected.payoutRef : mask(selected.payoutRef)}`
                      : 'No payout claim recorded'
                    : 'Not applicable'}
                </dd>
              </div>
              <div>
                <dt>Provider outcome</dt>
                <dd>{providerOutcome}</dd>
              </div>
              <div>
                <dt>Notifications</dt>
                <dd>In-app delivery recorded · Telegram sample delivery</dd>
              </div>
              <div>
                <dt>Linked record</dt>
                <dd>
                  {selected.related ? (
                    <button
                      className="text-link"
                      onClick={() => setSelectedId(selected.related!)}
                    >
                      {selected.related} · Open linked record{' '}
                      <ArrowUpRight size={14} />
                    </button>
                  ) : (
                    'No linked manual deposit or obligation'
                  )}
                </dd>
              </div>
            </dl>
            <h3 className="timeline-title">Immutable activity timeline</h3>
            <ol className="timeline">
              {selected.timeline.map((e, i) => (
                <li key={`${e.time}-${i}`}>
                  <i />
                  <div>
                    <b>{e.text}</b>
                    <span>
                      {/provider/i.test(e.actor)
                        ? 'PROVIDER'
                        : /system/i.test(e.actor)
                          ? 'SYSTEM'
                          : /player/i.test(e.actor)
                            ? 'PLAYER'
                            : /sara|dawit|liya/i.test(e.actor)
                              ? 'STAFF'
                              : 'AGENT'}{' '}
                      · {e.actor} · {new Date(e.time).toLocaleString('en-GB')}
                    </span>
                  </div>
                </li>
              ))}
            </ol>
          </Panel>
          <Panel title={`Player context · ${selected.player}`}>
            <div className="mini-stat-row">
              <span>
                Transactions <b>{playerContext.length}</b>
              </span>
              <span>
                Deposits{' '}
                <b>
                  {
                    playerContext.filter(
                      (p) => p.kind === 'deposit' || p.kind === 'manual',
                    ).length
                  }
                </b>
              </span>
              <span>
                Withdrawals{' '}
                <b>
                  {playerContext.filter((p) => p.kind === 'withdrawal').length}
                </b>
              </span>
              <span>
                Requested{' '}
                <b>
                  {birr(playerContext.reduce((sum, p) => sum + p.amount, 0))}
                </b>
              </span>
            </div>
            <DataTable
              heads={['Reference', 'Type', 'Amount', 'Status', '']}
              rows={playerContext.map((p) => [
                <button
                  className="table-ref"
                  onClick={() => setSelectedId(p.id)}
                >
                  <b>{p.id}</b>
                </button>,
                title(p.kind),
                birr(p.amount),
                <Badge value={p.status} />,
                <Btn secondary onClick={() => setSelectedId(p.id)}>
                  Open
                </Btn>,
              ])}
            />
          </Panel>
          <Panel title="Internal case notes">
            <div className="support-notes">
              {notes.length ? (
                notes.map((n) => (
                  <article className="support-note" key={n.id}>
                    <div>
                      <b>{n.actor}</b>
                      <span>{new Date(n.created).toLocaleString('en-GB')}</span>
                    </div>
                    <p>{n.text}</p>
                  </article>
                ))
              ) : (
                <p className="muted">No notes yet for this payment.</p>
              )}
            </div>
            <div className="support-note-compose">
              <label className="field">
                <span>Append staff note</span>
                <textarea
                  className="demo-input support-note-input"
                  value={note}
                  onChange={(e) => setNote(e.target.value)}
                  placeholder="Record the next investigation finding"
                  rows={3}
                />
              </label>
              {noteError && (
                <div className="form-error" role="alert">
                  {noteError}
                </div>
              )}
              <div className="button-row">
                <Btn onClick={addNote}>Append case note</Btn>
                <small className="muted">
                  Staff-visible, append-only and audited.
                </small>
              </div>
            </div>
          </Panel>
        </div>
      )}
    </div>
  );
}

function Performance() {
  const { s, agent } = useDemo();
  const [period, setPeriod] = useState('Last 7 days');
  const a = s.agents.find((a) => a.id === agent)!;
  return (
    <>
      <div className="table-toolbar">
        <Picker
          label="Performance period"
          value={period}
          onChange={setPeriod}
          options={['Today', 'Last 7 days', 'Last 30 days']}
        />
        <span>Illustrative performance fixture · {period}</span>
      </div>
      <div className="stats-grid">
        <Stat
          label="Network rank"
          value={`#${a.rank}`}
          note="Weighted completion + responsiveness"
          icon={BarChart3}
        />
        <Stat
          label="Completion rate"
          value={period === 'Today' ? '96.4%' : '98.6%'}
          note="Routed terminal requests only"
          icon={CircleCheck}
        />
        <Stat
          label="Average response"
          value={period === 'Last 30 days' ? '1m 32s' : '1m 14s'}
          note="First agent action after assignment"
          icon={Clock}
        />
        <Stat
          label="Ranking confidence"
          value="High"
          note="Above minimum sample size"
          icon={ShieldCheck}
        />
      </div>
      <Panel title="Agent leaderboard">
        <DataTable
          heads={['Rank', 'Agent', 'Lifecycle', 'Sample score']}
          rows={s.agents.map((a) => [
            `#${a.rank}`,
            <b>{a.name}</b>,
            <Badge value={a.status} />,
            `${99 - a.rank * 2}.4`,
          ])}
        />
      </Panel>
    </>
  );
}
