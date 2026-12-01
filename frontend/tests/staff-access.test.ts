import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {StaffAccess} from '../apps/backoffice/src/StaffAccess';
import {staffAccessFixture as data} from '../apps/backoffice/src/staff-access-fixtures';
import {canViewStaffAccess, readProfileAccess, readRoleCatalog, readStaffDirectory, readTransferApprovals,
  type StaffAccessObservation, type StaffApproval} from '../apps/backoffice/src/staff-access';
import {tenantAdminFixtureContext as current, type TenantAdminContext} from '../apps/backoffice/src/tenant-admin-scope';

const [first, self, former] = data.directory.rows;
const approval = data.approvals.rows[0];
const html = (context: TenantAdminContext | null, observation: StaffAccessObservation | null = data) =>
  renderToStaticMarkup(createElement(StaffAccess, {context, observation}));
const withGrants = (...grants: string[]) => ({...current, grants});
const approvals = (...rows: StaffApproval[]) => ({...data, approvals: {...data.approvals, rows}});

describe('tenant staff access observations', () => {
  it('renders masked staff, status, enrollment, selected profile and distinct checker requirement', () => {
    const view = html(current);
    for (const text of [first.mask, self.mask, former.mask, first.publicRef, 'Disabled', 'Enrolled', 'Unavailable',
      'Finance Manager', 'Permission overrides', 'Not granted to your tenant', 'Transfer correction approvals', 'No checker recorded']) expect(view).toContain(text);
    for (const text of [first.subject, self.subject, former.subject, self.publicRef, 'password', '<form', 'href=']) expect(view).not.toContain(text);
  });

  it('describes the configured threshold for top-ups and mandatory dual approval for transfer corrections', () => {
    const rows = data.roles.rows;
    const topupRole = rows.find(row => row.permission === 'agents.topup_balance')!;
    const correctionRole = rows.find(row => row.permission === 'float_transfers.correct')!;
    const view = (row: typeof topupRole) => html(withGrants('roles.manage'), {...data, roles: {...data.roles, rows: [row]}});
    expect(view(topupRole)).toContain('Fresh MFA. A distinct checker is required if the top-up exceeds a configured dual-approval threshold.');
    expect(view(correctionRole)).toContain('Fresh MFA and a distinct checker');
    expect(view(correctionRole)).not.toContain('threshold');
    expect(view({...topupRole, permission: 'roles.manage'})).not.toContain('threshold');
  });

  it.each([null, {...current, current: false}, {...current, realm: 'agent' as const}, {...current, realm: 'saas' as const},
    {...current, revision: NaN}, {...current, asOf: 'invalid'}, withGrants('settings.financial.view')])('withdraws the entire view on missing current authority', context => {
    expect(canViewStaffAccess(context)).toBe(false);
    const view = html(context);
    for (const value of [first.mask, first.publicRef, approval.subjectRef, 'Role grants']) expect(view).not.toContain(value);
  });

  it.each([{tenant: 'another'}, {staff: 'another'}, {session: 'another'}, {revision: 7}, {asOf: '2026-11-29T12:00:01Z'}])('rejects every section on observation scope mismatch', change => {
    const context = {...current, ...change};
    expect(readStaffDirectory(context, data)).toBeNull();
    expect(readRoleCatalog(context, data)).toBeNull();
    expect(readProfileAccess(context, data, first.publicRef)).toBeNull();
    expect(readTransferApprovals(context, data)).toBeNull();
  });

  it('independently rechecks viewer grants for directory, role assignments, overrides and approval fields', () => {
    const directory = html(withGrants('users.manage'));
    expect(directory).toContain(first.mask);
    for (const value of ['Finance Manager', 'Assigned roles', 'Role grants', 'Permission overrides', approval.subjectRef]) expect(directory).not.toContain(value);
    const role = html(withGrants('roles.manage'));
    expect(role).toContain('Finance Manager');
    for (const value of [first.mask, 'Assigned roles', 'Permission overrides', approval.subjectRef]) expect(role).not.toContain(value);
    const corrections = html(withGrants('float_transfers.correct'));
    expect(corrections).toContain(approval.subjectRef);
    expect(corrections).not.toContain(first.mask);
    expect(corrections).not.toContain('Role grants');
    const reviewed = readProfileAccess(withGrants('users.manage', 'users.manage_overrides'), data, first.publicRef);
    expect(reviewed?.templates).toBeNull();
    expect(reviewed?.overrides).toHaveLength(3);
    expect(readProfileAccess(current, data, self.publicRef)?.overrides).toBeNull();
  });

  it('keeps actual emptiness separate from incomplete, malformed and foreign entries', () => {
    expect(html(current, {...data, directory: {...data.directory, rows: []}})).toContain('No staff members');
    const bad = [null, {...first, scope: null}, {...first, mask: 'unmasked contact'}, {...first, publicRef: '12345'},
      {...first, scope: {...first.scope, tenant: 'foreign'}}, {...first, mfaEnrolled: 'false'}, {...first, status: 'SUSPENDED'}];
    for (const row of bad) {
      const observation = {...data, directory: {...data.directory, rows: [row]}} as StaffAccessObservation;
      expect(readStaffDirectory(current, observation)).toBeNull();
    }
    expect(readStaffDirectory(current, {...data, directory: {...data.directory, rows: [first, first]}})).toBeNull();
    expect(readStaffDirectory(current, {...data, directory: {...data.directory, rows: [first, {...self, subject: first.subject}]}})).toBeNull();
    expect(readStaffDirectory(current, {...data, directory: {...data.directory, complete: false}})).toBeNull();
    expect(html(current, null)).toContain('Staff directory unavailable');
  });

  it('discards raw extra fields before projection', () => {
    const dirty = {...first, privateContact: 'unmasked-private-value'};
    const observation = {...data, directory: {...data.directory, rows: [dirty]}};
    expect(readStaffDirectory(current, observation)?.[0]).not.toHaveProperty('privateContact');
    expect(html(current, observation)).not.toContain(dirty.privateContact);
  });

  it('rejects foreign or malformed membership and permission evidence without guessing grants', () => {
    const membership = data.memberships.rows[0];
    for (const row of [{...membership, subject: self.subject}, {...membership, templates: ['SUB']}, {...membership, templates: ['FIN', 'FIN']}]) {
      const observation = {...data, memberships: {...data.memberships, rows: [row]}} as StaffAccessObservation;
      expect(readProfileAccess(current, observation, first.publicRef)?.templates).toBeNull();
    }
    const role = data.roles.rows[0];
    expect(readRoleCatalog(current, {...data, roles: {...data.roles, rows: [{...role, scope: {...role.scope, revision: 99}}]}})).toBeNull();
    const [denied, allowed, locked] = data.overrides.rows;
    expect(readProfileAccess(current, data, first.publicRef)?.overrides?.map(row => row.effective)).toEqual([false, true, false]);
    for (const row of [{...denied, effective: true}, {...locked, effective: true}, {...allowed, subject: self.subject}]) {
      const observation = {...data, overrides: {...data.overrides, rows: [row]}};
      expect(readProfileAccess(current, observation, first.publicRef)?.overrides).toBeNull();
    }
    expect(readProfileAccess(current, data, former.publicRef)).toEqual({templates: [], overrides: []});
    expect(readProfileAccess(current, data, 'another')).toBeNull();
  });

  it('accepts only properly bound approval status, expiry and distinct checker evidence', () => {
    for (const row of [{...approval, permission: 'roles.manage'}, {...approval, makerRef: 'internal'}, {...approval, approvalRef: '1'},
      {...approval, subjectRef: 'WD-OTHER'}, {...approval, scope: {...approval.scope, staff: 'another'}},
      {...approval, status: 'EXPIRED'}, {...approval, status: 'UNKNOWN'}, {...approval, expiresAt: 'invalid'},
      {...approval, expiresAt: current.asOf}, {...approval, checkerRef: self.publicRef}, {...approval, status: 'APPROVED'},
      {...approval, status: 'EXECUTED', checkerRef: approval.makerRef}]) {
      expect(readTransferApprovals(current, approvals(row as StaffApproval))).toBeNull();
    }
    expect(readTransferApprovals(current, approvals(approval, approval))).toBeNull();
    const checked = {...approval, status: 'APPROVED' as const, checkerRef: self.publicRef};
    expect(readTransferApprovals(current, approvals(checked))?.[0]).toMatchObject({status: 'APPROVED', distinctChecker: true});
    expect(readTransferApprovals(current, approvals({...approval, status: 'EXPIRED', expiresAt: current.asOf}))?.[0].status).toBe('EXPIRED');
    expect(readTransferApprovals(current, approvals())).toEqual([]);
  });
});
