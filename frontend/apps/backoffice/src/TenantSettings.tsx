import './tenant-settings.css';
import {useId} from 'react';
import {ResponsiveTable} from '@lalapay/design-system';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import {readTenantSettings, type TenantSettingsSnapshot} from './tenant-settings';
import type {TenantAdminContext} from './tenant-admin-scope';

export const tenantSettingsCopy = {
  heading: 'Tenant settings', branding: 'Branding', name: 'Brand name', portalName: 'Agent portal name',
  language: 'Language', primaryColor: 'Primary color', unavailable: 'Unavailable', financial: 'Financial settings',
  currency: 'Operating currency', timezone: 'Tenant timezone', depositExpiry: 'Deposit expiry',
  fundingReview: 'Funding request review SLA', version: 'Settings version', effective: 'Effective from (UTC)',
  history: 'Configuration history', versions: 'Effective financial settings versions', actor: 'Changed by',
  seconds: '{value} seconds', snapshotNote: 'Existing requests keep the timing values captured for them.',
  zoneNote: 'Each reporting day keeps its original timezone and UTC boundaries.',
  currencyNote: 'The operating currency is fixed when the tenant is created.'
};

export function TenantSettings({context, snapshot, copyPack}: {
  context: TenantAdminContext | null;
  snapshot?: TenantSettingsSnapshot | null;
  copyPack?: Partial<Record<keyof typeof tenantSettingsCopy, string>>;
}) {
  const title = useId();
  const t = createTranslator(tenantSettingsCopy, copyPack);
  const {access, branding, financial, history} = readTenantSettings(context, snapshot);
  const seconds = (value: number | null) => value === null ? t('unavailable') : t('seconds', {value: String(value)});
  const time = (utc: string) => <time dateTime={utc}>{formatTimestamp(utc, 'UTC')}</time>;
  return <section aria-labelledby={title} className="tenant-settings">
    <h2 id={title}>{t('heading')}</h2>
    {access.branding && <section className="panel">
      <h3>{t('branding')}</h3>
      {branding ? <dl>
        <div><dt>{t('name')}</dt><dd>{branding.name}</dd></div>
        <div><dt>{t('portalName')}</dt><dd>{branding.portalName}</dd></div>
        <div><dt>{t('language')}</dt><dd>{branding.language}</dd></div>
        <div><dt>{t('primaryColor')}</dt><dd>{branding.primaryColor}</dd></div>
      </dl> : <p role="status">{t('unavailable')}</p>}
    </section>}
    {access.financial && <section className="panel">
      <h3>{t('financial')}</h3>
      {financial ? <><dl>
        <div><dt>{t('currency')}</dt><dd>{financial.currency}</dd></div>
        <div><dt>{t('timezone')}</dt><dd>{financial.timezone}</dd></div>
        <div><dt>{t('depositExpiry')}</dt><dd>{seconds(financial.depositExpirySeconds)}</dd></div>
        <div><dt>{t('fundingReview')}</dt><dd>{seconds(financial.fundingReviewSeconds)}</dd></div>
        <div><dt>{t('version')}</dt><dd>{financial.version}</dd></div>
        <div><dt>{t('effective')}</dt><dd>{time(financial.effectiveFrom)}</dd></div>
      </dl><p className="hint">{t('currencyNote')} {t('snapshotNote')}</p></> : <p role="status">{t('unavailable')}</p>}
    </section>}
    {access.history && <section className="panel">
      <h3>{t('history')}</h3>
      {history ? <><p className="hint">{t('zoneNote')}</p>
        <ResponsiveTable caption={t('versions')}
          columns={[t('version'), t('effective'), t('timezone'), t('depositExpiry'), t('fundingReview'), t('actor')]}
          rows={history.map(row => ({key: String(row.version), cells: [
            row.version, time(row.effectiveFrom), row.timezone, seconds(row.depositExpirySeconds), seconds(row.fundingReviewSeconds), row.actor
          ]}))}/></> : <p role="status">{t('unavailable')}</p>}
    </section>}
  </section>;
}
