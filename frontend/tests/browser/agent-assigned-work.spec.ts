import {expect,test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
for (const width of [320,390,1280]) {
  test(`agent assigned work opens the matching read-only detail and clears inaccessible records at ${width}px`, async({page})=>{
    const errors:string[]=[], writes:string[]=[];
    page.on('pageerror',e=>errors.push(e.message));
    page.on('request',r=>{if(!['GET','HEAD'].includes(r.method()) || ['fetch','xhr'].includes(r.resourceType()) ||
      new URL(r.url()).origin!=='http://127.0.0.1:4310') writes.push(r.url());});
    await page.setViewportSize({width,height:844});await page.goto('http://127.0.0.1:4310/?record=DP-PRIVATE&agent=other');
    const work=page.getByRole('region',{name:'Assigned work',exact:true});
    await expect(work).toBeVisible();
    const kind=work.getByRole('combobox',{name:'Work type'}), filter=work.getByRole('combobox',{name:'Deposit status'});
    const source=work.getByRole('combobox',{name:'Queue example'});
    const open=(ref:string)=>work.getByRole('button',{name:'Open '+ref,exact:true});
    const back=work.getByRole('button',{name:'Back to assignments'});
    await expect(open('DP-LOCAL-DOWN')).toBeVisible();await expect(open('DP-LOCAL-AWAITING')).toBeVisible();
    await filter.selectOption('AWAITING_PAYMENT');await work.getByRole('combobox',{name:'Payment method'}).selectOption('bank');
    await expect(open('DP-LOCAL-DOWN')).toHaveCount(0);
    await open('DP-LOCAL-AWAITING').click();await expect(work.getByRole('heading',{name:'Deposit details · DP-LOCAL-AWAITING'})).toBeFocused();
    await expect(work).toContainText('1,000.00 ETB');await expect(work).toContainText('Awaiting payment');
    await expect(work).toContainText('•••• 4321');await expect(work).toContainText('8 min');
    await expect(work.getByRole('button')).toHaveCount(1);
    await back.click();await expect(open('DP-LOCAL-AWAITING')).toBeFocused();await expect(filter).toHaveValue('AWAITING_PAYMENT');
    const method=work.getByRole('combobox',{name:'Payment method'});
    await expect(open('DP-LOCAL-WALLET')).toHaveCount(0);
    await method.selectOption('wallet');await expect(open('DP-LOCAL-AWAITING')).toHaveCount(0);await open('DP-LOCAL-WALLET').click();
    await expect(work).toContainText('350.00 ETB');await expect(work).toContainText('Mobile money');await expect(work).toContainText('•••• 8765');
    await back.click();await expect(open('DP-LOCAL-WALLET')).toBeFocused();await expect(method).toHaveValue('wallet');
    await method.selectOption('bank');await filter.selectOption('all');await open('DP-LOCAL-DOWN').click();await expect(work).toContainText('Submission SLA');
    await expect(work).toContainText('3 min');await back.click();
    await kind.selectOption('withdrawals');await expect(filter).toHaveCount(0);await expect(work.getByRole('combobox',{name:'Payment method'})).toHaveCount(0);
    for(const [ref,status,minutes] of [['WD-LOCAL-ASSIGNED','Assigned','2 min'],['WD-LOCAL-PROCESSING','Processing','6 min']]){
      await open(ref).click();await expect(work.getByRole('heading',{name:'Withdrawal details · '+ref})).toBeFocused();
      await expect(work).toContainText('2,500.00 ETB');await expect(work).toContainText(status);await expect(work).toContainText(minutes);
      await expect(work).toContainText('•••• 1234');await expect(work.getByRole('button')).toHaveCount(1);
      await back.click();await expect(open(ref)).toBeFocused();
    }
    await source.selectOption('stale');await expect(work).toContainText('Last known assignments');await expect(open('WD-LOCAL-PROCESSING')).toBeDisabled();
    await source.selectOption('empty');await expect(work).toContainText('No assignments match');await expect(work).not.toContainText('DP-LOCAL');
    for(const s of ['unbound','removed']){
      await source.selectOption('current');await kind.selectOption('deposits');await open('DP-LOCAL-DOWN').click();await source.selectOption(s);
      await expect(work).toContainText('Assigned work unavailable');await expect(work).not.toContainText(/DP-LOCAL|WD-LOCAL|ETB|4321|1234/);
    }
    await source.selectOption('current');await expect(open('DP-LOCAL-DOWN')).toBeVisible();
    expect(await work.evaluate(el=>el.scrollWidth<=el.clientWidth)).toBe(true);
    const audit=await new AxeBuilder({page}).include('#assigned-work').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
    expect(audit.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
    expect((await undersizedTargets(page)).filter(v=>v.label?.startsWith('Open '))).toEqual([]);
    expect(errors).toEqual([]);expect(writes).toEqual([]);
  });
}

for (const mode of ['scrolling','paged']) {
  test(`agent assigned work restores the exact deep keyboard opener in ${mode} mode`,async({page})=>{
    await page.setViewportSize({width:1280,height:900});
    await page.goto('http://127.0.0.1:4320/?agent-work-window');
    const work=page.getByRole('region',{name:'Assigned work',exact:true});
    if(mode==='paged') await work.getByRole('radio',{name:'Paged view'}).check();
    await work.getByRole('textbox',{name:'Row in retained window'}).fill('64');
    await work.getByRole('button',{name:'Go to row'}).click();
    const opener=work.getByRole('button',{name:'Open DP-LOCAL-063',exact:true});
    const target=work.locator('[data-index="63"]');
    await expect(target).toBeFocused();
    await opener.focus();
    const position=()=>target.evaluate(row=>row.getBoundingClientRect().top-row.closest('.collection-viewport')!.getBoundingClientRect().top);
    const before=await position();
    await page.keyboard.press('Enter');await expect(work.getByRole('heading',{name:'Deposit details · DP-LOCAL-063'})).toBeFocused();
    await expect(work.getByRole('table')).toHaveCount(0);
    await work.getByRole('button',{name:'Back to assignments'}).focus();await page.keyboard.press('Enter');
    await expect(opener).toBeFocused();
    expect(Math.abs(await position()-before)).toBeLessThanOrEqual(3);
    await page.keyboard.press('Enter');
    await page.getByRole('button',{name:'Move selected member to the first row'}).click();
    await work.getByRole('button',{name:'Back to assignments'}).click();
    await expect(opener).toBeFocused();
    await expect(opener.locator('xpath=ancestor::*[@role="row"]')).toHaveAttribute('data-index','0');
    await page.keyboard.press('Enter');
    await page.getByRole('button',{name:'Remove selected member'}).click();
    await expect(work.getByRole('heading',{name:'Assigned deposits'})).toBeFocused();
    await expect(opener).toHaveCount(0);
    await page.getByRole('button',{name:'Revoke the window'}).click();
    await expect(work).toContainText('Assigned work unavailable');
    await expect(work.getByRole('table')).toHaveCount(0);
    await expect(work).not.toContainText(/DP-LOCAL|4321|ETB/);
  });
}
