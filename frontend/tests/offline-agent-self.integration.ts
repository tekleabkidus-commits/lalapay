import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import type {AgentSelfViewer} from '@lalapay/api-client';
import {OfflineOwnAccount} from '../apps/agent-portal/src/OfflineOwnAccount';

const producer = fileURLToPath(new URL('../../application/tests/Fixtures/emit-offline-agent-observation.php', import.meta.url));
const read = (tenant:string, surface='self') => JSON.parse(execFileSync('php',[producer,tenant,surface],{encoding:'utf8'}));
const east = read('east');
const viewer:AgentSelfViewer = {realm:'agent',current:true,tenant:'DEMO-TENANT-001',agent:'AG-EXAMPLE',
  account:'own-etb-account',session:'local-agent-session',revision:1,asOf:'2026-12-01T00:00:00Z'};
const render = (scope:AgentSelfViewer, observation:unknown) => renderToStaticMarkup(createElement(OfflineOwnAccount,{viewer:scope,observation}));
describe('self-only agent portal', () => {
  it('reads the four verified own amounts and approved version in a permitted suspended session', () => {
    const markup = render(viewer,east);
    for (const text of ['73.51','61.01','10.00','2.50','version 2','suspended']) expect(markup).toContain(text);
    expect(Object.keys(east).sort()).toEqual(['source','realm','scope','lifecycle','float','paymentVersion','postedTransfers','pendingDeposits'].sort());
    expect(markup).toContain('DP-01M2QJ2WP00000000000000001');
    expect(markup).not.toContain('987.50');
    expect(markup).not.toMatch(/AG-EAST-PARENT|Ambiguous|<button|<select/);
  });
  it('shows the posted own debit and own historical balance without exposing the other party’s leg', () => {
    expect(east.postedTransfers).toHaveLength(1);
    expect(east.postedTransfers[0]).toEqual({reference:'FT-01M2QJ2WP00000000000000001',sequence:2,movement:'-1.49',
      balanceBefore:'75.00',balanceAfter:'73.51',postedAt:'2026-11-01T10:15:00.000000Z'});
    expect(render(viewer,east)).toContain('Your balance after posting</dt><dd>73.51 ETB');
    for (const bad of [[...east.postedTransfers,...east.postedTransfers],[{...east.postedTransfers[0],postedAt:'2026-12-02T10:00:00Z'}],
      [{...east.postedTransfers[0],movement:'0.00'}],[{...east.postedTransfers[0],balanceAfter:'600.00'}]]) {
      expect(render(viewer,{...east,postedTransfers:bad})).not.toContain('FT-01M2');
    }
    expect(render(viewer,{...east,float:null})).not.toContain('FT-01M2');
  });
  it.each(['tenant','agent','account','session','asOf','revision','realm','current'] as const)('withholds a changed %s', field => {
    const other = {...viewer,[field]:field === 'current' ? false : field === 'revision' ? 2 : 'other'};
    expect(render(other,east)).not.toMatch(/61.01|version 2/);
  });
  it('rejects malformed matching times and non-boolean access flags at the wire boundary', () => {
    const badTime = {...viewer, asOf:'junk'};
    expect(render(badTime, {...east,scope:{...east.scope,asOf:'junk'}})).not.toMatch(/61.01|version 2/);
    expect(render({...viewer,current:'false' as unknown as boolean},east)).not.toMatch(/61.01|version 2/);
  });
  it('withholds unreadable actor lifecycles, wrong realms and corrupt account evidence', () => {
    expect(read('west')).toBeNull();
    for (const other of [read('east','agent'),read('east','company'),{...east,lifecycle:'BLOCKED'}])
      expect(render(viewer,other)).not.toMatch(/61.01|version 2/);
    expect(render(viewer,{...east,float:{...east.float,available_float:'61.02'}})).not.toMatch(/61.0[12]/);
  });
});
