import {expect,test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';

for(const width of [390,1280])test(`staff reads bound float and active deposit components at ${width}px`,async({page},info)=>{
 const origin='http://127.0.0.1:4311',calls:string[]=[],errors:string[]=[];
 page.on('pageerror',error=>errors.push(error.message));
 page.on('request',request=>{if(new URL(request.url()).origin!==origin||request.method()!=='GET'||['fetch','xhr'].includes(request.resourceType()))calls.push(request.url());});
 await page.setViewportSize({width,height:900});
 await page.goto(origin+'/?agent=untrusted');
 await page.getByRole('link',{name:'Agent float',exact:true}).click();
 const region=page.getByRole('region',{name:'Agent float',exact:true});
 const choices=region.getByRole('combobox',{name:'Staff float example'});
 const toggle=(text:string)=>region.locator('summary').filter({hasText:text});
 const reservations=toggle('Inspect active reservations'),holds=toggle('Inspect active holds');
 await expect(region.getByRole('heading',{name:'AG-LOCAL-FLOAT',exact:true})).toBeVisible();
 for(const [label,amount] of [['Balance','12,500.75 ETB'],['Reserved for assigned deposits','1,800.25 ETB'],['Locked pending confirmation','700.50 ETB'],['Available now','10,000.00 ETB']]){
  await expect(region.locator('dt').filter({hasText:label}).locator('+ dd')).toHaveText(amount);
 }
 await reservations.focus();await page.keyboard.press('Enter');
 await expect(region.getByRole('row',{name:/DP-FLOAT-ASSIGNED/})).toContainText('1,300.25 ETB');
 await expect(region.getByRole('row',{name:/DP-FLOAT-SECOND/})).toContainText('500.00 ETB');
 await holds.click();await expect(region.getByRole('row',{name:/DP-FLOAT-CREDIT/})).toContainText('700.50 ETB');
 await region.screenshot({path:info.outputPath('agent-float-staff-'+width+'.png')});
 expect(await undersizedTargets(page)).toEqual([]);
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
 const scan=await new AxeBuilder({page}).include('#staff-agent-float').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
 expect(scan.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 await choices.selectOption('replacement');await expect(region.locator('details[open]')).toHaveCount(0);
 await expect(region).toContainText('10,500.00 ETB');await reservations.click();
 await expect(region.getByRole('row',{name:/DP-FLOAT-SECOND/})).toHaveCount(0);
 await choices.selectOption('missing');await holds.click();await expect(region.getByText('Component evidence unavailable.')).toBeVisible();
 await choices.selectOption('zero');await reservations.click();await expect(region.getByText('No active routing exposures.')).toBeVisible();
 await holds.click();await expect(region.getByText('No active float holds.')).toBeVisible();
 await choices.selectOption('restricted');await expect(region.getByText('Float unavailable')).toBeVisible();
 await expect(region.locator('dd,summary,table,time')).toHaveCount(0);
 await expect(region).not.toContainText(/DP-FLOAT|AG-LOCAL|agent-demo|staff-view-demo|account-float-demo/);
 await expect(region.getByRole('button')).toHaveCount(0);expect(calls).toEqual([]);expect(errors).toEqual([]);
});
