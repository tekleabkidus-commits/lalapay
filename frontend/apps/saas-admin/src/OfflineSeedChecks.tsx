import React from 'react';
import {decodeCancellationFeature} from '@lalapay/api-client';
import {directoryAccess, lifecycleStates, type DirectoryViewer} from './company-directory';

const groups = {ProtectedWithdrawalReasons:'Protected withdrawal reasons',DefaultReasonTemplates:'Default reason templates',
  SettingsDefaults:'Settings defaults',MethodAdoption:'Payment method adoption',GrantBoundary:'Tenant permission ceiling',
  BrandingDefaults:'Branding defaults',ReportCheckpoint:'Report checkpoint'};
const states = ['Verified','Absent','Failed','Unverified','Unavailable','Incomplete','Malformed','Inconsistent','Advanced'];
interface Permit {operator:string;session:string;revision:string;observedAt:string;tenant:string}
type Viewer = DirectoryViewer & {session:string; onboardingAccess?:Permit; featureAccess?:
  Permit & {grant:'saas.feature_boundaries.manage'}};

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
  return <section><h2>Player withdrawal cancellation feature</h2>{flag ? <dl>
    <dt>Platform boundary</dt><dd>{flag.enableable ? 'Enableable' : 'Excised'}</dd>
    <dt>Tenant toggle</dt><dd>{flag.configured === null ? 'Unseeded' : flag.configured ? 'Enabled' : 'Disabled'}</dd>
    <dt>Effective setting</dt><dd>{flag.effective ? 'On' : 'Off'}</dd></dl> : <p>Feature configuration unavailable</p>}</section>;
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
