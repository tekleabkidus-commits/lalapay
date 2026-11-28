import assert from 'node:assert/strict';
import { seed, execute, available, held, cents } from '../lib/demo-engine.ts';
import { screens, menus } from '../lib/demo-catalog.ts';
let passed = 0;
function test(name, fn) {
  try {
    fn();
    passed++;
    console.log(`PASS ${name}`);
  } catch (e) {
    console.error(`FAIL ${name}: ${e.message}`);
    process.exitCode = 1;
  }
}
const cmd = (s, c) =>
  execute(s, { realm: 'agent', agent: 'a1', actor: 'Hana Tesfaye', ...c });
function deposit(n = 200000) {
  let s = cmd(seed(), {
    type: 'create',
    kind: 'deposit',
    amount: n,
    method: 'Telebirr',
    realm: 'player',
  });
  const id = s.lastPayment;
  s = cmd(s, {
    type: 'submit',
    id,
    reference: 'TEST-UNIQUE-001',
    realm: 'player',
  });
  return { s, id };
}
function withdrawal() {
  let s = cmd(seed(), {
    type: 'create',
    kind: 'withdrawal',
    amount: 200000,
    method: 'Telebirr',
    destination: '0911223344',
    realm: 'player',
  });
  const id = s.lastPayment;
  s = cmd(s, { type: 'simulate-hold', id });
  return { s, id };
}
for (const n of [200000, 180000, 250000])
  test(`deposit ${n / 100}: credit equals float debit once`, () => {
    let { s, id } = deposit();
    const balance = s.agents[0].balance,
      wallet = s.wallet;
    s = cmd(s, { type: 'confirm', id, amount: n, checked: true });
    assert.equal(available(s, 'a1').locked, 275000 + n);
    s = cmd(s, { type: 'simulate-final', id });
    assert.equal(s.agents[0].balance, balance - n);
    assert.equal(s.wallet, wallet + n);
    assert.throws(() => cmd(s, { type: 'simulate-final', id }));
  });
test('fractional money validation', () => {
  assert.equal(cents('2000.25'), 200025);
  for (const n of ['-1', '0', '1.001', 'Infinity', '2e3'])
    assert.throws(() => cents(n));
});
test('whitespace duplicate submission rejected', () => {
  const s = cmd(seed(), {
    type: 'create',
    kind: 'deposit',
    amount: 200000,
    method: 'Telebirr',
    realm: 'player',
  });
  assert.throws(
    () =>
      cmd(s, {
        type: 'submit',
        id: s.lastPayment,
        reference: ' FT260906301 ',
        realm: 'player',
      }),
    /reference/i,
  );
});
test('submitted deposits cannot expire', () => {
  const { s, id } = deposit();
  assert.throws(() => cmd(s, { type: 'simulate-expire', id }));
});
test('PNF releases reservation with no money movement', () => {
  let { s, id } = deposit();
  const a = available(s, 'a1'),
    wallet = s.wallet;
  s = cmd(s, { type: 'pnf', id, reason: 'No matching incoming payment' });
  assert.equal(available(s, 'a1').available, a.available + 200000);
  assert.equal(s.wallet, wallet);
});
test('upward float rejection preserves original payment', () => {
  let { s, id } = deposit();
  s.agents[0].balance = available(s, 'a1').reserved + available(s, 'a1').locked;
  const snapshot = JSON.stringify(s);
  assert.throws(
    () => cmd(s, { type: 'confirm', id, amount: 250000, checked: true }),
    /float/i,
  );
  assert.equal(JSON.stringify(s), snapshot);
});
test('explicit selection cannot overreserve agent float', () => {
  let s = seed();
  for (let i = 0; i < 8; i++) {
    s = cmd(s, {
      type: 'create',
      kind: 'deposit',
      amount: 5000000,
      method: 'Telebirr',
      realm: 'player',
      agent: 'a1',
    });
    for (const a of s.agents) assert.ok(available(s, a.id).available >= 0);
  }
});
test('no agent deposits reserve nothing', () => {
  let s = seed();
  const before = available(s, 'a1');
  s = cmd(s, {
    type: 'create',
    kind: 'deposit',
    amount: 200000,
    method: 'Telebirr',
    scenario: 'no-agent',
    realm: 'player',
  });
  assert.equal(s.payments[0].status, 'NO_AGENT');
  assert.deepEqual(available(s, 'a1'), before);
});
test('deposit recovery retains lock and definitive failure releases it', () => {
  let { s, id } = deposit();
  s = cmd(s, { type: 'confirm', id, checked: true });
  const a = available(s, 'a1');
  s = cmd(s, { type: 'simulate-timeout', id });
  assert.deepEqual(available(s, 'a1'), a);
  s = cmd(s, { type: 'simulate-failure', id });
  assert.equal(available(s, 'a1').locked, a.locked - 200000);
});
test('pending withdrawal holds cannot overreserve player funds', () => {
  let s = seed();
  s = cmd(s, {
    type: 'create',
    kind: 'withdrawal',
    amount: 1500000,
    method: 'Telebirr',
    destination: '0911223344',
    realm: 'player',
  });
  const a = s.lastPayment;
  s = cmd(s, {
    type: 'create',
    kind: 'withdrawal',
    amount: 1500000,
    method: 'Telebirr',
    destination: '0911223344',
    realm: 'player',
  });
  const b = s.lastPayment;
  s = cmd(s, { type: 'simulate-hold', id: a });
  s = cmd(s, { type: 'simulate-hold', id: b });
  assert.equal(s.payments.find((p) => p.id === b).status, 'HOLD_FAILED');
  assert.ok(s.wallet - held(s) >= 0);
});
test('hold pending cannot be cancelled with uncertain outcome', () => {
  const s = cmd(seed(), {
    type: 'create',
    kind: 'withdrawal',
    amount: 200000,
    method: 'Telebirr',
    destination: '0911223344',
    realm: 'player',
  });
  assert.throws(() =>
    cmd(s, {
      type: 'cancel',
      id: s.lastPayment,
      realm: 'player',
      reason: 'Changed mind',
    }),
  );
});
test('withdrawal increases float only at finality once', () => {
  let { s, id } = withdrawal();
  const bal = s.agents[0].balance;
  s = cmd(s, { type: 'start', id });
  s = cmd(s, { type: 'claim', id, reference: 'TEST-PAYOUT-001' });
  assert.equal(s.agents[0].balance, bal);
  s = cmd(s, { type: 'simulate-timeout', id });
  assert.equal(s.agents[0].balance, bal);
  s = cmd(s, { type: 'simulate-final', id });
  assert.equal(s.agents[0].balance, bal + 200000);
  assert.throws(() => cmd(s, { type: 'simulate-final', id }));
});
test('payout claim locks normal cancel and redirect', () => {
  let { s, id } = withdrawal();
  s = cmd(s, { type: 'start', id });
  s = cmd(s, { type: 'claim', id, reference: 'TEST-PAYOUT-002' });
  assert.throws(() =>
    cmd(s, { type: 'cancel', id, reason: 'Wrong account', checked: true }),
  );
  assert.throws(() =>
    cmd(s, {
      type: 'redirect',
      id,
      reason: 'Agent unable to pay',
      checked: true,
    }),
  );
});
test('player cancellation waits for proven release', () => {
  let { s, id } = withdrawal();
  const h = held(s);
  s = cmd(s, {
    type: 'cancel',
    id,
    realm: 'player',
    reason: 'Player requested cancellation',
  });
  assert.equal(held(s), h);
  s = cmd(s, { type: 'simulate-final', id });
  assert.equal(held(s), h - 200000);
});
test('processing requires explicit unpaid assertion', () => {
  let { s, id } = withdrawal();
  s = cmd(s, { type: 'start', id });
  assert.throws(() =>
    cmd(s, { type: 'redirect', id, reason: 'Agent unable to pay' }),
  );
  assert.throws(() =>
    cmd(s, { type: 'cancel', id, reason: 'Invalid account' }),
  );
});
test('redirect excludes every previous agent and exhausts safely', () => {
  let { s, id } = withdrawal();
  const dst = s.payments[0].destination;
  for (let i = 0; i < 3; i++) {
    const p = s.payments.find((p) => p.id === id);
    s = cmd(s, {
      type: 'redirect',
      id,
      agent: p.agent,
      reason: 'Agent unable to pay',
    });
  }
  const p = s.payments.find((p) => p.id === id);
  assert.equal(p.status, 'CANCEL_PENDING');
  assert.equal(p.destination, dst);
  assert.equal(new Set(p.priorAgents).size, 3);
});
test('invalid destination cannot redirect', () => {
  const { s, id } = withdrawal();
  assert.throws(() =>
    cmd(s, { type: 'redirect', id, reason: 'Invalid account number' }),
  );
});
test('method-specific withdrawal destinations validated', () => {
  assert.throws(() =>
    cmd(seed(), {
      type: 'create',
      kind: 'withdrawal',
      amount: 200000,
      method: 'Telebirr',
      destination: '1000234567890',
      realm: 'player',
    }),
  );
  assert.throws(() =>
    cmd(seed(), {
      type: 'create',
      kind: 'withdrawal',
      amount: 200000,
      method: 'CBE Birr',
      destination: '0911223344',
      realm: 'player',
    }),
  );
});
for (const action of ['paid', 'redirect', 'cancel'])
  test(`frozen ${action} requires independent approval`, () => {
    let s = seed();
    const id = 'WD-240808';
    s = cmd(s, {
      type: 'propose',
      id,
      realm: 'backoffice',
      actor: 'Sara Mekonnen',
      action,
      reference: 'TEST-FROZEN-001',
      mfa: '123456',
      reason: 'Evidence reviewed',
      evidence: 'Verified demo bank receipt and provider report',
    });
    const ap = s.approvals[0].id;
    assert.throws(
      () =>
        cmd(s, {
          type: 'approve',
          id: ap,
          realm: 'backoffice',
          actor: 'Sara Mekonnen',
          mfa: '123456',
        }),
      /Self-approval/,
    );
    s = cmd(s, {
      type: 'approve',
      id: ap,
      realm: 'backoffice',
      actor: 'Dawit Bekele',
      mfa: '123456',
    });
    assert.equal(
      s.payments.find((p) => p.id === id).status,
      action === 'paid'
        ? 'PAYOUT_CLAIMED'
        : action === 'redirect'
          ? 'AGENT_ASSIGNED'
          : 'CANCEL_PENDING',
    );
  });
test('staff negative received amount cannot be proposed', () => {
  const { s, id } = deposit();
  assert.throws(() =>
    cmd(s, {
      type: 'propose',
      id,
      realm: 'backoffice',
      actor: 'Sara Mekonnen',
      action: 'confirm',
      amount: -100,
      mfa: '123456',
      reason: 'Adjustment',
      evidence: 'Verified sample receipt',
    }),
  );
});
test('stale proposal can be rejected but cannot be approved', () => {
  let { s, id } = deposit();
  s = cmd(s, {
    type: 'propose',
    id,
    realm: 'backoffice',
    actor: 'Sara Mekonnen',
    action: 'confirm',
    amount: 200000,
    mfa: '123456',
    reason: 'On behalf',
    evidence: 'Verified sample receipt',
  });
  const ap = s.approvals[0].id;
  s = cmd(s, { type: 'confirm', id, checked: true });
  assert.throws(
    () =>
      cmd(s, {
        type: 'approve',
        id: ap,
        realm: 'backoffice',
        actor: 'Dawit Bekele',
        mfa: '123456',
      }),
    /changed/,
  );
  s = cmd(s, {
    type: 'reject',
    id: ap,
    realm: 'backoffice',
    actor: 'Dawit Bekele',
    mfa: '123456',
  });
  assert.equal(s.approvals[0].status, 'REJECTED');
});
test('paid proposal rechecks reference at approval', () => {
  let s = seed();
  s = cmd(s, {
    type: 'propose',
    id: 'WD-240808',
    realm: 'backoffice',
    actor: 'Sara Mekonnen',
    action: 'paid',
    reference: 'TEST-RACE-001',
    mfa: '123456',
    reason: 'Verified paid',
    evidence: 'Verified external payment proof',
  });
  const ap = s.approvals[0].id;
  s = cmd(s, {
    type: 'claim',
    id: 'WD-240804',
    agent: 'a2',
    reference: 'TEST-RACE-001',
  });
  assert.throws(
    () =>
      cmd(s, {
        type: 'approve',
        id: ap,
        realm: 'backoffice',
        actor: 'Dawit Bekele',
        mfa: '123456',
      }),
    /reference/,
  );
});
test('blocked and wrong agents cannot confirm deposits', () => {
  let { s, id } = deposit();
  assert.throws(() =>
    cmd(s, { type: 'confirm', id, agent: 'a2', checked: true }),
  );
  s.agents[0].status = 'BLOCKED';
  assert.throws(
    () => cmd(s, { type: 'confirm', id, checked: true }),
    /restricted/,
  );
});
test('manual deposit stays with initiating agent and valid recovery', () => {
  let s = seed();
  const c = {
    type: 'create',
    kind: 'manual',
    amount: 100000,
    method: 'M-Pesa',
    agent: 'a2',
    realm: 'agent',
    reference: 'TEST-MANUAL-001',
    reason: 'Late payment received',
    mfa: '123456',
    checked: true,
    related: 'DP-240809',
  };
  s = cmd(s, c);
  assert.equal(s.payments[0].agent, 'a2');
  assert.equal(s.payments[0].related, 'DP-240809');
  assert.throws(() => cmd(seed(), { ...c, agent: 'a1' }));
  assert.throws(() => cmd(seed(), { ...c, related: 'DP-240801' }));
});
test('feature and emergency controls gate new work', () => {
  let s = seed();
  s.settings.paused = true;
  assert.throws(() =>
    cmd(s, {
      type: 'create',
      kind: 'deposit',
      amount: 200000,
      method: 'Telebirr',
      realm: 'player',
    }),
  );
  s.settings.paused = false;
  s.settings.deposits = false;
  assert.throws(() =>
    cmd(s, {
      type: 'create',
      kind: 'deposit',
      amount: 200000,
      method: 'Telebirr',
      realm: 'player',
    }),
  );
});
test('all portal navigation destinations exist', () => {
  const ids = screens.map((s) => s.id);
  for (const [realm, pages] of Object.entries(menus))
    for (const id of pages) assert.ok(ids.includes(id), `${realm}/${id}`);
});
console.log(`\n${passed} checks passed.`);
