import {useId, useState} from 'react';
import {Button, ResponsiveTable} from '@lalapay/design-system';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import {canReadTenantAdmin, type TenantAdminContext} from './tenant-admin-scope';
import {canViewStaffAccess, readProfileAccess, readRoleCatalog, readStaffDirectory, readTransferApprovals,
  type RoleGrant, type StaffAccessObservation} from './staff-access';
import {staffAccessFixture} from './staff-access-fixtures';

export {canViewStaffAccess};
export const staffAccessCopy = {
  heading: 'Staff access', directory: 'Staff directory', profile: 'Staff profile', user: 'Staff member', reference: 'Public reference',
  status: 'Account status', mfa: 'MFA enrollment', enrolled: 'Enrolled', unenrolled: 'Not enrolled', unavailable: 'Unavailable',
  ACTIVE: 'Active', LOCKED: 'Locked', DISABLED: 'Disabled', denied: 'Staff access is restricted.',
  noStaff: 'No staff members in this observation.', noTemplates: 'No assigned roles', assigned: 'Assigned roles',
  roles: 'Role grants', template: 'Role template', permission: 'Permission', boundary: 'Tenant grant boundary',
  inBoundary: 'Within boundary', locked: 'Not granted to your tenant', roleGrant: 'Role grant', yes: 'Granted', no: 'Absent',
  override: 'User override', effective: 'Effective grant', allowed: 'Allowed', refused: 'Denied', NONE: 'None', ALLOW: 'Allow', DENY: 'Deny',
  profileGrants: 'Permission overrides', self: 'You cannot change your own role assignments or overrides.',
  noOverrides: 'No permission entries in this observation.', noRoles: 'No role grants in this observation.',
  ownBoundary: 'Only the platform can change the tenant grant boundary.', safeguards: 'Required safeguards',
  dual: 'Fresh MFA and a distinct checker', stepup: 'Fresh MFA', ordinary: 'Standard permission check',
  topupSafeguards: 'Fresh MFA. A distinct checker is required if the top-up exceeds a configured dual-approval threshold.',
  sod: 'Combining role administration and money movement for a non-owner raises a separation-of-duties advisory.',
  rosterLoad: 'Staff directory unavailable.', rolesLoad: 'Role grants unavailable.', overridesLoad: 'Permission overrides unavailable.',
  approvals: 'Transfer correction approvals', subject: 'Transfer reference', approvalState: 'Approval status', expiry: 'Expires (UTC)',
  approvalsLoad: 'Approval status unavailable.', noApprovals: 'No transfer correction approvals in this observation.',
  checked: 'Independent checker recorded', unchecked: 'No checker recorded', checkedBy: 'Independent review',
  coverage: 'Core dual-approval coverage requires two distinct active, MFA-enrolled holders of each required permission.',
  checker: 'A different holder of the correction permission must approve the exact proposal with fresh MFA.',
  PENDING: 'Pending', APPROVED: 'Approved', EXECUTED: 'Executed', EXPIRED: 'Expired', REJECTED: 'Rejected',
  OWN: 'Tenant Owner', ADM: 'Tenant Admin', FIN: 'Finance Manager', AGM: 'Agent Manager', RSK: 'Risk/Fraud Manager',
  SUP: 'Support', RPT: 'Reporting User', RO: 'Read Only',
  'deposits.view': 'View deposits', 'agents.topup_balance': 'Top up Agent float', 'roles.manage': 'Manage roles',
  'float_transfers.correct': 'Correct a float transfer'
};
const safeguards = {
  'deposits.view': 'ordinary',
  'agents.topup_balance': 'topupSafeguards',
  'roles.manage': 'stepup',
  'float_transfers.correct': 'dual'
} satisfies Record<RoleGrant['permission'], keyof typeof staffAccessCopy>;

type Props = {context: TenantAdminContext | null; observation?: StaffAccessObservation | null;
  copyPack?: Partial<typeof staffAccessCopy>};
type Translate = ReturnType<typeof createTranslator<typeof staffAccessCopy>>;

function Directory({context, observation, t}: {context: TenantAdminContext; observation: StaffAccessObservation | null; t: Translate}) {
  const rows = readStaffDirectory(context, observation);
  const [chosen, choose] = useState<string | null>(null);
  const selected = chosen === null ? rows?.[0] : rows?.find(row => row.publicRef === chosen);
  const profile = selected && readProfileAccess(context, observation, selected.publicRef);
  if (!rows?.length) return <p role="status">{t(rows ? 'noStaff' : 'rosterLoad')}</p>;
  const enrollment = (value: boolean | null) => t(value === null ? 'unavailable' : value ? 'enrolled' : 'unenrolled');
  return <>
    <ResponsiveTable caption={t('directory')} columns={[t('user'), t('status'), t('mfa')]} rows={rows.map(row => ({
      key: row.publicRef, cells: [<Button aria-pressed={selected?.publicRef === row.publicRef} onClick={() => choose(row.publicRef)}>{row.mask}</Button>,
        t(row.status), enrollment(row.mfaEnrolled)]
    }))}/>
    {selected && profile && <>
      <h3>{t('profile')} · {selected.mask}</h3>
      <dl className="staff-float-balances">
        <div><dt>{t('reference')}</dt><dd>{selected.publicRef}</dd></div>
        <div><dt>{t('status')}</dt><dd>{t(selected.status)}</dd></div>
        <div><dt>{t('mfa')}</dt><dd>{enrollment(selected.mfaEnrolled)}</dd></div>
        {canReadTenantAdmin(context, 'roles.manage') && <div><dt>{t('assigned')}</dt><dd>{profile.templates
          ? profile.templates.map(template => t(template)).join(', ') || t('noTemplates') : t('unavailable')}</dd></div>}
      </dl>
      {selected.subject === context.staff && <p>{t('self')}</p>}
      {selected.subject !== context.staff && canReadTenantAdmin(context, 'users.manage_overrides') && (profile.overrides?.length
        ? <ResponsiveTable caption={t('profileGrants')} columns={[t('permission'), t('roleGrant'), t('override'), t('boundary'), t('effective')]}
            rows={profile.overrides.map(row => ({key: row.permission, cells: [t(row.permission), t(row.roleGrant ? 'yes' : 'no'),
              t(row.override), t(row.inBoundary ? 'inBoundary' : 'locked'), t(row.effective ? 'allowed' : 'refused')]}))}/>
        : <p>{t(profile.overrides ? 'noOverrides' : 'overridesLoad')}</p>)}
    </>}
  </>;
}

export function StaffAccess({context, observation = staffAccessFixture, copyPack}: Props) {
  const heading = useId();
  const t = createTranslator(staffAccessCopy, copyPack);
  if (!context || !canViewStaffAccess(context)) return <p role="status">{t('denied')}</p>;
  const roles = readRoleCatalog(context, observation);
  const approvals = readTransferApprovals(context, observation);
  return <section aria-labelledby={heading} className="panel">
    <h2 id={heading}>{t('heading')}</h2>
    {canReadTenantAdmin(context, 'users.manage') && <Directory key={JSON.stringify([context.tenant, context.staff, context.session, context.revision, context.asOf])}
      context={context} observation={observation} t={t}/>}
    {canReadTenantAdmin(context, 'roles.manage') && <>
      <h3>{t('roles')}</h3>
      {roles?.length ? <><ResponsiveTable caption={t('roles')} columns={[t('template'), t('permission'), t('roleGrant'), t('boundary'), t('safeguards')]}
        rows={roles.map(row => ({key: `${row.template}/${row.permission}`, cells: [t(row.template), t(row.permission), t(row.roleGrant ? 'yes' : 'no'),
          t(row.inBoundary ? 'inBoundary' : 'locked'), t(safeguards[row.permission])]}))}/>
        <p>{t('ownBoundary')}</p><p>{t('sod')}</p><p>{t('coverage')}</p></> : <p>{t(roles ? 'noRoles' : 'rolesLoad')}</p>}
    </>}
    {canReadTenantAdmin(context, 'float_transfers.correct') && <>
      <h3>{t('approvals')}</h3>
      {approvals?.length ? <><ResponsiveTable caption={t('approvals')} columns={[t('subject'), t('approvalState'), t('checkedBy'), t('expiry')]}
        rows={approvals.map(row => ({key: row.approvalRef, cells: [row.subjectRef, t(row.status), t(row.distinctChecker ? 'checked' : 'unchecked'),
          <time dateTime={row.expiresAt}>{formatTimestamp(row.expiresAt, 'UTC')}</time>]}))}/><p>{t('checker')}</p></>
        : <p>{t(approvals ? 'noApprovals' : 'approvalsLoad')}</p>}
    </>}
  </section>;
}
