import {expect,test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
for(const width of [320,390,1280])test(`staff withdrawal worklist opens bound timeline and claim at ${width}px`,async({page})=>{
  const errors:string[]=[],calls:string[]=[];
  const origin='http://127.0.0.1:4311';page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{
    if(new URL(r.url()).origin!==origin||r.method()!=='GET'||['fetch','xhr'].includes(r.resourceType()))calls.push(r.url());});
  await page.setViewportSize({width,height:844});await page.goto(origin+'/?withdrawal=WD-PRIVATE&tenant=other');
  await page.getByRole('link',{name:'Withdrawals',exact:true}).click();const region=page.getByRole('region',{name:'Withdrawals',exact:true});
  const family=region.getByRole('combobox',{name:'Status family'}),example=region.getByRole('combobox',{name:'Withdrawal worklist example'});
  const open=(id:string)=>region.getByRole('button',{name:'Inspect '+id,exact:true}),back=region.getByRole('button',{name:'Back to withdrawal worklist'});
  await expect(region.getByRole('button')).toHaveCount(4);await expect(region).not.toContainText(/agent-demo|staff-observation-agent-/);await family.selectOption('active');await expect(region.getByRole('button')).toHaveCount(2);
  await open('WD-LOCAL-ASSIGNED-31').click();await expect(region.getByRole('heading',{name:'WD-LOCAL-ASSIGNED-31'})).toBeFocused();
  await expect(region).toContainText('AGENT_UNABLE_TO_PROCESS');await expect(region).toContainText('Reason version 2');await expect(region).toContainText('•••• 3171');
  await back.click();await expect(open('WD-LOCAL-ASSIGNED-31')).toBeFocused();
  await open('WD-LOCAL-PROCESSING').click();await expect(region).toContainText('2,500.00 ETB');await expect(region).toContainText('•••• 1234');await expect(region).toContainText('AG-LOCAL-32');await expect(region).not.toContainText(/agent-demo|staff-observation-agent-/);
  await expect(region).not.toContainText(/TX-LOCAL|AGENT_UNABLE_TO_PROCESS/);await back.click();
  await family.selectOption('claims');await open('WD-LOCAL-CLAIMED-33').click();
  await expect(region).toContainText('TX-LOCAL-CLAIM-33');await expect(region).toContainText('awaiting provider finality');
  await back.click();await family.selectOption('frozen');await open('WD-LOCAL-FROZEN-20').click();
  await expect(region).toContainText('No payment or release outcome is established.');await expect(region.getByRole('button')).toHaveCount(1);
  expect(await region.evaluate(el=>el.scrollWidth<=el.clientWidth)).toBe(true);
  const audit=await new AxeBuilder({page}).include('#staff-withdrawals').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
  expect(audit.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
  await example.selectOption('stale');await expect(open('WD-LOCAL-FROZEN-20')).toBeDisabled();await expect(region).not.toContainText('••••');
  await example.selectOption('empty');await expect(region).toContainText('No withdrawals in this selection');
  await example.selectOption('denied');await expect(region).toContainText('Withdrawal worklist unavailable');await expect(region).not.toContainText(/WD-LOCAL|TX-LOCAL|ETB|••••/);
  expect(errors).toEqual([]);expect(calls).toEqual([]);expect(await page.evaluate(()=>[localStorage.length,sessionStorage.length])).toEqual([0,0]);
});
