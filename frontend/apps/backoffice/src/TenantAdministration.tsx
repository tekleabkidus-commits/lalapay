import {useLayoutEffect, useRef, type ComponentProps} from 'react';
import {Tabs} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {TenantControls, canViewTenantControls, tenantControlsCopy} from './TenantControls';
import {StaffAccess, canViewStaffAccess, staffAccessCopy} from './StaffAccess';
import {TenantSettings, tenantSettingsCopy} from './TenantSettings';
import {tenantSettingsAccess} from './tenant-settings';
import type {TenantAdminContext} from './tenant-admin-scope';

export const tenantAdministrationCopy = {
  heading: 'Tenant administration', sections: 'Tenant administration sections', denied: 'Tenant administration access unavailable.'
};

export interface TenantAdministrationCopy {
  shell?: Partial<Record<keyof typeof tenantAdministrationCopy, string>>;
  settings?: ComponentProps<typeof TenantSettings>['copyPack'];
  controls?: ComponentProps<typeof TenantControls>['copyPack'];
  staff?: ComponentProps<typeof StaffAccess>['copyPack'];
}

function sectionAccess(context: TenantAdminContext | null) {
  const rights = tenantSettingsAccess(context);
  return {settings: rights.branding || rights.financial,
    controls: canViewTenantControls(context), staff: canViewStaffAccess(context)};
}

export function canViewTenantAdministration(context: TenantAdminContext | null) {
  return Object.values(sectionAccess(context)).some(Boolean);
}

export function TenantAdministration({context, copy}: {context: TenantAdminContext | null; copy?: TenantAdministrationCopy}) {
  const t = createTranslator(tenantAdministrationCopy, copy?.shell);
  const access = sectionAccess(context);
  const page = useRef<HTMLDivElement>(null);
  const lastFocus = useRef<HTMLElement | null>(null);
  useLayoutEffect(() => {
    if (lastFocus.current && !lastFocus.current.isConnected && document.activeElement === document.body) {
      (page.current?.querySelector<HTMLElement>('[role="tab"][aria-selected="true"]') ?? page.current?.querySelector('h1'))?.focus();
    }
  });
  const items = [
    ...(access.settings ? [{id: 'settings', label: createTranslator(tenantSettingsCopy, copy?.settings)('heading'),
      content: <TenantSettings context={context} copyPack={copy?.settings}/>}]: []),
    ...(access.controls ? [{id: 'controls', label: createTranslator(tenantControlsCopy, copy?.controls)('heading'),
      content: <TenantControls context={context} copyPack={copy?.controls}/>}]: []),
    ...(access.staff ? [{id: 'staff', label: createTranslator(staffAccessCopy, copy?.staff)('heading'),
      content: <StaffAccess context={context} copyPack={copy?.staff}/>}]: [])
  ];
  return <div ref={page} onFocusCapture={event => {lastFocus.current = event.target;}}
    onBlurCapture={event => {if (event.relatedTarget && !event.currentTarget.contains(event.relatedTarget)) lastFocus.current = null;}}>
    <h1 id="tenant-admin-heading" tabIndex={-1}>{t('heading')}</h1>
    {context && items.length > 0
      ? <Tabs key={JSON.stringify([context.tenant, context.staff, context.session, context.revision, context.asOf])}
          label={t('sections')} items={items}/> : <p role="status">{t('denied')}</p>}
  </div>;
}
