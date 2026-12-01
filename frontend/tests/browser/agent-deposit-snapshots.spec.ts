import {expect,test} from '@playwright/test';

for(const width of [320,1280])test(`agent assigned windows reconcile with staff and player deposit history at ${width}px`,async({page})=>{
  await page.setViewportSize({width,height:844});
  for(const [ref,amount,agentStatus,timer,staffState,playerScenario,playerTitle] of [
    ['DP-LOCAL-CLOSED-51','1,250.00 ETB','Awaiting payment','Payment window remaining','EXPIRED','paymentWindowExpired','Payment window expired'],
    ['DP-LOCAL-CLOSED-52','425.00 ETB','Payment submitted','Submission SLA remaining','PAYMENT_NOT_FOUND','paymentNotFound','Payment not found'],
  ]){
    await page.goto('http://127.0.0.1:4310/');
    const work=page.getByRole('region',{name:'Assigned work',exact:true});
    const window=work.getByRole('combobox',{name:'Queue example'});
    await window.selectOption('firstWindow');
    await work.getByRole('button',{name:'Open '+ref}).click();
    await expect(work.getByRole('heading',{name:'Deposit details · '+ref})).toBeFocused();
    await expect(work).toContainText(amount);await expect(work).toContainText(agentStatus);
    await expect(work).toContainText('•••• 4321');await expect(work).toContainText(timer);await expect(work).toContainText('4 min');
    await window.selectOption('laterWindow');
    await expect(work.getByRole('button',{name:'Open '+ref})).toHaveCount(0);
    await expect(work).not.toContainText(/DP-LOCAL-CLOSED|Payment not found|expired/i);
    await work.getByRole('button',{name:'Open DP-LOCAL-OPEN-53'}).click();
    await expect(work).toContainText('Payment submitted');await expect(work).toContainText('0 min');
    await expect(work).toContainText('265.00 ETB');expect(await work.evaluate(el=>el.scrollWidth<=el.clientWidth)).toBe(true);
    await page.goto('http://127.0.0.1:4311/');
    const staff=page.getByRole('region',{name:'Deposits',exact:true});
    await staff.getByRole('combobox',{name:'Deposit worklist example'}).selectOption('closed');
    await staff.getByRole('combobox',{name:'Deposit status'}).selectOption(staffState);
    await staff.getByRole('button',{name:'Inspect '+ref}).click();await expect(staff).toContainText(amount);
    await expect(staff).toContainText('Closed without a confirmed credit');
    const at=await staff.getByRole('list').locator('time').last().getAttribute('datetime');
    if(!at)throw new Error('Staff closure time missing');
    if(staffState === 'PAYMENT_NOT_FOUND') {
      await page.getByRole('link',{name:'Support lookup',exact:true}).click();
      const lookup=page.getByRole('region',{name:'Support lookup',exact:true});
      const input=lookup.getByRole('textbox',{name:'Transaction reference'});
      await input.fill(ref); await input.press('Enter');
      const events=lookup.getByRole('listitem');
      await expect(events).toHaveCount(3); await expect(events.first()).toContainText(amount);
      await expect(events.last()).toContainText('Payment not found recorded');
      await expect(events.last().locator('time')).toHaveAttribute('datetime',at);
    }
    await page.goto('http://127.0.0.1:4313/');
    await page.getByRole('combobox',{name:'Review session state'}).selectOption(playerScenario);
    const player=page.getByRole('region',{name:'Example deposit status'});
    await expect(player.getByRole('heading')).toHaveText(playerTitle);await expect(player).toContainText(ref);
    await expect(player.locator('time')).toHaveAttribute('datetime',at);
    await expect(player).not.toContainText(/••••|ETB|AG-LOCAL/);
  }
});
