'use client';
import { useEffect, useState } from 'react';
import {
  KeyRound,
  Plus,
  Copy,
  ShieldCheck,
  Code2,
  Play,
  RotateCw,
  LockKeyhole,
  Info,
  ArrowUpRight,
  CheckCircle2,
  Clock,
} from 'lucide-react';
import {
  Dialog,
  DialogContent,
  DialogTitle,
  DialogDescription,
} from '@/components/ui/dialog';
import {
  AlertDialog,
  AlertDialogContent,
  AlertDialogTitle,
  AlertDialogDescription,
} from '@/components/ui/alert-dialog';
import { Tabs, TabsList, TabsTrigger, TabsContent } from '@/components/ui/tabs';
import {
  useDemo,
  Btn,
  Picker,
  Field,
  Tick,
  Panel,
  Badge,
  DataTable,
  SearchBox,
  Stat,
  CopyValue,
} from '@/lib/demo-context';
import { log } from '@/lib/demo-engine';
import {
  API_CAPABILITIES,
  seedCredentials,
  generateCredential,
  rotateCredential,
  revokeCredential,
  credentialStatus,
  signRequest,
  testCredential,
  type DemoCredential,
} from '@/lib/api-demo';
import { MFA } from './journeys';
const endpoints = [
  {
    label: 'Integration health',
    method: 'GET',
    path: '/v1/health',
    capability: 'Health',
  },
  {
    label: 'Create checkout session',
    method: 'POST',
    path: '/v1/checkout-sessions',
    capability: 'Checkout sessions',
  },
  {
    label: 'Transaction feed',
    method: 'GET',
    path: '/v2/transactions',
    capability: 'Transaction feed',
  },
  {
    label: 'Daily statement',
    method: 'GET',
    path: '/v2/statements/2026-09-05',
    capability: 'Statements',
  },
];
const endpointBody = JSON.stringify(
  {
    direction: 'DEPOSIT',
    player: { provider_player_id: 'PL-1008' },
    amount_policy: {
      type: 'FIXED',
      amount: { amount: '2000.00', currency: 'ETB' },
    },
    methods: ['TELEBIRR'],
    locale: 'en',
  },
  null,
  2,
);
export function ApiCredentials() {
  const { s, setS, actor, notice, nav } = useDemo();
  const keys =
    (s.records.apiCredentials as DemoCredential[] | undefined) ??
    seedCredentials();
  const [tab, setTab] = useState('keys');
  const [env, setEnv] = useState('SANDBOX');
  const [search, setSearch] = useState('');
  const [manager, setManager] = useState('');
  const [target, setTarget] = useState('');
  const [mutation, setMutation] = useState('');
  const [name, setName] = useState('Abay cashier sandbox');
  const [days, setDays] = useState('90');
  const [capabilities, setCapabilities] = useState<string[]>([
    ...API_CAPABILITIES,
  ]);
  const [reason, setReason] = useState('');
  const [mfa, setMfa] = useState('');
  const [checked, setChecked] = useState(false);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);
  const [shown, setShown] = useState<{
    record: DemoCredential;
    secret: string;
  } | null>(null);
  const [saved, setSaved] = useState(false);
  const [testKey, setTestKey] = useState(keys[0]?.id ?? '');
  const [testSecret, setTestSecret] = useState('');
  const [endpoint, setEndpoint] = useState(endpoints[0].path);
  const [testCase, setTestCase] = useState('Valid request');
  const [result, setResult] = useState('');
  const [headers, setHeaders] = useState('');
  const [tick, setTick] = useState(Date.now());
  useEffect(() => {
    const interval = setInterval(() => setTick(Date.now()), 30000);
    return () => clearInterval(interval);
  }, []);
  const current = keys.find((k) => k.id === manager);
  const targetKey = keys.find((k) => k.id === target);
  const ep = endpoints.find((e) => e.path === endpoint)!;
  const filtered = keys.filter(
    (k) =>
      k.environment === env &&
      `${k.id} ${k.name}`.toLowerCase().includes(search.toLowerCase()),
  );
  function begin(action: string, id = '') {
    setTarget(id);
    setMutation(action);
    setManager('');
    setError('');
    setReason('');
    setMfa('');
    setChecked(false);
    setBusy(false);
  }
  function commit(records: DemoCredential[], message: string) {
    setS((st) => {
      const next = structuredClone(st);
      next.records.apiCredentials = records;
      log(next, `API credentials - ${message}`, actor);
      return next;
    });
  }
  async function change() {
    setError('');
    setBusy(true);
    try {
      if (mfa !== '123456') throw Error('Enter demo MFA 123456.');
      if (reason.trim().length < 5)
        throw Error('Add a reason of at least 5 characters.');
      if (mutation === 'revoke' && !checked)
        throw Error('Acknowledge that this stops authentication for this key.');
      if (mutation === 'generate') {
        const next = await generateCredential({
          name,
          environment: env,
          days: Number(days),
          capabilities,
        });
        commit(
          [next.record, ...keys],
          `generated ${next.record.id}: ${reason}`,
        );
        setShown(next);
        setSaved(false);
        setTestKey(next.record.id);
      } else {
        if (!targetKey) throw Error('Credential no longer exists.');
        if (mutation === 'rotate') {
          const next = await rotateCredential(targetKey);
          commit(
            keys.map((k) => (k.id === targetKey.id ? next.record : k)),
            `rotated signing secret for ${targetKey.id}; 15-minute sample overlap: ${reason}`,
          );
          setShown(next);
          setSaved(false);
        } else if (mutation === 'replace') {
          if (['REVOKED', 'EXPIRED'].includes(credentialStatus(targetKey)))
            throw Error('Replace an active credential.');
          const next = await generateCredential({
            name: targetKey.name + ' (replacement)',
            environment: targetKey.environment,
            days: 90,
            capabilities: JSON.parse(targetKey.capabilities),
          });
          next.record.lineage = targetKey.lineage;
          next.record.integration = targetKey.integration;
          next.record.tenant = targetKey.tenant;
          commit(
            [
              next.record,
              ...keys.map((k) =>
                k.id === targetKey.id ? revokeCredential(k, reason) : k,
              ),
            ],
            `replaced ${targetKey.id} with ${next.record.id}; lineage retained: ${reason}`,
          );
          setShown(next);
          setSaved(false);
          setTestKey(next.record.id);
        } else if (mutation === 'finish') {
          if (credentialStatus(targetKey) !== 'ROTATING')
            throw Error('No rotation overlap is open.');
          commit(
            keys.map((k) =>
              k.id === targetKey.id
                ? { ...k, previousDigest: undefined, overlapUntil: undefined }
                : k,
            ),
            `ended rotation overlap for ${targetKey.id}: ${reason}`,
          );
        } else if (mutation === 'revoke') {
          commit(
            keys.map((k) =>
              k.id === targetKey.id ? revokeCredential(k, reason) : k,
            ),
            `revoked ${targetKey.id}: ${reason}`,
          );
        }
      }
      setMutation('');
      notice('Credential change recorded in the demo audit trail.');
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(false);
    }
  }
  async function test() {
    setResult('');
    setHeaders('');
    setBusy(true);
    try {
      const key = keys.find((k) => k.id === testKey);
      if (!key) throw Error('Select a demo key.');
      if (!testSecret.startsWith('DEMO_ONLY_'))
        throw Error(
          'Paste the one-time demo signing secret from a generated or rotated key.',
        );
      const now = Date.now();
      const timestamp =
        Math.floor(now / 1000) - (testCase === 'Expired timestamp' ? 600 : 0);
      const body = ep.method === 'POST' ? endpointBody : '';
      const signed = await signRequest(
        testSecret,
        ep.method,
        ep.path,
        String(timestamp),
        body,
      );
      const outcome = await testCredential(
        key,
        testSecret,
        testCase === 'Wrong environment' ? 'PRODUCTION' : 'SANDBOX',
        timestamp,
        ep.capability,
        {
          method: ep.method,
          path: ep.path,
          body,
          signature:
            testCase === 'Invalid signature'
              ? '0'.repeat(64)
              : signed.signature,
        },
        now,
      );
      setHeaders(
        JSON.stringify(
          {
            'X-LalaPay-Key-Id': key.id,
            'X-LalaPay-Timestamp': String(timestamp),
            'X-LalaPay-Signature':
              testCase === 'Invalid signature'
                ? '0'.repeat(64)
                : signed.signature,
            ...(ep.method === 'POST'
              ? { 'Idempotency-Key': 'demo-' + crypto.randomUUID() }
              : {}),
          },
          null,
          2,
        ),
      );
      const response = outcome.error
        ? {
            error: {
              code: outcome.error,
              message: 'Rejected by the local credential simulator.',
            },
          }
        : ep.capability === 'Checkout sessions'
          ? {
              session: {
                token: 'DEMO_SESSION_TOKEN',
                embed_url:
                  'https://sandbox.lalapay.example/checkout/demo-session',
                direction: 'DEPOSIT',
                expires_at: new Date(now + 1200000).toISOString(),
              },
              demo: true,
            }
          : ep.capability === 'Health'
            ? {
                integration: key.integration,
                environment: 'SANDBOX',
                status: 'healthy',
                demo: true,
              }
            : ep.capability === 'Statements'
              ? {
                  date: '2026-09-05',
                  state: 'FINAL',
                  currency: 'ETB',
                  confirmed_amount: '8000.00',
                  demo: true,
                }
              : { data: [], scope: key.lineage, demo: true };
      setResult(`HTTP ${outcome.code}\n${JSON.stringify(response, null, 2)}`);
      commit(
        keys.map((k) =>
          k.id === key.id && outcome.code < 300
            ? { ...k, lastUsed: new Date(now).toISOString() }
            : k,
        ),
        `local request test ${ep.method} ${ep.path} for ${key.id}: HTTP ${outcome.code}`,
      );
    } catch (e) {
      setResult((e as Error).message);
    } finally {
      setBusy(false);
    }
  }
  const displaySecret = (
    <>
      <DialogTitle>
        Your{' '}
        {shown?.record.version === '1' ? 'API key' : 'rotated signing secret'}{' '}
        is ready
      </DialogTitle>
      <DialogDescription>
        Shown once. Only non-secret metadata is saved in this browser.
      </DialogDescription>
      {shown && (
        <div className="form-stack">
          <div className="info-box">
            <ShieldCheck size={19} />
            <span>
              Fictional sandbox credentials. These cannot authenticate against a
              real Lalapay API.
            </span>
          </div>
          <div className="api-secret-block">
            <span>Key ID</span>
            <CopyValue value={shown.record.id} />
          </div>
          <div className="api-secret-block">
            <span>Signing secret · copy now</span>
            <CopyValue value={shown.secret} />
          </div>
          <div className="summary-list">
            <div>
              <dt>Environment</dt>
              <dd>SANDBOX</dd>
            </div>
            <div>
              <dt>Integration</dt>
              <dd>{shown.record.integration}</dd>
            </div>
            <div>
              <dt>Secret version</dt>
              <dd>v{shown.record.version}</dd>
            </div>
          </div>
          <Tick checked={saved} onChange={setSaved}>
            I saved the sample secret. It will not be shown again after closing.
          </Tick>
          <div className="button-row">
            <Btn secondary disabled={!saved} onClick={() => setShown(null)}>
              Done
            </Btn>
            <Btn
              disabled={!saved}
              onClick={() => {
                setTestKey(shown.record.id);
                setTestSecret(shown.secret);
                setShown(null);
                setTab('test');
                setResult('');
              }}
            >
              Use in request tester <ArrowUpRight size={15} />
            </Btn>
          </div>
        </div>
      )}
    </>
  );
  return (
    <>
      <div className="api-heading">
        <div>
          <span className="eyebrow">DEVELOPER ACCESS</span>
          <h2>Connect your cashier to Lalapay.</h2>
          <p>Create and manage credentials for your tenant integration.</p>
        </div>
        <Btn disabled={env === 'PRODUCTION'} onClick={() => begin('generate')}>
          <Plus size={16} /> Generate API key
        </Btn>
      </div>
      <div className="stats-grid">
        <Stat
          label="Active sandbox keys"
          value={String(
            keys.filter((k) =>
              ['ACTIVE', 'ROTATING'].includes(credentialStatus(k, tick)),
            ).length,
          )}
          note="Bound to Abay Gaming"
          icon={KeyRound}
        />
        <Stat
          label="Authentication"
          value="HMAC-SHA256"
          note="Key ID + timestamp + signature"
          icon={ShieldCheck}
        />
        <Stat
          label="Default rate limit"
          value="300 / min"
          note="Checkout creation: 60 / min"
          icon={Clock}
        />
        <Stat
          label="Production access"
          value="Not certified"
          note="Requires platform certification"
          icon={LockKeyhole}
        />
      </div>
      <Tabs value={tab} onValueChange={(v) => setTab(String(v))}>
        <TabsList className="api-tabs">
          <TabsTrigger value="keys">API keys</TabsTrigger>
          <TabsTrigger value="test">Request tester</TabsTrigger>
          <TabsTrigger value="reference">Integration reference</TabsTrigger>
        </TabsList>
        <TabsContent value="keys">
          <Panel>
            <div className="table-toolbar">
              <SearchBox
                value={search}
                onChange={setSearch}
                placeholder="Search key name or ID"
              />
              <Picker
                label="API environment"
                value={env}
                onChange={setEnv}
                options={['SANDBOX', 'PRODUCTION']}
              />
              <span className="muted">
                Tenant: Abay Gaming · integration: demo-abay-cashier
              </span>
            </div>
            {env === 'PRODUCTION' ? (
              <div className="padded form-stack">
                <div className="info-box">
                  <LockKeyhole size={18} />
                  Production key issuance is blocked until integration
                  certification is complete. Paydrom remains uncertified and
                  disabled.
                </div>
                <Btn secondary onClick={() => nav('integrations', 'platform')}>
                  View platform integration setup
                </Btn>
              </div>
            ) : (
              <DataTable
                heads={[
                  'Name / key ID',
                  'Environment',
                  'Status',
                  'Secret version',
                  'Expires',
                  '',
                ]}
                rows={filtered.map((k) => [
                  <div className="table-label">
                    <b>{k.name}</b>
                    <small>{k.id}</small>
                  </div>,
                  <Badge value="SANDBOX" />,
                  <Badge value={credentialStatus(k, tick)} />,
                  `v${k.version}`,
                  new Date(k.expiresAt).toLocaleDateString('en-GB'),
                  <Btn secondary onClick={() => setManager(k.id)}>
                    Manage
                  </Btn>,
                ])}
              />
            )}
          </Panel>
          <div className="info-box">
            <Info size={18} />
            <span>
              Signing secrets are shown once and never saved in browser storage
              or the audit trail. Seeded keys have metadata only; generate or
              rotate a key to try signing.
            </span>
          </div>
          <Panel title="Recent credential activity">
            <DataTable
              heads={['Time', 'Actor', 'Event']}
              rows={s.audit
                .filter((e) => e.text.startsWith('API credentials'))
                .slice(0, 8)
                .map((e) => [
                  new Date(e.time).toLocaleTimeString('en-GB'),
                  e.actor,
                  e.text,
                ])}
            />
          </Panel>
        </TabsContent>
        <TabsContent value="test">
          <div className="two-columns api-test-grid">
            <Panel title="Sign a sample request">
              <div className="padded form-stack">
                <div className="info-box">
                  <Play size={17} />
                  All signing and validation run locally. No request is sent to
                  a server.
                </div>
                <Picker
                  label="Key to test"
                  value={testKey}
                  onChange={(v) => {
                    setTestKey(v);
                    setTestSecret('');
                    setResult('');
                    setHeaders('');
                  }}
                  options={keys.map((k) => ({
                    value: k.id,
                    label: `${k.name} · ${credentialStatus(k)}`,
                  }))}
                />
                <Field
                  label="Demo signing secret"
                  type="password"
                  autoComplete="off"
                  value={testSecret}
                  onChange={(e) => setTestSecret(e.target.value)}
                  placeholder="DEMO_ONLY_..."
                  hint="Use a secret generated on this page. Never paste a real credential."
                />
                <Picker
                  label="API endpoint"
                  value={endpoint}
                  onChange={(v) => {
                    setEndpoint(v);
                    setResult('');
                  }}
                  options={endpoints.map((e) => ({
                    value: e.path,
                    label: `${e.method} ${e.path}`,
                  }))}
                />
                <Picker
                  label="Request test scenario"
                  value={testCase}
                  onChange={setTestCase}
                  options={[
                    'Valid request',
                    'Invalid signature',
                    'Expired timestamp',
                    'Wrong environment',
                  ]}
                />
                {ep.method === 'POST' && (
                  <pre className="api-code">{endpointBody}</pre>
                )}
                <Btn disabled={busy} onClick={test}>
                  <Play size={16} />
                  {busy ? 'Checking…' : 'Run local request test'}
                </Btn>
              </div>
            </Panel>
            <Panel title="Request & response">
              <div className="padded form-stack">
                {headers ? (
                  <>
                    <span className="eyebrow">SIGNED REQUEST HEADERS</span>
                    <pre className="api-code">{headers}</pre>
                  </>
                ) : (
                  <p className="muted">
                    Generate a sandbox key, then run a request to see its
                    signature and simulated response.
                  </p>
                )}
                {result && (
                  <>
                    <span className="eyebrow">SIMULATED RESPONSE</span>
                    <pre
                      className={`api-code ${result.startsWith('HTTP 2') ? 'api-code-success' : ''}`}
                      role="status"
                    >
                      {result}
                    </pre>
                  </>
                )}
              </div>
            </Panel>
          </div>
        </TabsContent>
        <TabsContent value="reference">
          <div className="two-columns">
            <Panel title="Request signing">
              <div className="padded form-stack">
                <p>
                  Send the key ID, Unix timestamp and request signature. The
                  timestamp must be within ±300 seconds.
                </p>
                <pre className="api-code">
                  {
                    'canonical = METHOD + "\\n" + PATH + "\\n"\n          + TIMESTAMP + "\\n" + SHA256_HEX(BODY)\n\nsignature = HEX(HMAC_SHA256(signing_secret, canonical))'
                  }
                </pre>
                <pre className="api-code">
                  {
                    'X-LalaPay-Key-Id: <key_id>\nX-LalaPay-Timestamp: <unix_seconds>\nX-LalaPay-Signature: <hex_signature>\nIdempotency-Key: <unique_request_id>'
                  }
                </pre>
                <p className="muted">
                  Hash the raw request body, or the empty string for an empty
                  body. Checkout-session creation requires an Idempotency-Key.
                  Do not use Bearer authentication.
                </p>
              </div>
            </Panel>
            <Panel title="Integration configuration">
              <div className="padded form-stack">
                <div className="summary-list">
                  <div>
                    <dt>Tenant</dt>
                    <dd>Abay Gaming · TN-001</dd>
                  </div>
                  <div>
                    <dt>Credential binding</dt>
                    <dd>Key → integration → tenant</dd>
                  </div>
                  <div>
                    <dt>Sandbox base URL</dt>
                    <dd>sandbox.lalapay.example</dd>
                  </div>
                  <div>
                    <dt>Callback ingress</dt>
                    <dd>/v1/callbacks/demo-abay-cashier</dd>
                  </div>
                  <div>
                    <dt>Secret storage</dt>
                    <dd>Production: KMS reference only</dd>
                  </div>
                </div>
                <p className="muted">
                  The .example address is illustrative. This demo does not
                  expose a real API or receive callbacks.
                </p>
                <div className="info-box">
                  Secret rotation keeps the same key and lineage with a
                  15-minute demo overlap. Credential replacement issues a new
                  key ID and revokes the old key atomically, preserving its
                  lineage.
                </div>
                <p className="muted">
                  Webhook signing uses a separate endpoint secret:
                  HMAC-SHA256(secret, timestamp + "." + raw_body), in
                  X-Signature with X-Timestamp.
                </p>
              </div>
            </Panel>
          </div>
          <Panel title="Available endpoints">
            <DataTable
              heads={['Method', 'Path', 'Purpose']}
              rows={endpoints.map((e) => [
                e.method,
                <code>{e.path}</code>,
                e.label,
              ])}
            />
          </Panel>
        </TabsContent>
      </Tabs>
      <Dialog open={!!manager} onOpenChange={(v) => !v && setManager('')}>
        <DialogContent className="demo-dialog">
          <DialogTitle>{current?.name}</DialogTitle>
          <DialogDescription>
            Credential metadata · signing secrets cannot be revealed again
          </DialogDescription>
          {current && (
            <div className="form-stack">
              <CopyValue value={current.id} />
              <Badge value={credentialStatus(current, tick)} />
              <dl className="summary-list">
                <div>
                  <dt>Integration</dt>
                  <dd>{current.integration}</dd>
                </div>
                <div>
                  <dt>Capabilities</dt>
                  <dd>{JSON.parse(current.capabilities).join(', ')}</dd>
                </div>
                <div>
                  <dt>Lineage</dt>
                  <dd>{current.lineage}</dd>
                </div>
                <div>
                  <dt>Created</dt>
                  <dd>{new Date(current.createdAt).toLocaleString('en-GB')}</dd>
                </div>
                <div>
                  <dt>Last used (sample)</dt>
                  <dd>
                    {current.lastUsed
                      ? new Date(current.lastUsed).toLocaleString('en-GB')
                      : 'Never'}
                  </dd>
                </div>
                {credentialStatus(current, tick) === 'ROTATING' && (
                  <div>
                    <dt>Old secret valid until</dt>
                    <dd>
                      {new Date(current.overlapUntil!).toLocaleString('en-GB')}
                    </dd>
                  </div>
                )}
              </dl>
              <div className="button-row">
                <Btn
                  secondary
                  disabled={credentialStatus(current) !== 'ACTIVE'}
                  onClick={() => begin('rotate', current.id)}
                >
                  <RotateCw size={15} /> Rotate secret
                </Btn>
                <Btn
                  secondary
                  disabled={
                    !['ACTIVE', 'ROTATING'].includes(credentialStatus(current))
                  }
                  onClick={() => begin('replace', current.id)}
                >
                  Replace key
                </Btn>
                {credentialStatus(current) === 'ROTATING' && (
                  <Btn secondary onClick={() => begin('finish', current.id)}>
                    End overlap
                  </Btn>
                )}
                <Btn
                  danger
                  disabled={current.status === 'REVOKED'}
                  onClick={() => begin('revoke', current.id)}
                >
                  Revoke key
                </Btn>
              </div>
            </div>
          )}
        </DialogContent>
      </Dialog>
      <Dialog
        open={!!mutation && mutation !== 'revoke'}
        onOpenChange={(v) => !v && !busy && setMutation('')}
      >
        <DialogContent className="demo-dialog">
          <DialogTitle>
            {mutation === 'generate'
              ? 'Generate sandbox API key'
              : mutation === 'rotate'
                ? 'Rotate signing secret'
                : mutation === 'replace'
                  ? 'Replace API credential'
                  : 'End secret rotation overlap'}
          </DialogTitle>
          <DialogDescription>
            {mutation === 'generate'
              ? 'Tenant-bound sample credentials for Abay Gaming.'
              : `${targetKey?.name} · ${targetKey?.id}`}
          </DialogDescription>
          <div className="form-stack">
            {mutation === 'generate' ? (
              <>
                <Field
                  label="Key name"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                />
                <Picker
                  label="Key expiry"
                  value={days}
                  onChange={setDays}
                  options={[
                    { value: '30', label: 'Expires in 30 days' },
                    { value: '90', label: 'Expires in 90 days' },
                    { value: '365', label: 'Expires in 1 year' },
                  ]}
                />
                <div className="form-stack">
                  <b>Allowed API capabilities</b>
                  {API_CAPABILITIES.map((c) => (
                    <Tick
                      key={c}
                      checked={capabilities.includes(c)}
                      onChange={(v) =>
                        setCapabilities((cs) =>
                          v ? [...cs, c] : cs.filter((x) => x !== c),
                        )
                      }
                    >
                      {c}
                    </Tick>
                  ))}
                </div>
              </>
            ) : (
              <div className="info-box">
                {mutation === 'rotate'
                  ? 'A new signing secret is shown once. Both secrets verify for a 15-minute sample overlap; key ID and lineage stay the same.'
                  : mutation === 'replace'
                    ? 'A new key ID is issued and the previous key is revoked in one change. Existing transaction history remains attached to the same lineage.'
                    : 'The previous secret stops verifying immediately. The current secret continues to work.'}
              </div>
            )}
            <Field
              label="Reason / audit note"
              value={reason}
              onChange={(e) => setReason(e.target.value)}
              placeholder="Set up the sandbox cashier integration"
            />
            <MFA value={mfa} setValue={setMfa} />
            {error && (
              <div className="form-error" role="alert">
                {error}
              </div>
            )}
            <Btn disabled={busy} onClick={change}>
              {busy
                ? 'Working…'
                : mutation === 'generate'
                  ? 'Generate API key'
                  : 'Confirm change'}
            </Btn>
          </div>
        </DialogContent>
      </Dialog>
      <AlertDialog
        open={mutation === 'revoke'}
        onOpenChange={(v) => !v && !busy && setMutation('')}
      >
        <AlertDialogContent className="demo-dialog">
          <AlertDialogTitle>Revoke {targetKey?.name}?</AlertDialogTitle>
          <AlertDialogDescription>
            The key and all its signing-secret versions will stop
            authenticating. Existing payment records remain unchanged.
          </AlertDialogDescription>
          <Field
            label="Revocation reason"
            value={reason}
            onChange={(e) => setReason(e.target.value)}
          />
          <MFA value={mfa} setValue={setMfa} />
          <Tick checked={checked} onChange={setChecked}>
            I understand this key will no longer authenticate.
          </Tick>
          {error && (
            <div className="form-error" role="alert">
              {error}
            </div>
          )}
          <div className="button-row">
            <Btn secondary disabled={busy} onClick={() => setMutation('')}>
              Keep key
            </Btn>
            <Btn danger disabled={busy} onClick={change}>
              Revoke key
            </Btn>
          </div>
        </AlertDialogContent>
      </AlertDialog>
      <Dialog
        open={!!shown}
        onOpenChange={(v) => !v && saved && setShown(null)}
      >
        <DialogContent className="demo-dialog" showCloseButton={saved}>
          {displaySecret}
        </DialogContent>
      </Dialog>
    </>
  );
}
