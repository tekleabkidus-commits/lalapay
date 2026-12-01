import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for(const width of [320,390,1280])test(`recorded closure and player support reference at ${width}px`,async({page})=>{
  await page.setViewportSize({width,height:844});
  for(const [state,playerScenario,ref,eventAt] of [
    ['EXPIRED','paymentWindowExpired','DP-LOCAL-CLOSED-51','2026-09-10T10:15:00Z'],
    ['PAYMENT_NOT_FOUND','paymentNotFound','DP-LOCAL-CLOSED-52','2026-09-10T10:06:00Z'],
  ]){
    await page.goto('http://127.0.0.1:4311/');
    await page.getByRole('link',{name:'Deposits',exact:true}).click();
    const staff=page.getByRole('region',{name:'Deposits',exact:true});
    const sample=staff.getByRole('combobox',{name:'Deposit worklist example'});
    await sample.selectOption('closed');await staff.getByRole('combobox',{name:'Deposit status'}).selectOption(state);
    const inspect=staff.getByRole('button',{name:'Inspect '+ref});
    await inspect.click();await expect(staff.getByRole('heading',{name:ref})).toBeFocused();
    await expect(staff).toContainText('Closed without a confirmed credit');
    await expect(staff).not.toContainText(/Confirmation outstanding|No payment was made|Submission SLA deadline/);
    const history=staff.getByRole('list');
    await expect(history.locator('time').last()).toHaveAttribute('datetime',eventAt);
    if(state==='EXPIRED'){
      await expect(history).toContainText('Payment window ended');await expect(history).not.toContainText('Payment submitted');
      await expect(staff).toContainText('1,250.00 ETB');
      await expect(history.locator('time').nth(1)).toHaveAttribute('datetime','2026-09-10T10:05:00Z');
    }else{
      await expect(history).toContainText('Payment submitted');await expect(history).not.toContainText('Payment window ended');
    }
    const audit=await new AxeBuilder({page}).include('#staff-deposits').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
    expect(audit.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
    expect(await staff.evaluate(el=>el.scrollWidth<=el.clientWidth)).toBe(true);
    await staff.getByRole('button',{name:'Back to deposit worklist'}).click();await expect(inspect).toBeFocused();
    await inspect.click();await sample.selectOption('closedListOnly');await expect(inspect).toBeDisabled();
    if(state==='PAYMENT_NOT_FOUND'){
      await sample.selectOption('expiredOnly');await expect(staff).not.toContainText(ref);
    }
    await sample.selectOption('closed');await inspect.click();await sample.selectOption('closedStale');
    await expect(inspect).toBeDisabled();await sample.selectOption('denied');await expect(staff).not.toContainText(ref);
    await page.goto('http://127.0.0.1:4313/?ref=DP-LOCAL-FOREIGN');
    const selection=page.getByRole('combobox',{name:'Review session state'});
    if(state==='EXPIRED'){
      await selection.selectOption('depositInstructions');
      const instructions=page.getByRole('region',{name:'Sample deposit instructions'});
      await expect(instructions).toContainText(ref);await expect(instructions).toContainText('1,250.00 ETB');
      await expect(instructions.locator('time')).toHaveAttribute('datetime','2026-09-10T10:05:00Z');
      await instructions.getByRole('button',{name:'View recorded expiry example'}).click();
    }else await selection.selectOption(playerScenario);
    const player=page.getByRole('region',{name:'Example deposit status'});
    await expect(player).toContainText(ref);await expect(player.locator('time')).toHaveAttribute('datetime',eventAt);
    await expect(player).not.toContainText(/ETB|AG-LOCAL|DP-LOCAL-FOREIGN|••••|ledger/i);
    await selection.selectOption('offline');await expect(player).toContainText(ref);
    await selection.selectOption('revoked');await expect(player).toHaveCount(0);
    await selection.selectOption('offline');await expect(page.getByRole('main')).not.toContainText(ref);
  }
});
