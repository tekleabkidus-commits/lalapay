import {describe,it,expect} from 'vitest';
import {ERROR_CATALOG,mapProblem,problemFallbackCopy,STATE_FIXTURES,stateFixtures,type ProblemCopyPack} from '../packages/api-client/src';
import {formatMoney} from '../packages/shared-utils/src';
describe('copy-only helper projections',()=>{
 it('every HTTP catalog override changes presentation only and cannot override recovery or cache behavior',()=>{
  const original=JSON.stringify(ERROR_CATALOG);
  for(const [code,rule] of Object.entries(ERROR_CATALOG))if(rule.channel==='http'){
   const input={code,message:'Untrusted server prose',recovery:'invented',correlation_id:'fixture-safe-id'},baseline=mapProblem(input);
   const copy={catalog:{[code]:{title:`Translated ${code}`,guidance:'Caller guidance',recovery:'invented',cacheEffect:'invented'}}} as ProblemCopyPack;
   const actual=mapProblem(input,[],copy);expect(actual).toEqual({...baseline,title:`Translated ${code}`,guidance:'Caller guidance'});expect(Object.isFrozen(actual)).toBe(true);
  }
  expect(JSON.stringify(ERROR_CATALOG)).toBe(original);
 });
 it('unknown/non-HTTP codes use only UNKNOWN copy and validation still exposes only allowlisted field ids',()=>{
  const copy:ProblemCopyPack={catalog:{UNKNOWN:{title:'Unknown copy',guidance:'Unknown guidance'}},fieldError:'Caller field guidance'};
  for(const code of ['toString','NOT_A_CODE','SOD_CONFLICT','NO_AGENT_AVAILABLE']){
   const problem=mapProblem({code,message:'This must not select a title',correlation_id:'<secret>'},[],copy);expect(problem.code).toBe('UNKNOWN');expect(problem.title).toBe('Unknown copy');expect(problem.recovery).toBe('none');expect(problem.cacheEffect).toBe('none');expect(problem.supportCorrelationId).toBeUndefined();
  }
  const invalid=mapProblem({code:'VALIDATION_FAILED',fields:{amount:'Backend amount prose',secret:'Private backend detail'}},['amount'],copy);expect(invalid.fieldErrors).toEqual({amount:'Caller field guidance'});expect(invalid.title).toBe(ERROR_CATALOG.VALIDATION_FAILED.title);
  const malformed={catalog:{UNKNOWN:{title:42}},fieldError:42} as unknown as ProblemCopyPack;expect(mapProblem({},[],malformed).title).toBe(problemFallbackCopy.title);expect(mapProblem({code:'VALIDATION_FAILED',fields:{amount:true}},['amount'],malformed).fieldErrors.amount).toBe(problemFallbackCopy.fieldError);
 });
 it('fixture display overrides preserve stable ids/states, default fallback and immutable returned snapshots',()=>{
  const before=JSON.stringify(STATE_FIXTURES),copy={'U0.04-FX01':{title:'Caller loading title',detail:'Caller loading detail'}} as const;
  const translated=stateFixtures(copy);expect(translated[0]).toEqual({...STATE_FIXTURES[0],...copy['U0.04-FX01']});expect(translated.slice(1)).toEqual(STATE_FIXTURES.slice(1));expect(translated.map(f=>[f.id,f.state])).toEqual(STATE_FIXTURES.map(f=>[f.id,f.state]));expect(JSON.stringify(STATE_FIXTURES)).toBe(before);expect(Object.isFrozen(translated)).toBe(true);expect(translated.every(Object.isFrozen)).toBe(true);expect(stateFixtures()).toEqual(STATE_FIXTURES);
 });
 it('null-money copy stays distinct from zero and does not affect any non-null decimal rendering',()=>{
  expect(formatMoney(null,'ETB','en-US',{unavailable:'No supplied value'})).toBe('No supplied value');expect(formatMoney(null,'ETB')).toBe('Unavailable');
  for(const value of ['0.00','-0.50','999999999999999999999.123456'])expect(formatMoney(value,'ETB','en-US',{unavailable:'No supplied value'})).toBe(formatMoney(value,'ETB','en-US'));
 });
});
