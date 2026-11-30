import {tenantAdminFixtureScope as scope} from './tenant-admin-scope';
import type {StaffAccessObservation, StaffProfile} from './staff-access';

const first = {subject: 'staff-fixture-reviewer', publicRef: '384ef168-6202-4034-930c-accb0eaa3451'};
const second = {subject: scope.staff, publicRef: '01799858-560d-428a-ba38-355641872283'};
const third = {subject: 'staff-fixture-former', publicRef: '63df7e24-d698-4dc3-b9dc-fd4255c5e4da'};
const directory: StaffProfile[] = [
  {...first, scope, mask: '•••• 4012', status: 'ACTIVE', mfaEnrolled: true},
  {...second, scope, mask: '•••• 7528', status: 'ACTIVE', mfaEnrolled: true},
  {...third, scope, mask: '•••• 0683', status: 'DISABLED', mfaEnrolled: null}
];
export const staffAccessFixture: StaffAccessObservation = {
  directory: {scope, complete: true, rows: directory},
  memberships: {scope, complete: true, rows: [
    {...first, scope, templates: ['FIN']}, {...second, scope, templates: ['OWN']}, {...third, scope, templates: []}
  ]},
  roles: {scope, complete: true, rows: [
    {scope, template: 'FIN', permission: 'deposits.view', roleGrant: true, inBoundary: true},
    {scope, template: 'FIN', permission: 'float_transfers.correct', roleGrant: true, inBoundary: true},
    {scope, template: 'FIN', permission: 'agents.topup_balance', roleGrant: true, inBoundary: false}
  ]},
  overrides: {scope, complete: true, rows: [
    {...first, scope, permission: 'deposits.view', roleGrant: true, inBoundary: true, override: 'DENY', effective: false},
    {...first, scope, permission: 'float_transfers.correct', roleGrant: true, inBoundary: true, override: 'NONE', effective: true},
    {...first, scope, permission: 'agents.topup_balance', roleGrant: true, inBoundary: false, override: 'ALLOW', effective: false}
  ]},
  approvals: {scope, complete: true, rows: [
    {scope, permission: 'float_transfers.correct', approvalRef: '287f638c-55ed-4703-bf8c-8468b8d135fb', makerRef: first.publicRef, checkerRef: null,
      subjectRef: 'FT-LOCAL-REVIEW', status: 'PENDING', expiresAt: '2026-11-30T12:00:00Z'}
  ]}
};
