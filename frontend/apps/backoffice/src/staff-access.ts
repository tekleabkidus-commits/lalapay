import {compareUtcTimestamps} from '@lalapay/shared-utils';
import {canReadTenantAdmin, sameTenantAdminScope, type TenantAdminContext, type TenantAdminScope} from './tenant-admin-scope';

export const roleTemplates = ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'] as const;
export type RoleTemplate = typeof roleTemplates[number];
const accountStates = ['ACTIVE', 'DISABLED', 'LOCKED'] as const;
const approvalStates = ['PENDING', 'APPROVED', 'REJECTED', 'EXPIRED', 'EXECUTED'] as const;
// Only the permissions exercised by this fixture-backed view are projected.
export const permissionFields = ['deposits.view', 'agents.topup_balance', 'roles.manage', 'float_transfers.correct'] as const;
type Permission = typeof permissionFields[number];

interface Rows<T> {scope: TenantAdminScope; complete: boolean; rows: readonly T[]}
interface Scoped {scope: TenantAdminScope}
export interface StaffProfile extends Scoped {
  subject: string; publicRef: string; mask: string; status: typeof accountStates[number]; mfaEnrolled: boolean | null;
}
export interface RoleGrant extends Scoped {template: RoleTemplate; permission: Permission; roleGrant: boolean; inBoundary: boolean}
export interface StaffOverride extends Scoped {
  subject: string; publicRef: string; permission: Permission; roleGrant: boolean; inBoundary: boolean;
  override: 'NONE' | 'ALLOW' | 'DENY'; effective: boolean;
}
export interface StaffMembership extends Scoped {subject: string; publicRef: string; templates: readonly RoleTemplate[]}
export interface StaffApproval extends Scoped {
  permission: 'float_transfers.correct'; approvalRef: string; subjectRef: string; makerRef: string; checkerRef: string | null;
  status: typeof approvalStates[number]; expiresAt: string;
}
export interface StaffAccessObservation {
  directory: Rows<StaffProfile>; roles: Rows<RoleGrant>; memberships: Rows<StaffMembership>;
  overrides: Rows<StaffOverride>; approvals: Rows<StaffApproval>;
}
const publicRef = (value: unknown): value is string => typeof value === 'string' && /^[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}$/.test(value);
const isSubject = (value: unknown): value is string => typeof value === 'string' && value.trim().length > 0;
const isBoolean = (value: unknown): value is boolean => typeof value === 'boolean';

export function canViewStaffAccess(context: TenantAdminContext | null) {
  return ['users.manage', 'roles.manage', 'float_transfers.correct'].some(grant => canReadTenantAdmin(context, grant));
}

function readRows<T extends Scoped>(context: TenantAdminContext | null, grant: string, data: Rows<T> | undefined,
  valid: (row: T) => boolean, key: (row: T) => string): readonly T[] | null {
  if (!canReadTenantAdmin(context, grant) || !data || data.complete !== true || !sameTenantAdminScope(data.scope, context)
    || !Array.isArray(data.rows)) return null;
  const seen = new Set<string>();
  for (const row of data.rows) {
    if (!row || !sameTenantAdminScope(row.scope, context) || !valid(row) || seen.has(key(row))) return null;
    seen.add(key(row));
  }
  return data.rows;
}

export function readStaffDirectory(context: TenantAdminContext | null, data: StaffAccessObservation | null) {
  const rows = readRows(context, 'users.manage', data?.directory,
    row => isSubject(row.subject) && publicRef(row.publicRef) && typeof row.mask === 'string' && /^•••• [0-9]{4}$/.test(row.mask)
      && accountStates.includes(row.status) && (isBoolean(row.mfaEnrolled) || row.mfaEnrolled === null), row => row.publicRef);
  if (!rows || new Set(rows.map(row => row.subject)).size !== rows.length) return null;
  return rows.map(({subject, publicRef, mask, status, mfaEnrolled}) => ({subject, publicRef, mask, status, mfaEnrolled}));
}

export function readRoleCatalog(context: TenantAdminContext | null, data: StaffAccessObservation | null) {
  return readRows(context, 'roles.manage', data?.roles, row => roleTemplates.includes(row.template)
    && permissionFields.includes(row.permission) && isBoolean(row.inBoundary) && isBoolean(row.roleGrant),
  row => `${row.template}/${row.permission}`)?.map(({template, permission, roleGrant, inBoundary}) => ({template, permission, roleGrant, inBoundary})) ?? null;
}

export function readProfileAccess(context: TenantAdminContext | null, data: StaffAccessObservation | null, selectedRef: string) {
  const directory = readStaffDirectory(context, data);
  const profile = directory?.find(row => row.publicRef === selectedRef);
  if (!context || !directory || !profile) return null;
  const subjects = new Map(directory.map(row => [row.publicRef, row.subject]));
  const boundMember = (row: {publicRef: string; subject: string}) => isSubject(row.subject) && subjects.get(row.publicRef) === row.subject;
  const memberships = readRows(context, 'roles.manage', data?.memberships, row => boundMember(row)
    && Array.isArray(row.templates) && new Set(row.templates).size === row.templates.length
    && row.templates.every((template: RoleTemplate) => roleTemplates.includes(template)), row => row.publicRef);
  const membership = memberships?.find(row => row.publicRef === profile.publicRef && row.subject === profile.subject);
  // The override view excludes the current actor. An observed effective grant is a display field, never viewer authority.
  const overrides = profile.subject === context.staff ? null : readRows(context, 'users.manage_overrides', data?.overrides,
    row => boundMember(row) && permissionFields.includes(row.permission)
      && isBoolean(row.roleGrant) && isBoolean(row.inBoundary) && ['NONE', 'ALLOW', 'DENY'].includes(row.override)
      && row.effective === (row.inBoundary && row.override !== 'DENY' && (row.roleGrant || row.override === 'ALLOW')),
    row => `${row.publicRef}/${row.permission}`);
  return {templates: membership ? [...membership.templates] : null,
    overrides: overrides?.filter(row => row.subject === profile.subject && row.publicRef === profile.publicRef)
      .map(({permission, inBoundary, roleGrant, override, effective}) => ({permission, inBoundary, roleGrant, override, effective})) ?? null};
}

export function readTransferApprovals(context: TenantAdminContext | null, data: StaffAccessObservation | null) {
  return readRows(context, 'float_transfers.correct', data?.approvals, row => {
    if (row.permission !== 'float_transfers.correct' || !publicRef(row.approvalRef) || typeof row.subjectRef !== 'string' || !/^FT-[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(row.subjectRef)
      || !publicRef(row.makerRef) || (row.checkerRef !== null && (!publicRef(row.checkerRef) || row.checkerRef.toLowerCase() === row.makerRef.toLowerCase()))
      || !approvalStates.includes(row.status)) return false;
    if ((row.status === 'APPROVED' || row.status === 'EXECUTED') && !row.checkerRef) return false;
    if ((row.status === 'PENDING' || row.status === 'EXPIRED') && row.checkerRef !== null) return false;
    try {
      const untilExpiry = compareUtcTimestamps(row.expiresAt, row.scope.asOf);
      return row.status === 'PENDING' ? untilExpiry > 0 : row.status !== 'EXPIRED' || untilExpiry <= 0;
    } catch { return false; }
  }, row => row.approvalRef)?.map(({approvalRef, subjectRef, status, expiresAt, checkerRef}) =>
    ({approvalRef, subjectRef, status, expiresAt, distinctChecker: checkerRef !== null})) ?? null;
}
