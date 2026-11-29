import {expect,test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
for(const width of [320,390,1280]){
  for(const app of ['tenant','platform'] as const){
    test(`${app} withdrawal reason drilldown retains scope at ${width}px`,async({page})=>{
      const tenant=app==='tenant',origin='http://127.0.0.1:'+(tenant?'4311':'4312');
      const writes:string[]=[],errors:string[]=[];page.on('pageerror',err=>errors.push(err.message));page.on('request',r=>{
        if(new URL(r.url()).origin!==origin||r.method()!=='GET'||['xhr','fetch'].includes(r.resourceType()))writes.push(r.url());});
      await page.setViewportSize({width,height:844});await page.goto(origin+'/?tenant=untrusted');
      const title=tenant?'Withdrawal reasons':'Protected reasons';
      await page.getByRole('link',{name:title,exact:true}).click();
      const region=page.getByRole('region',{name:title,exact:true});
      const inspect=(code:string)=>region.getByRole('button',{name:'Inspect '+code,exact:true});
      if(tenant){
        const filter=region.getByRole('combobox',{name:'Reason ownership'});
        await filter.selectOption('tenant');await expect(inspect('AGENT_UNABLE_TO_PROCESS')).toBeVisible();
        await expect(inspect('INVALID_ACCOUNT_NUMBER')).toHaveCount(0);await inspect('AGENT_UNABLE_TO_PROCESS').click();
        await expect(region.getByRole('heading',{name:'Agent unable to process'})).toBeFocused();await expect(region).toContainText('Negative');
        await region.getByRole('button',{name:'Back to reason catalog'}).click();await expect(inspect('AGENT_UNABLE_TO_PROCESS')).toBeFocused();
        await filter.selectOption('platform');await expect(region.getByRole('button')).toHaveCount(8);await inspect('ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT').click();
        await expect(region).toContainText('Action locked');await expect(region).toContainText('Cancel');
      }else{
        const target=region.getByRole('combobox',{name:'Sample tenant projection'});await expect(region).toContainText('8 of 8');
        await target.selectOption('example-tenant-b');await expect(region).toContainText('7 of 8');await inspect('HOLD_HORIZON_SYSTEM').click();
        await expect(region).toContainText('Missing from sample');await expect(region).toContainText('System only');
        await region.getByRole('button',{name:'Back to protected templates'}).click();await expect(inspect('HOLD_HORIZON_SYSTEM')).toBeFocused();
        await inspect('PLAYER_CANCELLED_SYSTEM').click();await expect(region).toContainText('Player only');
        await target.selectOption('example-unavailable');await expect(region).toContainText('A complete tenant seed projection is unavailable');
        await expect(region.getByRole('button')).toHaveCount(8);
      }
      const axe=await new AxeBuilder({page}).include(tenant?'#withdrawal-reasons':'#protected-reasons').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
      expect(axe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
      expect(await region.evaluate(el=>el.scrollWidth<=el.clientWidth)).toBe(true);
      await region.getByRole('combobox',{name:tenant?'Tenant view example':'Operator view example'}).selectOption('denied');
      await expect(region.getByRole('button')).toHaveCount(0);await expect(region).not.toContainText(/INVALID_ACCOUNT_NUMBER|PLAYER_CANCELLED_SYSTEM|HOLD_HORIZON_SYSTEM/);
      await region.getByRole('combobox',{name:tenant?'Tenant view example':'Operator view example'}).selectOption('current');
      await expect(region.getByRole('table')).toBeVisible();
      expect(await page.evaluate(()=>[localStorage.length,sessionStorage.length])).toEqual([0,0]);expect(writes).toEqual([]);expect(errors).toEqual([]);
    });
  }
}
