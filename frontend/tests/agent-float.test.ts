import {describe,expect,it} from 'vitest';
import {displayFloatAccount,floatAccountExamples,floatFields,type FloatAccountSnapshot} from '@lalapay/shared-utils';
import {agentFloatExamples,agentFloatSnapshot,canReadAgentFloat,type AgentFloatView} from '../apps/agent-portal/src/agent-float';
const {current,replacement,zero}=floatAccountExamples;
const initial=agentFloatExamples.current;
describe('own float dashboard observation',()=>{
  it('reconciles all shipped example equations offline with exact minor-unit integers',()=>{
    // An authoritative account read supplies all four numbers; the portal only displays those values.
    const units=(amount:string)=>BigInt(amount.replace('.',''));
    for(const account of Object.values(floatAccountExamples)) {
      expect(units(account.ledger_balance)).toBe(units(account.routing_exposure)+units(account.hard_hold)+units(account.available_float));
      expect(floatFields.every(field=>typeof account[field]==='string')).toBe(true);
    }
  });
  it('renders the supplied available, reserve, hold and ledger values for one complete revision, including zero',()=>{
    expect(agentFloatSnapshot(initial)).toEqual({amounts:{ledger_balance:'12,500.75 ETB',routing_exposure:'1,800.25 ETB',
      hard_hold:'700.50 ETB',available_float:'10,000.00 ETB'},revision:7,asOf:current.asOf,observedAt:current.asOf,stale:false});
    expect(agentFloatSnapshot(agentFloatExamples.replacement)?.amounts.available_float).toBe('10,500.00 ETB');
    expect(agentFloatSnapshot(agentFloatExamples.zero)).toMatchObject({revision:0,amounts:{available_float:'0.00 ETB'}});
    expect(agentFloatSnapshot(agentFloatExamples.stale)).toMatchObject({stale:true,asOf:current.asOf,observedAt:'2026-09-18T09:10:00Z'});
  });
  it('admits only the allowed own session and removes stale source data after an identity change or revocation',()=>{
    expect(canReadAgentFloat(agentFloatExamples.suspended)).toBe(true);
    for(const view of [null,agentFloatExamples.revoked,agentFloatExamples.switched,agentFloatExamples.unavailable,
      {...initial,realm:'tenant'}, {...initial,lifecycle:'SUSPENDED'}, {...initial,lifecycle:'PENDING'}, {...initial,lifecycle:'BLOCKED'},{...initial,lifecycle:'RISK_FROZEN'},
      {...initial,session:''},{...initial,session:'replacement'}, {...initial,tenant:'foreign'}, {...initial,agent:'other'},
      {...initial,account:'foreign'},{...initial,revision:8},{...initial,asOf:replacement.asOf},
      {...initial,response:{...initial.response!,state:'STALE'}}, {...initial,response:{...initial.response!,snapshot:zero}},
      {...initial,state:'UNAVAILABLE'}, {...initial,observedAt:'2026-09-18T08:59:59.999999999Z',response:{
        ...initial.response!, observedAt:'2026-09-18T08:59:59.999999999Z'}}]) expect(agentFloatSnapshot(view as AgentFloatView|null)).toBeNull();
  });
  it('rejects partial, invalid-scale or impossible components without constructing a balance',()=>{
    for(const bad of [{ledger_balance:null},{routing_exposure:10},{hard_hold:'-0.50'},{available_float:'1e3'},{ledger_balance:'1.2'},
      {ledger_balance:'00000000000000000.00'},{available_float:'12500.76'},{available_float:'12500.75'},
      {routing_exposure:'0.00',hard_hold:'0.00',available_float:'12000.00'},{currency:'USD'},{minorUnits:3}]) {
      expect(displayFloatAccount(current,{...current,...bad} as FloatAccountSnapshot)).toBeNull();
    }
    const precise={...zero,ledger_balance:'9007199254740993.01',available_float:'9007199254740993.01'};
    expect(displayFloatAccount(zero,precise)?.available_float).toBe('9,007,199,254,740,993.01 ETB');
    expect(displayFloatAccount(zero,{...zero,available_float:'0000000000000000.00'})?.available_float).toBe('0.00 ETB');
    expect(displayFloatAccount(zero,{...zero,ledger_balance:'100.00',routing_exposure:'100.00'})?.available_float).toBe('0.00 ETB');
    expect(JSON.stringify(agentFloatSnapshot({...initial,response:{...initial.response!,snapshot:{...current,
      privateHolder:'unrelated-private-field'} as FloatAccountSnapshot}}))).not.toMatch(/account-float|agent-demo|unrelated-private-field/);
  });
});
