import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const width of [320,390,1280])test(`agent confirms the supplied identity before reviewing a related routed deposit at ${width}px`,async({page})=>{
  const requests:string[]=[];
  page.on('request',r=>{if(r.method()!=='GET'||['fetch','xhr'].includes(r.resourceType()))requests.push(r.url());});
  await page.setViewportSize({width,height:844});
  await page.goto('http://127.0.0.1:4310/?player=another&related=DP-LOCAL-FAKE');
  await page.getByRole('link',{name:'Late-payment support'}).click();
  const region=page.getByRole('region',{name:'Late-payment support'});
  const sample=region.getByRole('combobox',{name:'Player lookup example'});
  const confirm=region.getByRole('button',{name:'This is the correct player'});
  const chooser=region.getByRole('combobox',{name:'Related deposit',exact:true});
  for(const [key,ref,amount,status,mask] of [
    ['first','DP-LOCAL-CLOSED-51','1,250.00 ETB','Expired','A••• D•••'],
    ['second','DP-LOCAL-CLOSED-52','425.00 ETB','Payment not found','B••• M•••'],
  ]){
    await sample.selectOption(key);
    await expect(region).toContainText(mask);await expect(region).toContainText('•••• 4321');
    await expect(region).not.toContainText(/DP-LOCAL|sample-player/);await expect(chooser).toHaveCount(0);
    await confirm.focus();await page.keyboard.press('Enter');
    await expect(chooser.getByRole('option')).toHaveCount(2);await chooser.selectOption(ref);
    await expect(region).toContainText(amount);await expect(region).toContainText(status);
    await expect(region).toContainText('Original requested amount');await expect(region).not.toContainText(/credited|available float/i);
    expect(await region.evaluate(el=>el.scrollWidth<=el.clientWidth)).toBe(true);
  }
  const audit=await new AxeBuilder({page}).include('#late-payment-support').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
  expect(audit.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
  await region.getByRole('button',{name:'Review player identity again'}).click();await expect(chooser).toHaveCount(0);
  await sample.selectOption('empty');await confirm.click();await expect(region).toContainText('No eligible deposits');
  for(const key of ['stale','unavailable']){
    await sample.selectOption(key);await expect(region).toContainText('Player verification unavailable');
    await expect(region).not.toContainText(/DP-LOCAL|4321/);
  }
  await sample.selectOption('first');await expect(chooser).toHaveCount(0);expect(requests).toEqual([]);
});

test('sample late-payment candidates match recorded routed outcomes in tenant and player views',async({page})=>{
  for(const [example,ref,playerCase] of [
    ['first','DP-LOCAL-CLOSED-51','paymentWindowExpired'],['second','DP-LOCAL-CLOSED-52','paymentNotFound'],
  ]){
    await page.goto('http://127.0.0.1:4310/');
    await page.getByRole('link',{name:'Late-payment support'}).click();
    const agent=page.getByRole('region',{name:'Late-payment support'});
    await agent.getByRole('combobox',{name:'Player lookup example'}).selectOption(example);
    await agent.getByRole('button',{name:'This is the correct player'}).click();
    await agent.getByRole('combobox',{name:'Related deposit',exact:true}).selectOption(ref);
    const at=await agent.locator('time').getAttribute('datetime');
    if(!at)throw new Error('Missing closure time');
    await page.goto('http://127.0.0.1:4311/');
    const staff=page.getByRole('region',{name:'Deposits',exact:true});
    await staff.getByRole('combobox',{name:'Deposit worklist example'}).selectOption('closed');
    await staff.getByRole('button',{name:'Inspect '+ref}).click();
    await expect(staff.getByRole('list').locator('time').last()).toHaveAttribute('datetime',at);
    await expect(staff).toContainText('Closed without a confirmed credit');
    await page.goto('http://127.0.0.1:4313/');
    await page.getByRole('combobox',{name:'Review session state'}).selectOption(playerCase);
    const player=page.getByRole('region',{name:'Example deposit status'});
    await expect(player).toContainText(ref);await expect(player.locator('time')).toHaveAttribute('datetime',at);
    await expect(player).not.toContainText(/sample-player|provider-example|A••• D•••|B••• M•••/);
  }
});
