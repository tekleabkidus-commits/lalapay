import React from 'react';
import {decodeCancellationFeature} from '@lalapay/api-client';
import {directoryAccess, lifecycleStates, type DirectoryViewer} from './company-directory';

const groups = {ProtectedWithdrawalReasons:'Protected withdrawal reasons',DefaultReasonTemplates:'Default reason templates',
  SettingsDefaults:'Settings defaults',MethodAdoption:'Payment method adoption',GrantBoundary:'Tenant permission ceiling',
  BrandingDefaults:'Branding defaults',ReportCheckpoint:'Report checkpoint'};
const states = ['Verified','Absent','Failed','Unverified','Unavailable','Incomplete','Malformed','Inconsistent','Advanced'];
interface Permit {operator:string;session:string;revision:string;observedAt:string;tenant:string}
type Viewer = DirectoryViewer & {session:string; onboardingAccess?:Permit; featureAccess?:
  Permit & {grant:'saas.feature_boundaries.manage'}; reasonAccess?:Permit & {grant:'saas.protected_reasons.manage'}};

function boundCompany(viewer:Viewer, selected:string, observation:unknown, permit:Permit|undefined):Record<string,unknown>|null {

  const policy = directoryAccess(viewer);
  if (!policy || !permit || !policy.visible.includes(selected) || !policy.profiles.includes(selected)
    || !viewer.session || permit.tenant !== selected
    || (['operator','session','revision','observedAt'] as const).some(field => permit[field] !== viewer[field])
    || typeof observation !== 'object' || !observation || Array.isArray(observation)) return null;
  const v = observation as Record<string,unknown>;
  if (v.source !== 'offline-company-sqlite-v1' || v.realm !== 'saas' || v.ref !== selected
    || (['operator','session','revision','observedAt'] as const).some(field => v[field] !== viewer[field])
    || !lifecycleStates.some(s => s === v.status && s !== 'TERMINATED')) return null;
  return v;
}

export function OfflineCompanyFeature({viewer,selected,observation}: {viewer:Viewer;selected:string;observation:unknown}) {
  if (viewer.featureAccess?.grant !== 'saas.feature_boundaries.manage') return null;
  const v = boundCompany(viewer,selected,observation,viewer.featureAccess);
  if (!v) return null;
  const flag = decodeCancellationFeature(v.withdrawalCancelFeature);
  return <><section><h2>Player withdrawal cancellation feature</h2>{flag ? <dl>
    <dt>Platform boundary</dt><dd>{flag.enableable ? 'Enableable' : 'Excised'}</dd>
    <dt>Tenant toggle</dt><dd>{flag.configured === null ? 'Unseeded' : flag.configured ? 'Enabled' : 'Disabled'}</dd>
    <dt>Effective setting</dt><dd>{flag.effective ? 'On' : 'Off'}</dd></dl> : <p>Feature configuration unavailable</p>}</section>
    <FundingConfiguration data={v.fundingConfiguration}/></>;
}

function FundingConfiguration({data}:{data:unknown}) {
  const flag=(row:unknown) => {
    if (!row || typeof row!=='object' || Array.isArray(row)) return null;
    const item=row as Record<string,unknown>;
    return typeof item.enableable==='boolean' && (item.configured===null || typeof item.configured==='boolean')
      ? {enableable:item.enableable,configured:item.configured} : null;
  };
  const value = data && typeof data==='object' ? data as Record<string,unknown> : {};
  const topup=flag(value.topup),cashout=flag(value.cashout);
  return <section><h2>Agent funding request settings</h2>{topup && cashout ? <>
    <dl>{([['Top-up requests',topup],['Cash-out requests',cashout]] as const).map(([label,key])=>
      <div key={label}><dt>{label}</dt><dd>{key.enableable ? 'Enableable' : 'Excised'} · {key.configured===null ? 'Unseeded' : key.configured ? 'Enabled' : 'Disabled'}</dd></div>)}</dl>
    {cashout.enableable && cashout.configured && !topup.enableable && <p>Cash-out entry requires an enableable top-up boundary.</p>}
  </> : <p>Funding configuration unavailable</p>}</section>;
}

export function OfflineSeedChecks({viewer, selected, observation}: {viewer:Viewer; selected:string; observation:unknown}) {
  const v = boundCompany(viewer,selected,observation,viewer.onboardingAccess);
  if (!v) return null;
  const checks = v.seedChecks as Record<string,unknown> | undefined;
  if (!checks || Array.isArray(checks) || typeof checks !== 'object' || checks.GrantBoundary !== 'Unverified'
    || Object.keys(checks).length !== Object.keys(groups).length || Object.keys(groups).some(group =>
      typeof checks[group] !== 'string' || !states.includes(checks[group]))) return <p>Onboarding evidence unavailable</p>;
  return <section><h2>Onboarding seed evidence</h2><dl>{Object.entries(groups).map(([key,label]) =>
    <div key={key}><dt>{label}</dt><dd>{String(checks[key])}</dd></div>)}</dl>
    <p>Activation readiness remains unverified.</p></section>;
}

export function OfflineCancellationReasons({viewer,selected,observation}: {viewer:Viewer;selected:string;observation:unknown}) {
  if (viewer.reasonAccess?.grant !== 'saas.protected_reasons.manage') return null;
  const data = boundCompany(viewer,selected,observation,viewer.reasonAccess);
  if (!data) return null;
  const versions = data.cancellationReasonVersions;
  const keys = {PLAYER_CANCELLED_SYSTEM:'Player cancellation',PROVIDER_HOLD_REVOKED_SYSTEM:'Provider hold revocation'};
  if (typeof versions !== 'object' || !versions || Array.isArray(versions) || Object.keys(versions).length !== 2) return null;
  const rows = versions as Record<string,unknown>;
  if (Object.keys(keys).some(key => rows[key] !== null && (typeof rows[key] !== 'number' || !Number.isSafeInteger(rows[key]) || Number(rows[key]) < 1))) return null;
  return <section><h2>Protected cancellation reasons</h2><dl>{Object.entries(keys).map(([key,label]) => <div key={key}>
    <dt>{label}</dt><dd>{rows[key] === null ? 'Unverified' : 'Verified version '+rows[key]}</dd></div>)}</dl></section>;
}
