import {depositFixtures, walletAssignmentFixture, type DepositReviewFixture} from './deposit-fixtures';
import {withdrawalFixtures, type WithdrawalReviewFixture} from './withdrawal-fixtures';

export type WorkKind = 'deposits' | 'withdrawals';
type Owner = Readonly<{tenantId: string; agentId: string}>;
type Envelope = Owner & Readonly<{resourceId: string; assignmentVersion: string; method: 'bank' | 'wallet'; minutesAtObservation: number}>;
export type WorkRow =
  | (Envelope & {kind: 'deposits'; record: DepositReviewFixture})
  | (Envelope & {kind: 'withdrawals'; record: WithdrawalReviewFixture});
export type AssignedWorkFixture = Readonly<{
  scope: 'bound' | 'unbound' | 'removed';
  owner: Owner | null;
  revision: string;
  observedAt: string;
  fresh: boolean;
  rows: readonly WorkRow[];
}>;

// Each row has an explicit fictional assignment, payment-method snapshot and timer observation.
// No record, permission or timer is constructed from an address, a URL or the device clock.
const owner = {tenantId:'tenant-demo', agentId:'agent-demo'} as const;
const binding = {...owner, assignmentVersion:'1', method:'bank'} as const;
const current: AssignedWorkFixture = {
  scope:'bound', owner, revision:'1', observedAt:'2026-09-10T09:00:00Z', fresh:true,
  rows:[
    {...binding, kind:'deposits', resourceId:'downward', record:depositFixtures.downward, minutesAtObservation:3},
    {...binding, kind:'deposits', resourceId:'awaiting', record:depositFixtures.awaiting, minutesAtObservation:8},
    {...binding, kind:'deposits', resourceId:'wallet-awaiting', method:'wallet', record:walletAssignmentFixture, minutesAtObservation:5},
    {...binding, kind:'withdrawals', resourceId:'assigned', record:withdrawalFixtures.assigned, minutesAtObservation:2},
    {...binding, kind:'withdrawals', resourceId:'processing', record:withdrawalFixtures.processing, minutesAtObservation:6},
  ],
};
export const assignedWorkExamples = {
  current, empty:{...current,rows:[]}, stale:{...current,fresh:false},
  unbound:{...current,scope:'unbound',owner:null}, removed:{...current,scope:'removed',owner:null},
} as const satisfies Record<string, AssignedWorkFixture>;
