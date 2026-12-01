import React, {useState} from 'react';
import {ChoiceField, ResponsiveTable, StatusBadge} from '@lalapay/design-system';
import {createTranslator,tryFormatTimestamp} from '@lalapay/shared-utils';
import {activityHistory} from './attention';
import {companyDirectory, companyProfile, directoryAccess, lifecycleStates, type DirectoryViewer, type Company} from './company-directory';
import {hasPortfolioAccess, type PortfolioView} from './portfolio';
import {Instant} from './ReportTime';

export const companyCopy = {
  companies:'Companies', directory:'Company directory', register:'Company registry', company:'Company',
  status:'Operational status', currency:'Operating currency', created:'Created', profile:'Company profile',
  select:'Select a company', zone:'Timezone', first:'First recorded activation', unverified:'Unverified',
  unavailable:'Company registry unavailable.', empty:'No companies in this directory.',
  noProfile:'Profile observation unavailable.', audited:'Registry audit reference', observed:'Observed',
  active:'Active', suspended:'Suspended', offboarding:'Offboarding', terminated:'Terminated', pending:'Onboarding',
  activeDetail:'The company is active. Request activity is measured separately.',
  suspendedDetail:'New checkout sessions, deposits and withdrawals are blocked. In-flight work, staff access and scheduled jobs continue.',
  offboardingDetail:'Wind-down is checklist-gated. Obligations, residual balances, exports and retention require a recorded disposition.',
  terminatedDetail:'Company surfaces are closed. Retained records require legal access.',
  pendingDetail:'Player-facing activity is unavailable until activation.',
  prerequisites:'Activation prerequisites', verified:'Verified', missing:'Requirement unmet', unknown:'Unverified',
  seeds:'Seed verification for protected reasons, defaults and report checkpoints',
  integration:'At least one certified integration', admin:'At least one boundary-granted administrator',
  confirm:'Confirm deposits on behalf', frozenPaid:'Resolve frozen withdrawals as paid',
  frozenRedirect:'Resolve frozen withdrawals by unpaid redirect', frozenCancel:'Resolve frozen withdrawals by unpaid cancellation',
  exception:'Resolve post-payout exceptions', emergency:'At least one active emergency activation holder',
  core:'Each dual-control action requires two distinct active, MFA-enrolled permission holders.',
  check:'Requirement', evidence:'Observed result', activity:'Last production request',
  noActivity:'No qualifying requests through cutoff', unknownActivity:'Activity unavailable',
  stale:'Stale observation', dataAsOf:'Last verified', cutoff:'Production request cutoff', activityAudit:'Activity audit reference',
  emptySaved:'No qualifying requests in saved history',
};
export type CompanyPack = Partial<Record<keyof typeof companyCopy, string>>;
const statusKeys = {
  ACTIVE:'active', SUSPENDED:'suspended', OFFBOARDING:'offboarding', TERMINATED:'terminated', PENDING:'pending',
} as const;
const detailKeys = {
  ACTIVE:'activeDetail', SUSPENDED:'suspendedDetail', OFFBOARDING:'offboardingDetail',
  TERMINATED:'terminatedDetail', PENDING:'pendingDetail',
} as const;
type Translator = ReturnType<typeof createTranslator<typeof companyCopy>>;

function CompanyFacts({company, timezone, firstActiveAt, t}: {company:Pick<Company,'name'|'status'|'currency'>;
  timezone:string; firstActiveAt:string|null; t:Translator}) {
  return <>
    <h3>{company.name}</h3><StatusBadge label={t(statusKeys[company.status])}/>
    <p>{t(detailKeys[company.status])}</p>
    <dl className="reason-facts">
      <div><dt>{t('currency')}</dt><dd>{company.currency}</dd></div>
      <div><dt>{t('zone')}</dt><dd>{timezone}</dd></div>
      <div><dt>{t('first')}</dt><dd>{firstActiveAt ? <Instant value={firstActiveAt}/> : t('unverified')}</dd></div>
    </dl>
  </>;
}

/** One explicitly selected, synthetic SaaS operator scope. The PHP observation supplies no access policy. */
export function OfflineCompanyProfile({viewer, selected, observation, copyPack={}}: {
  viewer: DirectoryViewer & {session:string}; selected:string; observation:unknown; copyPack?: CompanyPack;
}) {
  const t = createTranslator(companyCopy, copyPack);
  const policy = directoryAccess(viewer);
  if (!policy || !viewer.session.trim() || !policy.visible.includes(selected) || !policy.profiles.includes(selected)
    || typeof observation !== 'object' || observation === null || Array.isArray(observation)) return null;
  const v = observation as Record<string,unknown>;
  const status = lifecycleStates.find(state => state === v.status);
  if (v.source !== 'offline-company-sqlite-v1' || v.realm !== 'saas' || v.operator !== viewer.operator
    || v.session !== viewer.session || v.revision !== viewer.revision || v.observedAt !== viewer.observedAt || v.ref !== selected
    || !status || status === 'TERMINATED' || typeof v.name !== 'string' || !v.name.trim() || v.currency !== 'ETB'
    || typeof v.timezone !== 'string' || !v.timezone.trim() || !tryFormatTimestamp(viewer.observedAt,v.timezone)) return null;
  return <section aria-label={t('profile')}><CompanyFacts company={{name:v.name,status,currency:v.currency}}
    timezone={v.timezone} firstActiveAt={null} t={t}/></section>;
}

function Profile({view, company, t}: {view:PortfolioView; company:Company; t:Translator}) {
  const profile = companyProfile(view, company.ref);
  if (!profile) return <p role="status">{t('noProfile')}</p>;
  return <section aria-label={company.name}>
    <CompanyFacts company={company} timezone={profile.timezone} firstActiveAt={profile.firstActiveAt} t={t}/>
    <h4>{t('prerequisites')}</h4><p>{t('core')}</p>
    <ResponsiveTable caption={t('prerequisites')} columns={[t('check'), t('evidence')]}
      rows={profile.checks.map(({key,result}) => ({key, cells:[t(key), t(result)]}))}/>
  </section>;
}

function Directory({view, t}: {view:PortfolioView; t:Translator}) {
  const [ref, setRef] = useState('');
  const register = companyDirectory(view);
  if (!register) return <p role="status">{t('unavailable')}</p>;
  const operational = hasPortfolioAccess(view, 'operational'), activity = activityHistory(view);
  function lastActivity(company: Company) {
    if (!activity) return t('unknownActivity');
    const index = view.activityTenants?.findIndex(tenant => tenant?.ref === company.ref) ?? -1;
    const result = activity.results[index]?.row;
    if (!result || result.availability === 'UNAVAILABLE') return t('unknownActivity');
    return <>{result.availability === 'STALE' && <div>{t('stale')}</div>}
      {result.value ? <Instant value={result.value}/> : t(result.availability === 'STALE' ? 'emptySaved' : 'noActivity')}
      {result.dataAsOf && <div className="hint">{t('dataAsOf')} · <Instant value={result.dataAsOf}/></div>}</>;
  }
  const eligible = register.rows.filter(company => company.status !== 'TERMINATED' && view.companyAccess!.profiles.includes(company.ref));
  const selected = eligible.find(company => company.ref === ref);
  return <>
    <p>{t('observed')} <Instant value={view.observedAt}/> · {t('audited')} {register.audit}</p>
    {activity && <p>{t('cutoff')} <Instant value={activity.report.to}/> · {t('activityAudit')} {activity.report.audit}</p>}
    {register.rows.length ? <ResponsiveTable caption={t('register')}
      columns={[t('company'), t('status'), t('currency'), t('created'), ...(operational ? [t('activity')] : [])]}
      rows={register.rows.map(company => ({key:company.ref, cells:[
        company.name, <><StatusBadge label={t(statusKeys[company.status])}/>
          {company.status === 'TERMINATED' && <div className="hint">{t('terminatedDetail')}</div>}</>, company.currency, <Instant value={company.createdAt}/>,
        ...(operational ? [lastActivity(company)] : []),
      ]}))}/> : <p>{t('empty')}</p>}
    {!!eligible.length && <ChoiceField label={t('profile')} value={selected?.ref ?? ''} onChange={setRef}
      options={[{value:'',label:t('select')}, ...eligible.map(company => ({value:company.ref,label:company.name}))]}/>}
    {selected && <Profile view={view} company={selected} t={t}/>}
  </>;
}

export function CompanyDirectory({view, copyPack={}}: {view:PortfolioView | null; copyPack?:CompanyPack}) {
  const access = directoryAccess(view), t = createTranslator(companyCopy, copyPack);
  if (!view || !access) return null;
  return <section id="companies" aria-label={t('directory')} className="panel spaced-panel portfolio">
    <h2>{t('directory')}</h2>
    <Directory key={JSON.stringify([access.operator, access.revision, access.observedAt, access.visible, access.profiles])}
      view={view} t={t}/>
  </section>;
}
