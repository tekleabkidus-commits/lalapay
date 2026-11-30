import {compareUtcTimestamps} from '@lalapay/shared-utils';

/** A local observation of one staff session. The server owns authorization and revision. */
export interface TenantAdminScope {
  tenant: string;
  staff: string;
  session: string;
  revision: number;
  asOf: string;
}

export interface TenantAdminContext extends TenantAdminScope {
  realm: 'tenant' | 'agent' | 'saas';
  current: boolean;
  grants: readonly string[];
}

function validScope(scope: TenantAdminScope | null | undefined): scope is TenantAdminScope {
  if (!scope || ![scope.tenant, scope.staff, scope.session].every(id => typeof id === 'string' && id.trim())
      || !Number.isSafeInteger(scope.revision) || scope.revision < 0) return false;
  try {
    compareUtcTimestamps(scope.asOf, scope.asOf);
    return true;
  } catch {
    return false;
  }
}

export function sameTenantAdminScope(observed: TenantAdminScope | null | undefined, current: TenantAdminScope | null | undefined) {
  return validScope(observed) && validScope(current) && observed.tenant === current.tenant
    && observed.staff === current.staff && observed.session === current.session
    && observed.revision === current.revision && observed.asOf === current.asOf;
}

export function canReadTenantAdmin(context: TenantAdminContext | null | undefined, grant: string) {
  return context?.realm === 'tenant' && context.current === true && validScope(context)
    && Array.isArray(context.grants) && context.grants.includes(grant);
}

export const tenantAdminFixtureScope: TenantAdminScope = {
  tenant: 'tenant-config-demo', staff: 'staff-config-demo', session: 'session-config-demo',
  revision: 4, asOf: '2026-11-29T12:00:00Z'
};

export const tenantAdminFixtureContext: TenantAdminContext = {
  ...tenantAdminFixtureScope, realm: 'tenant', current: true,
  grants: ['settings.branding.view', 'settings.financial.view', 'audit.view_configuration',
    'settings.features.edit', 'settings.routing.view', 'settings.presence.view', 'emergency.activate',
    'agents.risk_freeze', 'users.manage', 'roles.manage', 'users.manage_overrides', 'float_transfers.correct']
};

/** Resource revisions and clocks are independent, but concurrent staff views share one principal. */
export function bindTenantAdminSibling<T extends {realm: string; grants: readonly string[]}>(
  viewer: TenantAdminContext | null | undefined, view: T | null | undefined,
  principal: Pick<TenantAdminScope, 'tenant' | 'staff' | 'session'> | null | undefined
): T | null {
  if (!viewer || !view || !principal || viewer.realm !== 'tenant' || viewer.current !== true || !validScope(viewer)
      || view.realm !== 'tenant' || !Array.isArray(viewer.grants) || !Array.isArray(view.grants)
      || viewer.tenant !== principal.tenant || viewer.staff !== principal.staff || viewer.session !== principal.session) return null;
  const grants = view.grants.filter(grant => viewer.grants.includes(grant));
  return grants.length ? {...view, grants} : null;
}
