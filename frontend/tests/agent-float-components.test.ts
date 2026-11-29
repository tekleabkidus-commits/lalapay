import {describe,expect,it} from 'vitest';
import {agentFloatExamples,agentFloatSnapshot,type AgentFloatView} from '../apps/agent-portal/src/agent-float';
import {agentComponentExamples,componentKinds,ownFloatComponents,type AgentComponents} from '../apps/agent-portal/src/float-components';
import {staffFloatExamples} from '../apps/backoffice/src/staff-float-fixtures';
import {staffFloat} from '../apps/backoffice/src/staff-float';
const view=agentFloatExamples.current,current=agentComponentExamples.current!;
const change=(apply:(copy:AgentComponents)=>void)=>{const copy=structuredClone(current);apply(copy);return copy;};
describe('own active float source details',()=>{
  it('matches the independently authorized staff references and amounts at both revisions and at verified zero',()=>{
    for (const example of ['current','replacement','zero'] as const) {
      const agent=ownFloatComponents(agentFloatExamples[example],agentComponentExamples[example]!)!;
      const staff=staffFloat(staffFloatExamples[example])!;
      for (const kind of componentKinds) expect(agent[kind]).toEqual(staff[kind]?.map(row=>({reference:row.publicReference,source:row.source,amount:row.amount})));
    }
    expect(ownFloatComponents(agentFloatExamples.manual,agentComponentExamples.manual!)?.hard_hold).toEqual([
      {reference:'MD-01M2SWF8J0000000000000000A',source:'MANUAL_DEPOSIT',amount:'225.00 ETB'}]);
  });
  it('reconciles all shipped component sums and each supplied four-amount account offline',()=>{
    const units=(amount:string)=>BigInt(amount.replace('.',''));
    for (const [example,receipt] of Object.entries(agentComponentExamples)) {
      const snapshot=agentFloatExamples[example as keyof typeof agentFloatExamples].response!.snapshot!;
      expect(units(snapshot.ledger_balance)).toBe(units(snapshot.available_float)+units(snapshot.hard_hold)+units(snapshot.routing_exposure));
      for (const kind of componentKinds) {
        const evidence=receipt[kind];
        if (evidence) expect(evidence.rows.reduce((sum,row)=>sum+units(row.amount),0n)).toBe(units(snapshot[kind]));
      }
    }
  });
  it('checks the bound account session, realm, lifecycle, revision and both clocks before returning any row',()=>{
    for (const wrong of [null,agentFloatExamples.revoked,agentFloatExamples.switched,agentFloatExamples.unavailable,agentFloatExamples.replacement,
      agentFloatExamples.suspended,agentFloatExamples.stale,{...view,realm:'tenant'},{...view,lifecycle:'PENDING'},{...view,lifecycle:'BLOCKED'},
      {...view,lifecycle:'RISK_FROZEN'}]) expect(ownFloatComponents(wrong as AgentFloatView|null,current)).toBeNull();
    for (const patch of [{tenant:'other'},{agent:'other'},{account:'other'},{session:'other'},{realm:'tenant'},{state:'STALE'},
      {observedAt:'2026-09-18T09:00:00.000000001Z'},{revision:8},{asOf:'2026-09-18T09:01:00Z'},{currency:'USD'}])
      expect(ownFloatComponents(view,{...current,scope:{...current.scope,...patch} as typeof current.scope})).toBeNull();
    expect(ownFloatComponents(agentFloatExamples.stale,agentComponentExamples.stale!)?.hard_hold).toHaveLength(1);
    expect(ownFloatComponents(agentFloatExamples.suspended,agentComponentExamples.suspended!)?.routing_exposure).toHaveLength(2);
    expect(ownFloatComponents(view,null)).toBeNull();
  });
  it('withholds only unsupported categories and distinguishes complete zero from absent or conflicting rows',()=>{
    const badGroups=[
      change(c=>{c.routing_exposure=null;}),change(c=>{c.routing_exposure!.complete='true' as unknown as boolean;}),
      change(c=>{c.routing_exposure!.rows=[];}),change(c=>{c.routing_exposure!.total='1800.00';}),
      change(c=>{c.routing_exposure!.rows[0].scope={...c.scope,agent:'other'};}),
      change(c=>{c.routing_exposure!.scope={...c.scope,session:'other'};}),
      change(c=>{c.routing_exposure!.rows[0].component='hard_hold';}),change(c=>{c.routing_exposure!.rows[0].status='RELEASED';}),
      change(c=>{c.routing_exposure!.rows[0].source='MANUAL_DEPOSIT';}),change(c=>{c.routing_exposure!.rows[0].reference='MD-FLOAT-ASSIGNED';}),
      change(c=>{c.routing_exposure!.rows[0].reference='DP-PRIVATE-ACCOUNT';}),change(c=>{c.routing_exposure!.rows[1].reference='DP-FLOAT-ASSIGNED';}),
      change(c=>{c.routing_exposure!.rows[0].amount='-3.00';}),change(c=>{c.routing_exposure!.rows[0].amount='3.0';}),
      change(c=>{c.routing_exposure!.rows[0].amount='000.00';}),change(c=>{c.routing_exposure!.rows[0].amount='1800.25';}),
      change(c=>{c.routing_exposure!.rows.pop();}),change(c=>{c.routing_exposure!.rows[0].amount=1300.25 as unknown as string;}),
    ];
    for (const bad of badGroups) {const result=ownFloatComponents(view,bad)!;expect(result.routing_exposure).toBeNull();expect(result.hard_hold).toHaveLength(1);}
    expect(ownFloatComponents(view,change(c=>{c.hard_hold!.rows[0].reference='DP-FLOAT-ASSIGNED';}))).toEqual({routing_exposure:null,hard_hold:null});
    expect(ownFloatComponents(agentFloatExamples.missingHold,agentComponentExamples.missingHold!)?.hard_hold).toBeNull();
    expect(agentFloatSnapshot(agentFloatExamples.missingHold)?.amounts.hard_hold).toBe('700.50 ETB');
    expect(ownFloatComponents(agentFloatExamples.zero,agentComponentExamples.zero!)).toEqual({routing_exposure:[],hard_hold:[]});
  });
  it('accepts exact padded/large amounts and strips unrelated raw fields from returned rows',()=>{
    const large='9007199254740993.01';
    const snapshot={...view.response!.snapshot!,ledger_balance:large,available_float:'0.00',hard_hold:'0.00',routing_exposure:large};
    const account={...view,response:{...view.response!,snapshot}};
    const output=ownFloatComponents(account,change(c=>{
      c.hard_hold!.total='0.00';c.hard_hold!.rows=[];c.routing_exposure!.total=large;
      c.routing_exposure!.rows=[{...c.routing_exposure!.rows[0],amount:large}];
      Object.assign(c.routing_exposure!.rows[0],{privateProof:'do-not-display',playerIdentity:'private-player'});
    }))!;
    expect(output.routing_exposure).toEqual([{source:'DEPOSIT',reference:'DP-FLOAT-ASSIGNED',amount:'9,007,199,254,740,993.01 ETB'}]);
    expect(JSON.stringify(output)).not.toMatch(/private|agent-demo|account-float/);
    expect(ownFloatComponents(view,change(c=>{c.hard_hold!.total='000700.50';c.hard_hold!.rows[0].amount='000700.50';}))?.hard_hold?.[0].amount).toBe('700.50 ETB');
  });
});
