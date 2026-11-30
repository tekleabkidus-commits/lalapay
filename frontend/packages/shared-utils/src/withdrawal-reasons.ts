/** Current platform defaults from domains/11 §7, R-005 and CHG-0005. */
export const protectedReasons = [
  {code:'ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT', label:'Account name differs from the deposit', category:'PLAYER_DETAILS', action:'CANCEL', actor:'agent'},
  {code:'INVALID_ACCOUNT_NUMBER', label:'Invalid account number', category:'PLAYER_DETAILS', action:'CANCEL', actor:'agent'},
  {code:'ACCOUNT_NOT_FOUND', label:'Account not found', category:'PLAYER_DETAILS', action:'CANCEL', actor:'agent'},
  {code:'ROUTING_EXHAUSTED', label:'Routing exhausted', category:'SYSTEM', action:'CANCEL', actor:'system'},
  {code:'AGENT_UNAVAILABLE_SYSTEM', label:'Agent unavailable', category:'SYSTEM', action:'REDIRECT', actor:'systemOrStaffExit'},
  {code:'HOLD_HORIZON_SYSTEM', label:'Hold horizon reached', category:'SYSTEM', action:'CANCEL', actor:'system'},
  {code:'PLAYER_CANCELLED_SYSTEM', label:'Player cancelled', category:'PLAYER_DETAILS', action:'CANCEL', actor:'player'},
  {code:'PROVIDER_HOLD_REVOKED_SYSTEM', label:'Provider revoked the hold', category:'SYSTEM', action:'CANCEL', actor:'system'},
] as const;

export interface ReasonRow {
  tenant:string; code:string; label:string; category:string; action:'CANCEL'|'REDIRECT';
  impact:'NONE'|'NEGATIVE'; active:boolean; version:number; protected:boolean;
}
export function seededReasons(tenant:string):ReasonRow[] {
  return protectedReasons.map(reason=>({...reason,tenant,impact:'NONE',active:true,version:1,protected:true}));
}
export function protectedDefinition(code:string) {
  return protectedReasons.find(reason=>reason.code===code);
}
export function validReason(row:ReasonRow):boolean {
  if (!row || typeof row.code!=='string' || !/^[A-Z][A-Z0-9_]*$/.test(row.code) ||
    typeof row.label!=='string' || !row.label.trim() || typeof row.category!=='string' || !row.category.trim() ||
    !Number.isSafeInteger(row.version) || row.version<1 || typeof row.active!=='boolean' ||
    typeof row.protected!=='boolean' || !['CANCEL','REDIRECT'].includes(row.action) || !['NONE','NEGATIVE'].includes(row.impact)) return false;
  const definition=protectedDefinition(row.code);
  if (!definition) return !row.protected;
  return row.protected && row.active && row.action===definition.action && row.impact==='NONE' && row.category===definition.category;
}
