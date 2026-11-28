import assert from 'node:assert/strict';
import { createHmac, createHash } from 'node:crypto';
import {
  generateCredential,
  rotateCredential,
  revokeCredential,
  credentialStatus,
  signRequest,
  testCredential as verifyCredential,
  seedCredentials,
} from '../lib/api-demo.ts';
import { menus } from '../lib/demo-catalog.ts';
const now = Date.UTC(2026, 8, 7, 0, 0, 0);
async function testCredential(
  record,
  secret,
  environment,
  timestamp,
  capability,
  time,
) {
  const request = { method: 'GET', path: '/v1/health', body: '' };
  const { signature } = await signRequest(
    secret,
    request.method,
    request.path,
    String(timestamp),
    request.body,
  );
  return verifyCredential(
    record,
    secret,
    environment,
    timestamp,
    capability,
    { ...request, signature },
    time,
  );
}
let passed = 0;
async function test(name, fn) {
  try {
    await fn();
    passed++;
    console.log('PASS ' + name);
  } catch (e) {
    console.error('FAIL ' + name + ': ' + e.message);
    process.exitCode = 1;
  }
}
const input = {
  name: 'Test cashier',
  environment: 'SANDBOX',
  days: 90,
  capabilities: ['Checkout sessions', 'Transaction feed'],
};
await test('generated keys are distinct and secrets are excluded from metadata', async () => {
  const a = await generateCredential(input, now),
    b = await generateCredential(input, now);
  assert.notEqual(a.record.id, b.record.id);
  assert.notEqual(a.secret, b.secret);
  assert.ok(a.secret.startsWith('DEMO_ONLY_'));
  assert.ok(!JSON.stringify(a.record).includes(a.secret));
  assert.equal(a.record.tenant, 'TN-001');
});
await test('production issuance and invalid capabilities are blocked', async () => {
  await assert.rejects(() =>
    generateCredential({ ...input, environment: 'PRODUCTION' }, now),
  );
  await assert.rejects(() =>
    generateCredential({ ...input, capabilities: ['Agents'] }, now),
  );
  await assert.rejects(() =>
    generateCredential({ ...input, capabilities: [] }, now),
  );
});
await test('HMAC canonicalization matches the integration contract', async () => {
  const a = await generateCredential(input, now);
  const body = '{"amount":"2000.00"}';
  const timestamp = String(now / 1000);
  const signed = await signRequest(
    a.secret,
    'POST',
    '/v1/checkout-sessions',
    timestamp,
    body,
  );
  const hash = createHash('sha256').update(body).digest('hex');
  const expected = ['POST', '/v1/checkout-sessions', timestamp, hash].join(
    '\n',
  );
  assert.equal(signed.canonical, expected);
  assert.equal(
    signed.signature,
    createHmac('sha256', a.secret).update(expected).digest('hex'),
  );
});
await test('empty GET bodies hash the empty string', async () => {
  const a = await generateCredential(input, now);
  const signed = await signRequest(
    a.secret,
    'GET',
    '/v1/health',
    String(now / 1000),
    '',
  );
  assert.equal(signed.bodyHash, createHash('sha256').update('').digest('hex'));
});
await test('valid key authenticates and environment mismatch fails', async () => {
  const a = await generateCredential(input, now);
  assert.equal(
    (
      await testCredential(
        a.record,
        a.secret,
        'SANDBOX',
        now / 1000,
        'Health',
        now,
      )
    ).code,
    200,
  );
  assert.equal(
    (
      await testCredential(
        a.record,
        a.secret,
        'PRODUCTION',
        now / 1000,
        'Health',
        now,
      )
    ).code,
    401,
  );
});
await test('unknown secret, expired timestamp and unavailable capability fail', async () => {
  const a = await generateCredential(input, now);
  assert.equal(
    (
      await testCredential(
        a.record,
        'DEMO_ONLY_wrong',
        'SANDBOX',
        now / 1000,
        'Health',
        now,
      )
    ).code,
    401,
  );
  assert.equal(
    (
      await testCredential(
        a.record,
        a.secret,
        'SANDBOX',
        now / 1000 - 301,
        'Health',
        now,
      )
    ).code,
    401,
  );
  assert.equal(
    (
      await testCredential(
        a.record,
        a.secret,
        'SANDBOX',
        now / 1000,
        'Statements',
        now,
      )
    ).code,
    403,
  );
});
await test('rotation retains key lineage and supports a bounded overlap', async () => {
  const a = await generateCredential(input, now);
  const b = await rotateCredential(a.record, now);
  assert.equal(b.record.id, a.record.id);
  assert.equal(b.record.lineage, a.record.lineage);
  assert.equal(credentialStatus(b.record, now), 'ROTATING');
  assert.equal(
    (
      await testCredential(
        b.record,
        a.secret,
        'SANDBOX',
        now / 1000,
        'Health',
        now,
      )
    ).code,
    200,
  );
  assert.equal(
    (
      await testCredential(
        b.record,
        b.secret,
        'SANDBOX',
        now / 1000,
        'Health',
        now,
      )
    ).code,
    200,
  );
  const later = now + 16 * 60000;
  assert.equal(
    (
      await testCredential(
        b.record,
        a.secret,
        'SANDBOX',
        later / 1000,
        'Health',
        later,
      )
    ).code,
    401,
  );
  assert.equal(
    (
      await testCredential(
        b.record,
        b.secret,
        'SANDBOX',
        later / 1000,
        'Health',
        later,
      )
    ).code,
    200,
  );
});
await test('revocation denies both signing-secret versions', async () => {
  const a = await generateCredential(input, now);
  const b = await rotateCredential(a.record, now);
  const revoked = revokeCredential(b.record, 'Test revocation');
  for (const secret of [a.secret, b.secret])
    assert.equal(
      (
        await testCredential(
          revoked,
          secret,
          'SANDBOX',
          now / 1000,
          'Health',
          now,
        )
      ).code,
      401,
    );
  await assert.rejects(() => rotateCredential(revoked, now));
});
await test('expired credentials fail authentication', async () => {
  const a = await generateCredential(input, now);
  const later = now + 91 * 86400000;
  assert.equal(credentialStatus(a.record, later), 'EXPIRED');
  assert.equal(
    (
      await testCredential(
        a.record,
        a.secret,
        'SANDBOX',
        later / 1000,
        'Health',
        later,
      )
    ).code,
    401,
  );
});
await test('API credentials are reachable from backoffice, not agent/player', async () => {
  assert.ok(menus.backoffice.includes('api-credentials'));
  assert.ok(!menus.agent.includes('api-credentials'));
  assert.ok(!menus.player.includes('api-credentials'));
  assert.ok(seedCredentials().every((k) => k.secretDigest === ''));
});
await test('tampered signatures and request content fail authentication', async () => {
  const a = await generateCredential(input, now);
  const request = {
    method: 'POST',
    path: '/v1/checkout-sessions',
    body: '{"amount":"2000.00"}',
  };
  const { signature } = await signRequest(
    a.secret,
    request.method,
    request.path,
    String(now / 1000),
    request.body,
  );
  for (const tamper of [
    { signature: '0'.repeat(64) },
    { body: '{"amount":"9000.00"}' },
    { path: '/v2/transactions' },
    { method: 'GET' },
  ]) {
    const result = await verifyCredential(
      a.record,
      a.secret,
      'SANDBOX',
      now / 1000,
      'Checkout sessions',
      { ...request, signature, ...tamper },
      now,
    );
    assert.equal(result.code, 401);
    assert.equal(result.error, 'SIGNATURE_INVALID');
  }
});
console.log(`\n${passed} API checks passed.`);
