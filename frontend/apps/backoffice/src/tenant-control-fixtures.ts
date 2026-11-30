import {tenantAdminFixtureScope as scope} from './tenant-admin-scope';
import type {FeatureObservation, TenantControlsRead} from './tenant-controls';

// Supplied for this tenant and session. Agent/funding worklist observations have different subjects and clocks.
const features: FeatureObservation[] = [
  {scope, key: 'manual_deposits', version: 5, boundary: true, enabled: true, dependencyMet: false, effective: false},
  {scope, key: 'deposit_proof_upload', version: 2, boundary: true, enabled: true, dependencyMet: true, effective: true},
  {scope, key: 'outbound_webhooks', version: 2, boundary: false, enabled: true, dependencyMet: true, effective: false},
  {scope, key: 'telegram_notifications', version: 1, boundary: true, enabled: false, dependencyMet: false, effective: false},
  {scope, key: 'withdrawal_payout_proof_required', version: 3, boundary: true, enabled: true, dependencyMet: true,
    effective: true, proofThreshold: {amount: '2500.00', currency: 'ETB'}},
  {scope, key: 'player_withdrawal_cancel', version: 2, boundary: true, enabled: true, dependencyMet: null, effective: true},
  {scope, key: 'agent_topup_requests', version: 3, boundary: true, enabled: false, dependencyMet: true, effective: false},
  {scope, key: 'agent_cashout_requests', version: 1, boundary: true, enabled: false, dependencyMet: true, effective: false},
  {scope, key: 'parent_subagent_transfers', version: 4, boundary: true, enabled: false, dependencyMet: true, effective: false},
  {scope, key: 'tenant_reconciliation_feed', version: 2, boundary: true, enabled: true, dependencyMet: true, effective: true}
];

export const tenantControlsFixture: TenantControlsRead = {
  scope, features: {scope, complete: true, rows: features},
  routing: {scope, version: 3, idleEligible: false},
  presence: {scope, version: 2, disconnectGraceSeconds: 30, mobileGraceSeconds: 180},
  emergencies: {scope, complete: true, rows: [
    {scope, status: 'ACTIVE', affectedEntryCount: 0, dimensions: [{kind: 'DIRECTION', direction: 'DEPOSITS'},
      {kind: 'THRESHOLD', above: {amount: '10000.00', currency: 'ETB'}, below: null}],
      reference: 'EC-DEMO-01', activatedAt: '2026-11-29T10:00:00Z', expiresAt: '2026-11-29T14:00:00Z',
      reason: 'Review of high-value deposit requests.', activator: 'STAFF-DEMO-02', cancelsWithdrawals: false},
    {scope, status: 'ACTIVE', dimensions: [{kind: 'DIRECTION', direction: 'WITHDRAWALS'}], affectedEntryCount: null, reference: 'EC-DEMO-02',
      activatedAt: '2026-11-29T11:00:00Z', expiresAt: null, reason: 'Withdrawal incident review.',
      activator: 'STAFF-DEMO-03', cancelsWithdrawals: true},
    {scope, status: 'ACTIVE', dimensions: [{kind: 'AGENT', reference: 'AG-DEMO-14'}], affectedEntryCount: null,
      reference: 'EC-DEMO-03', activatedAt: '2026-11-29T11:15:00Z', expiresAt: null, reason: 'Assignment coverage review.',
      activator: 'STAFF-DEMO-03', cancelsWithdrawals: false}
  ]},
  history: {scope, complete: true, rows: [
    {scope, key: 'agent_topup_requests', actor: 'STAFF-DEMO-04', at: '2026-11-28T08:00:00Z',
      oldVersion: 2, version: 3, before: true, after: false}
  ]},
  approvals: {scope, complete: true, rows: [
    {scope, action: 'TRANSFER_POLICY_APPROVE', status: 'PENDING', reference: 'AP-DEMO-01', version: 5,
      proposer: 'STAFF-DEMO-05', allowRiskFrozenRecipient: true, proposedAt: '2026-11-29T11:30:00Z',
      expiresAt: '2026-11-29T15:00:00Z'}
  ]}
};
