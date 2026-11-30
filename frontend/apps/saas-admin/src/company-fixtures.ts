import {type Company, type CompanyAccess, type CompanyProfile, type CompanyRegister} from './company-directory';
import type {ReportScope} from './portfolio';

export function companyExamples({operator, revision, observedAt}: ReportScope) {
  const binding = {operator, revision, observedAt};
  const records: readonly Company[] = [
    {ref:'DEMO-TENANT-001', name:'Example tenant A', status:'ACTIVE', currency:'ETB', createdAt:'2026-07-01T09:00:00Z'},
    {ref:'DEMO-TENANT-002', name:'Example tenant B', status:'ACTIVE', currency:'ETB', createdAt:'2026-07-15T09:00:00Z'},
    {ref:'DEMO-TENANT-003', name:'Example tenant C', status:'SUSPENDED', currency:'ETB', createdAt:'2026-07-01T09:00:00Z'},
    {ref:'DEMO-TENANT-004', name:'Example tenant D', status:'PENDING', currency:'ETB', createdAt:'2026-09-07T09:00:00Z'},
    {ref:'DEMO-TENANT-005', name:'Example tenant E', status:'OFFBOARDING', currency:'ETB', createdAt:'2026-07-01T09:00:00Z'},
    {ref:'DEMO-TENANT-006', name:'Example tenant F', status:'TERMINATED', currency:'ETB', createdAt:'2026-06-01T09:00:00Z'},
  ];
  const complete: CompanyProfile['checks'] = {
    seeds:'verified', integration:'verified', admin:'verified', confirm:'verified', frozenPaid:'verified',
    frozenRedirect:'verified', frozenCancel:'verified', exception:'verified', emergency:'verified',
  };
  const profiles: CompanyProfile[] = records.filter(company => company.status !== 'TERMINATED').map(company => ({
    ...binding, ref:company.ref, timezone:'Africa/Addis_Ababa',
    firstActiveAt:company.status !== 'PENDING' ? '2026-07-20T09:00:00Z' : null,
    checks:company.status === 'PENDING' ? {seeds:'missing', integration:'missing', admin:'verified', confirm:'missing'}
      : {...complete, seeds:company.ref === 'DEMO-TENANT-002' ? 'missing' : 'verified'},
  }));
  const access: CompanyAccess = {...binding, list:true, visible:records.map(row=>row.ref), profiles:profiles.map(row=>row.ref)};
  const register: CompanyRegister = {...binding, complete:true, audit:'DEMO-AUD-T-001', rows:records, profiles};
  return {access, register};
}
