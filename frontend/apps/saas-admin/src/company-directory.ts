import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import type {PortfolioScope, PortfolioView} from './portfolio';

type Binding = Pick<PortfolioScope, 'operator' | 'revision' | 'observedAt'>;
export const lifecycleStates = ['ACTIVE', 'SUSPENDED', 'OFFBOARDING', 'TERMINATED'] as const;
export const coreChecks = [
  'seeds', 'integration', 'admin', 'confirm', 'frozenPaid', 'frozenRedirect', 'frozenCancel', 'exception', 'emergency',
] as const;
export type Check = typeof coreChecks[number];
type CheckResult = 'verified' | 'missing' | 'unknown';

export interface Company {
  ref: string;
  name: string;
  // PENDING denotes the pre-activation onboarding phase (security/13 §6).
  status: typeof lifecycleStates[number] | 'PENDING';
  currency: string;
  createdAt: string;
}
export interface CompanyProfile extends Binding {
  ref: string;
  timezone: string;
  firstActiveAt: string | null;
  checks: Partial<Record<Check, CheckResult>>;
}
// Local results of list/get policy checks. The API owner specifies saas.tenants.*
// as a family and has not ratified individual permission strings or wire DTOs.
export interface CompanyAccess extends Binding {
  list: boolean;
  visible: readonly string[];
  profiles: readonly string[];
}
export interface CompanyRegister extends Binding {
  complete: boolean;
  audit: string;
  rows: readonly Company[];
  profiles: readonly CompanyProfile[];
}
const refPattern = /^DEMO-TENANT-[0-9]{3}$/;
const text = (value: unknown): value is string => typeof value === 'string' && !!value.trim();
function bound(view: Binding, record: Binding) {
  return record.operator === view.operator && record.revision === view.revision && record.observedAt === view.observedAt;
}
function validRefs(refs: readonly string[]) {
  return Array.isArray(refs) && [...refs].every(ref => typeof ref === 'string' && refPattern.test(ref))
    && new Set(refs).size === refs.length;
}
export type DirectoryViewer = Pick<PortfolioView,'realm'|'fresh'|'operator'|'revision'|'observedAt'|'companyAccess'>;
export function directoryAccess(view: DirectoryViewer | null) {
  const policy = view?.companyAccess;
  return view && view.realm === 'saas' && view.fresh === true && text(view.operator) && text(view.revision)
    && tryFormatTimestamp(view.observedAt, 'UTC') && policy?.list === true && bound(view, policy)
    && validRefs(policy.visible) && validRefs(policy.profiles) ? policy : null;
}
function validCompany(company: Company, observedAt: string) {
  return company && text(company.name)
    && (company.status === 'PENDING' || lifecycleStates.includes(company.status))
    // backend/11 §3 enables only ETB for V1 operational tenants.
    && company.currency === 'ETB' && !!tryFormatTimestamp(company.createdAt, 'UTC')
    && compareUtcTimestamps(company.createdAt, observedAt) <= 0;
}
export function companyDirectory(view: PortfolioView | null) {
  const policy = directoryAccess(view), register = view?.companyRegister;
  if (!view || !policy || !register || !bound(view, register) || register.complete !== true
      || typeof register.audit !== 'string' || !/^DEMO-AUD-T-[0-9]{3}$/.test(register.audit)
      || !Array.isArray(register.rows)) return null;
  const rows: Company[] = [];
  for (const ref of policy.visible) {
    const matches = register.rows.filter(row => row?.ref === ref);
    if (matches.length !== 1 || !validCompany(matches[0], view.observedAt)) return null;
    const {name, status, currency, createdAt} = matches[0];
    rows.push({ref, name, status, currency, createdAt});
  }
  return {rows, audit: register.audit};
}
export function companyProfile(view: PortfolioView | null, ref: string) {
  const company = companyDirectory(view)?.rows.find(row => row.ref === ref);
  const profiles = view?.companyRegister?.profiles;
  if (!view || !company || company.status === 'TERMINATED' || !view.companyAccess?.profiles.includes(ref)
      || !Array.isArray(profiles)) return null;
  const matches = profiles.filter(profile => profile?.ref === ref);
  const profile = matches[0];
  if (matches.length !== 1 || !bound(view, profile) || !tryFormatTimestamp(view.observedAt, profile.timezone)
      || !text(profile.timezone) || !profile.checks || typeof profile.checks !== 'object' || Array.isArray(profile.checks)) return null;
  const firstActive = profile.firstActiveAt;
  if ((company.status === 'PENDING' && firstActive !== null) || firstActive !== null && (!tryFormatTimestamp(firstActive, 'UTC')
      || compareUtcTimestamps(company.createdAt, firstActive) > 0 || compareUtcTimestamps(firstActive, view.observedAt) > 0)) return null;
  const checks = coreChecks.map((key): {key: Check; result: CheckResult} => {
    const value = profile.checks[key];
    return {key, result: value === 'verified' || value === 'missing' ? value : 'unknown'};
  });
  return {timezone: profile.timezone, firstActiveAt: firstActive, checks};
}
