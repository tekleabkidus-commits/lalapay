import type { RecordRow } from './demo-engine';
export const API_CAPABILITIES = [
  'Checkout sessions',
  'Transaction feed',
  'Statements',
] as const;
export type DemoCredential = RecordRow & {
  environment: string;
  integration: string;
  tenant: string;
  lineage: string;
  createdAt: string;
  expiresAt: string;
  version: string;
  capabilities: string;
  secretDigest: string;
  previousDigest?: string;
  overlapUntil?: string;
  lastUsed?: string;
};
const hex = (b: ArrayBuffer | Uint8Array) =>
  Array.from(
    new Uint8Array(b instanceof Uint8Array ? (b.buffer as ArrayBuffer) : b),
    (v) => v.toString(16).padStart(2, '0'),
  ).join('');
export async function digest(text: string) {
  return hex(
    await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)),
  );
}
function newSecret() {
  return 'DEMO_ONLY_' + hex(crypto.getRandomValues(new Uint8Array(32)));
}
export function credentialStatus(k: DemoCredential, now = Date.now()) {
  if (k.status === 'REVOKED') return 'REVOKED';
  if (Date.parse(k.expiresAt) <= now) return 'EXPIRED';
  return k.overlapUntil && Date.parse(k.overlapUntil) > now
    ? 'ROTATING'
    : 'ACTIVE';
}
export async function generateCredential(
  input: {
    name: string;
    environment: string;
    days: number;
    capabilities: string[];
  },
  now = Date.now(),
) {
  if (input.environment !== 'SANDBOX')
    throw Error(
      'Production credentials require certification. This demo generates sandbox samples only.',
    );
  if (input.name.trim().length < 3)
    throw Error('Use a key name of at least 3 characters.');
  if (![30, 90, 365].includes(input.days))
    throw Error('Choose a supported key lifetime.');
  if (
    !input.capabilities.length ||
    input.capabilities.some(
      (c) => !API_CAPABILITIES.includes(c as (typeof API_CAPABILITIES)[number]),
    )
  )
    throw Error('Select at least one supported API capability.');
  const secret = newSecret();
  const id = 'demo_sb_' + crypto.randomUUID().replaceAll('-', '').slice(0, 20);
  const record: DemoCredential = {
    id,
    name: input.name.trim(),
    detail: 'Abay Gaming cashier integration',
    status: 'ACTIVE',
    value: 'Sandbox',
    environment: 'SANDBOX',
    integration: 'demo-abay-cashier',
    tenant: 'TN-001',
    lineage: 'lin_' + crypto.randomUUID(),
    createdAt: new Date(now).toISOString(),
    expiresAt: new Date(now + input.days * 86400000).toISOString(),
    version: '1',
    capabilities: JSON.stringify(input.capabilities),
    secretDigest: await digest(secret),
  };
  return { record, secret };
}
export async function rotateCredential(
  record: DemoCredential,
  now = Date.now(),
) {
  if (credentialStatus(record, now) !== 'ACTIVE')
    throw Error(
      'Only an active key without an open rotation window can be rotated.',
    );
  const secret = newSecret();
  return {
    secret,
    record: {
      ...record,
      version: String(Number(record.version) + 1),
      secretDigest: await digest(secret),
      previousDigest: record.secretDigest,
      overlapUntil: new Date(now + 15 * 60000).toISOString(),
      status: 'ACTIVE',
    } as DemoCredential,
  };
}
export function revokeCredential(record: DemoCredential, reason: string) {
  if (record.status === 'REVOKED')
    throw Error('This key has already been revoked.');
  if (reason.trim().length < 5)
    throw Error('Add a revocation reason of at least 5 characters.');
  return {
    ...record,
    status: 'REVOKED',
    note: reason.trim(),
    previousDigest: undefined,
    overlapUntil: undefined,
  } as DemoCredential;
}
export async function signRequest(
  secret: string,
  method: string,
  path: string,
  timestamp: string,
  body: string,
) {
  if (!secret.startsWith('DEMO_ONLY_'))
    throw Error('Use a demo signing secret generated on this page.');
  const bodyHash = await digest(body);
  const canonical = [method.toUpperCase(), path, timestamp, bodyHash].join(
    '\n',
  );
  const key = await crypto.subtle.importKey(
    'raw',
    new TextEncoder().encode(secret),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign'],
  );
  const signature = hex(
    await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(canonical)),
  );
  return { signature, bodyHash, canonical };
}
export async function testCredential(
  record: DemoCredential,
  secret: string,
  environment: string,
  timestamp: number,
  capability: string,
  request: { method: string; path: string; body: string; signature: string },
  now = Date.now(),
) {
  if (record.environment !== environment)
    return { code: 401, error: 'ENVIRONMENT_MISMATCH' };
  if (['REVOKED', 'EXPIRED'].includes(credentialStatus(record, now)))
    return { code: 401, error: 'CREDENTIAL_' + credentialStatus(record, now) };
  if (Math.abs(Math.floor(now / 1000) - timestamp) > 300)
    return { code: 401, error: 'TIMESTAMP_OUTSIDE_REPLAY_WINDOW' };
  const hash = await digest(secret);
  const isCurrent = hash === record.secretDigest;
  const isOverlap =
    record.previousDigest === hash &&
    Date.parse(record.overlapUntil ?? '') > now;
  if (!isCurrent && !isOverlap)
    return { code: 401, error: 'SIGNATURE_INVALID' };
  const expected = await signRequest(
    secret,
    request.method,
    request.path,
    String(timestamp),
    request.body,
  );
  if (request.signature !== expected.signature)
    return { code: 401, error: 'SIGNATURE_INVALID' };
  if (
    capability !== 'Health' &&
    !JSON.parse(record.capabilities).includes(capability)
  )
    return { code: 403, error: 'CAPABILITY_NOT_ALLOWED' };
  return { code: capability === 'Checkout sessions' ? 201 : 200, error: null };
}
export function seedCredentials(): DemoCredential[] {
  return [
    {
      id: 'demo_sb_abay_cashier_001',
      name: 'Cashier integration',
      detail: 'Abay Gaming cashier integration',
      status: 'ACTIVE',
      value: 'Sandbox',
      environment: 'SANDBOX',
      integration: 'demo-abay-cashier',
      tenant: 'TN-001',
      lineage: 'lin_demo_abay_001',
      createdAt: '2026-09-01T09:00:00Z',
      expiresAt: '2027-09-01T09:00:00Z',
      version: '1',
      capabilities: JSON.stringify(API_CAPABILITIES),
      secretDigest: '',
      lastUsed: '2026-09-06T20:00:00Z',
    },
    {
      id: 'demo_sb_legacy_002',
      name: 'Retired staging key',
      detail: 'Abay Gaming cashier integration',
      status: 'REVOKED',
      value: 'Sandbox',
      environment: 'SANDBOX',
      integration: 'demo-abay-cashier',
      tenant: 'TN-001',
      lineage: 'lin_demo_abay_002',
      createdAt: '2026-08-01T09:00:00Z',
      expiresAt: '2026-09-01T09:00:00Z',
      version: '1',
      capabilities: JSON.stringify(['Transaction feed']),
      secretDigest: '',
      note: 'Replaced after staging migration',
    },
  ];
}
