import {describe,it,expect} from 'vitest';
import {renderToString} from 'react-dom/server';
import {createElement} from 'react';
import {protectedReasons,seededReasons,validReason} from '@lalapay/shared-utils';
import {ProtectedReasons,seedStatus,type OperatorView} from '../apps/saas-admin/src/ProtectedReasons';
import {WithdrawalReasons,type ReasonView} from '../apps/backoffice/src/WithdrawalReasons';

describe('read-only withdrawal reason catalogs',()=>{
  const rows=seededReasons('sample');
  const staff:ReasonView={tenant:'sample',revision:'r1',realm:'tenant',grants:['withdrawal_reasons.view'],rows};
  const platform:OperatorView={operator:'operator',revision:'r1',realm:'saas',grants:['saas.protected_reasons.manage'],targets:[]};
  it('retains the eight protected defaults and distinguishes the player-only reason',()=>{
    expect(rows.length).toBe(8);expect(rows.every(validReason)).toBe(true);
    expect(rows.filter(r=>r.action==='REDIRECT').map(r=>r.code)).toEqual(['AGENT_UNAVAILABLE_SYSTEM']);
    expect(protectedReasons.find(r=>r.code==='PLAYER_CANCELLED_SYSTEM')).toMatchObject({actor:'player',category:'PLAYER_DETAILS'});
  });
  it('accepts translated protected labels and rejects broken locks, duplicates and unsupported seed evidence',()=>{
    const r=rows[0],seed={tenant:'sample',complete:true,rows};
    expect(validReason({...r,label:'Edited display text',version:4})).toBe(true);
    for(const change of [{action:'REDIRECT'},{protected:false},{active:false},{impact:'NEGATIVE'},{category:'AGENT'},{version:0}]){
      expect(seedStatus('sample',{...seed,rows:[{...r,...change} as typeof r]},r.code)).toBe('conflict');
    }
    expect(seedStatus('sample',{...seed,rows:[r,r]},r.code)).toBe('conflict');
    expect(seedStatus('sample',{...seed,rows:[]},r.code)).toBe('absent');
    expect(seedStatus('sample',{...seed,complete:false},r.code)).toBe('unknown');
    expect(seedStatus('other',seed,r.code)).toBe('unknown');
    expect(seedStatus('sample',seed,'INVENTED')).toBe('unknown');
  });
  it('hides both catalogs across realms and excludes foreign or ambiguous tenant records',()=>{
    for(const view of [null,{...staff,revision:'   '},{...staff,realm:'saas' as const},{...staff,grants:['saas.protected_reasons.manage']}]) {
      expect(renderToString(createElement(WithdrawalReasons,{view}))).not.toContain('INVALID_ACCOUNT_NUMBER');
    }
    for(const view of [null,{...platform,revision:'   '},{...platform,realm:'tenant' as const},{...platform,grants:['withdrawal_reasons.view']}]) {
      expect(renderToString(createElement(ProtectedReasons,{view}))).not.toContain('INVALID_ACCOUNT_NUMBER');
    }
    const html=renderToString(createElement(WithdrawalReasons,{view:{...staff,rows:[...rows,rows[0],{...rows[2],tenant:'foreign',label:'Foreign label'}]}}));
    expect(html).not.toContain(rows[0].code);expect(html).not.toContain('Foreign label');expect(html).toContain(rows[2].code);
  });
});
