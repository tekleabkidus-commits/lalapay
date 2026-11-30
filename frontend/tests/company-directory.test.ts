import {describe, expect, it} from 'vitest';
import {companyDirectory, companyProfile, directoryAccess, type CompanyProfile} from '../apps/saas-admin/src/company-directory';
import {portfolioExamples} from '../apps/saas-admin/src/portfolio-fixtures';
import type {PortfolioView} from '../apps/saas-admin/src/portfolio';

const view = portfolioExamples.current, policy = view.companyAccess, register = view.companyRegister;
const [first, second] = register.rows, profile = register.profiles[0];
const withProfiles = (profiles: readonly CompanyProfile[]) => ({...view, companyRegister:{...register, profiles}});

describe('SaaS company directory', () => {
  it('requires fresh bound list authorization independently of platform aggregate grants', () => {
    expect(companyDirectory(portfolioExamples.directoryOnly)?.rows).toHaveLength(6);
    for (const denied of [null, portfolioExamples.operationalOnly, portfolioExamples.commercialOnly,
      {...view, realm:'tenant' as const}, {...view, fresh:false}, {...view, operator:'other'},
      {...view, revision:'new'}, {...view, observedAt:'2026-09-09T09:01:00Z'},
      {...view, companyAccess:{...policy, list:false}}, {...view, companyAccess:{...policy, visible:Array(1)}},
      {...view, companyAccess:{...policy, visible:[first.ref,first.ref]}}]) {
      expect(directoryAccess(denied)).toBeNull();
      expect(companyProfile(denied, first.ref)).toBeNull();
    }
  });
  it('returns only permitted fields and rows, and explicitly distinguishes an empty scope from incomplete data', () => {
    const narrow = {...view, companyAccess:{...policy, visible:[second.ref]}};
    expect(companyDirectory(narrow)?.rows).toEqual([second]);
    expect(companyProfile(narrow, first.ref)).toBeNull();
    expect(companyDirectory({...view, companyAccess:{...policy, visible:[]}})?.rows).toEqual([]);
    const extra = {...first, restrictedNote:'private'};
    expect(companyDirectory({...view, companyRegister:{...register, rows:[extra, ...register.rows.slice(1)]}})?.rows[0]).toEqual(first);
    const renamed = {...register, rows:[{...first, name:'Highland Sports Cooperative'}, ...register.rows.slice(1)]};
    expect(companyDirectory({...view, companyRegister:renamed})?.rows[0].name).toBe('Highland Sports Cooperative');
    for (const change of [{complete:false}, {revision:'old'}, {observedAt:view.to}, {operator:'other'}, {audit:'private'},
      {rows:register.rows.slice(1)}, {rows:[first, ...register.rows]}, {rows:[{...first, currency:'USD'}, ...register.rows.slice(1)]},
      {rows:[{...first, createdAt:'2027-09-09T00:00:00Z'}, ...register.rows.slice(1)]}]) {
      expect(companyDirectory({...view, companyRegister:{...register, ...change}})).toBeNull();
    }
  });
  it('rechecks direct profile reads against current target and source, including terminal legal-access boundaries', () => {
    expect(companyProfile(view, first.ref)?.timezone).toBe('Africa/Addis_Ababa');
    expect(companyProfile(portfolioExamples.directoryListOnly, first.ref)).toBeNull();
    expect(companyProfile({...view, companyAccess:{...policy, profiles:[second.ref]}}, first.ref)).toBeNull();
    const terminated = register.rows.find(row => row.status === 'TERMINATED')!;
    const legal = {...withProfiles([{...profile, ref:terminated.ref}]), companyAccess:{...policy, profiles:[terminated.ref]}};
    expect(companyProfile(legal, terminated.ref)).toBeNull();
    for (const observation of [[], [profile, profile], [{...profile, ref:second.ref}], [{...profile, revision:'old'}],
      [{...profile, timezone:'not-a-zone'}], [{...profile, operator:'other'}], [{...profile, observedAt:view.to}],
      [{...profile, firstActiveAt:'2025-01-01T00:00:00Z'}], [{...profile, firstActiveAt:'2027-01-01T00:00:00Z'}]]) {
      expect(companyProfile(withProfiles(observation), first.ref)).toBeNull();
    }
  });
  it('never infers checklist evidence or activation dates from current status', () => {
    const pending = register.rows.find(row => row.status === 'PENDING')!;
    const observation = companyProfile(view, pending.ref)!;
    expect(observation.firstActiveAt).toBeNull();
    expect(observation.checks).toContainEqual({key:'admin', result:'verified'});
    expect(observation.checks).toContainEqual({key:'confirm', result:'missing'});
    expect(observation.checks).toContainEqual({key:'frozenPaid', result:'unknown'});
    expect(companyProfile(withProfiles([{...profile, ref:pending.ref}]), pending.ref)).toBeNull();
    const partial = withProfiles([{...profile, firstActiveAt:null, checks:{seeds:'garbage'}} as unknown as CompanyProfile]);
    expect(companyProfile(partial, first.ref)?.checks.every(check => check.result === 'unknown')).toBe(true);
    expect(companyProfile(partial, first.ref)?.firstActiveAt).toBeNull();
    expect(companyDirectory({...view, companyRegister:null} as unknown as PortfolioView)).toBeNull();
  });
});
