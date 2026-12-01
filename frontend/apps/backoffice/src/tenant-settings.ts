import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import {canReadTenantAdmin, sameTenantAdminScope, tenantAdminFixtureScope,
  type TenantAdminContext, type TenantAdminScope} from './tenant-admin-scope';

interface Branding {
  name: string;
  portalName: string;
  language: string;
  primaryColor: string;
}

interface SettingsVersion {
  version: number;
  effectiveFrom: string;
  timezone: string;
  depositExpirySeconds: number;
  fundingReviewSeconds: number | null;
}

interface Observed<T> {
  scope: TenantAdminScope;
  complete: boolean;
  value: T;
}

interface HistoryEntry extends SettingsVersion {
  scope: TenantAdminScope;
  actor: string;
}

export interface TenantSettingsSnapshot {
  branding: Observed<Branding> | null;
  financial: Observed<SettingsVersion & {currency: string}> | null;
  history: Observed<readonly HistoryEntry[]> | null;
}

const scope = tenantAdminFixtureScope;
const initial = {version: 1, effectiveFrom: '2026-11-01T00:00:00Z', timezone: 'Africa/Nairobi',
  depositExpirySeconds: 600, fundingReviewSeconds: 14400};
const latest = {version: 2, effectiveFrom: '2026-11-20T21:00:00Z', timezone: 'Africa/Addis_Ababa',
  depositExpirySeconds: 900, fundingReviewSeconds: 14400};

export const tenantSettingsFixture: TenantSettingsSnapshot = {
  branding: {scope, complete: true, value: {
    name: 'Highland Pay', portalName: 'Highland Agent Portal', language: 'am-ET', primaryColor: '#146653'
  }},
  financial: {scope, complete: true, value: {...latest, currency: 'ETB'}},
  history: {scope, complete: true, value: [
    {...initial, scope, actor: 'Tenant setup'}, {...latest, scope, actor: 'Staff · 024'}
  ]}
};

export function tenantSettingsAccess(context: TenantAdminContext | null) {
  const financial = canReadTenantAdmin(context, 'settings.financial.view');
  return {branding: canReadTenantAdmin(context, 'settings.branding.view'), financial,
    history: financial && canReadTenantAdmin(context, 'audit.view_configuration')};
}

function readObservation<T>(context: TenantAdminContext | null, allowed: boolean, observation: Observed<T> | null | undefined) {
  return allowed && observation?.complete === true && sameTenantAdminScope(observation.scope, context)
    ? observation.value : null;
}

function textField(value: unknown): value is string {
  return typeof value === 'string' && value.trim().length > 0;
}

function validVersion(row: SettingsVersion, asOf: string) {
  return Number.isSafeInteger(row.version) && row.version > 0
    && !!tryFormatTimestamp(row.effectiveFrom, row.timezone) && compareUtcTimestamps(row.effectiveFrom, asOf) <= 0
    && Number.isSafeInteger(row.depositExpirySeconds) && row.depositExpirySeconds > 0
    && (row.fundingReviewSeconds === null || (Number.isSafeInteger(row.fundingReviewSeconds) && row.fundingReviewSeconds > 0));
}

function completeHistory(context: TenantAdminContext, current: SettingsVersion, rows: readonly HistoryEntry[]) {
  if (!Array.isArray(rows) || !rows.length) return null;
  const versions = new Set<number>();
  for (const row of rows) {
    if (!row || !sameTenantAdminScope(row.scope, context) || !validVersion(row, context.asOf)
        || !textField(row.actor) || versions.has(row.version)) return null;
    versions.add(row.version);
  }
  // The history envelope attests completeness. Effective instants order the records.
  const ordered = [...rows].sort((a, b) => compareUtcTimestamps(a.effectiveFrom, b.effectiveFrom));
  if (ordered.some((row, i) => i > 0 && compareUtcTimestamps(row.effectiveFrom, ordered[i - 1].effectiveFrom) === 0)) return null;
  const last = ordered[ordered.length - 1];
  if (last.version !== current.version || compareUtcTimestamps(last.effectiveFrom, current.effectiveFrom) !== 0 || last.timezone !== current.timezone
      || last.depositExpirySeconds !== current.depositExpirySeconds || last.fundingReviewSeconds !== current.fundingReviewSeconds) return null;
  return ordered.reverse();
}

export function readTenantSettings(context: TenantAdminContext | null, snapshot: TenantSettingsSnapshot | null = tenantSettingsFixture) {
  const access = tenantSettingsAccess(context);
  const brand = readObservation(context, access.branding, snapshot?.branding);
  const branding = brand && textField(brand.name) && textField(brand.portalName) && textField(brand.language)
    && typeof brand.primaryColor === 'string' && /^#[0-9a-f]{6}$/i.test(brand.primaryColor) ? brand : null;
  const current = readObservation(context, access.financial, snapshot?.financial);
  const financial = current && context && current.currency === 'ETB'
    && validVersion(current, context.asOf) ? current : null;
  const rows = readObservation(context, access.history, snapshot?.history);
  return {access, branding, financial, history: rows && financial && context ? completeHistory(context, financial, rows) : null};
}
