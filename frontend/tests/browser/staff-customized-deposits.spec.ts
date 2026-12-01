import {expect,test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const width of [320,390,1280]) test(`staff reviews completed customizations and loses detail access at ${width}px`,async({page})=>{
  await page.setViewportSize({width,height:844});
  await page.goto('http://127.0.0.1:4311/');
  await page.getByRole('link',{name:'Deposits',exact:true}).click();
  const staff=page.getByRole('region',{name:'Deposits',exact:true});
  const sample=staff.getByRole('combobox',{name:'Deposit worklist example'});
  const type=staff.getByRole('combobox',{name:'Confirmation type'});
  const inspect=(ref:string)=>staff.getByRole('button',{name:'Inspect '+ref});
  const down='DP-LOCAL-ADJUSTED-42',up='DP-LOCAL-ADJUSTED-43';
  await sample.selectOption('history');
  await type.selectOption('DOWNWARD');
  await expect(inspect(up)).toHaveCount(0);await inspect(down).click();
  await expect(staff.getByRole('heading',{name:down})).toBeFocused();
  await expect(staff).toContainText('1,000.00 ETB');await expect(staff).toContainText('500.00 ETB');
  await expect(staff).toContainText('Downward adjustment');await expect(staff).toContainText('Confirmed');
  await staff.getByRole('button',{name:'Back to deposit worklist'}).click();
  await expect(inspect(down)).toBeFocused();await type.selectOption('UPWARD');await inspect(up).click();
  await expect(staff).toContainText('1,500.00 ETB');await expect(staff).toContainText('Upward adjustment');
  const audit=await new AxeBuilder({page}).include('#staff-deposits').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
  expect(audit.violations.filter(item=>item.impact==='critical'||item.impact==='serious')).toEqual([]);
  expect(await staff.evaluate(node=>node.scrollWidth<=node.clientWidth)).toBe(true);
  await sample.selectOption('historyListOnly');await expect(inspect(up)).toBeDisabled();
  await expect(staff.getByRole('heading',{name:up})).toHaveCount(0);
  await type.selectOption('NONE');await expect(inspect('DP-LOCAL-STAFF-EXACT-41')).toBeEnabled();
  await type.selectOption('allTypes');
  await sample.selectOption('historyOrdinary');await expect(staff).not.toContainText(/DP-LOCAL-ADJUSTED|1,500.00 ETB/);
  await sample.selectOption('history');await expect(inspect(up)).toBeEnabled();await inspect(up).click();
  await sample.selectOption('historyStale');await expect(inspect(up)).toBeDisabled();
  await sample.selectOption('denied');await expect(staff).not.toContainText(/DP-LOCAL|ETB|••••/);
});

test('staff confirmed amounts match the player’s credited examples at the shared observation time',async({page})=>{
  for(const [ref,option] of [['DP-LOCAL-ADJUSTED-42','confirmedDownward'],['DP-LOCAL-ADJUSTED-43','confirmedUpward']]){
    await page.goto('http://127.0.0.1:4311/');
    const staff=page.getByRole('region',{name:'Deposits',exact:true});
    await staff.getByRole('combobox',{name:'Deposit worklist example'}).selectOption('history');
    await staff.getByRole('button',{name:'Inspect '+ref}).click();
    const requested=await staff.getByText('Requested amount',{exact:true}).count();
    expect(requested).toBe(1);
    const amounts=await staff.locator('dl dd').allTextContents();
    const observed=await staff.locator('time').first().getAttribute('datetime');
    if(!observed)throw new Error('Missing staff observation time');
    await page.getByRole('link',{name:'Support lookup',exact:true}).click();
    const lookup=page.getByRole('region',{name:'Support lookup',exact:true});
    const input=lookup.getByRole('textbox',{name:'Transaction reference'});
    await input.fill(ref); await input.press('Enter');
    const events=lookup.getByRole('listitem');
    await expect(events).toHaveCount(3);
    await expect(events.first()).toContainText(`Requested amount · ${amounts[0]}`);
    await expect(events.nth(1)).toContainText('Payment submitted');
    await expect(events.last()).toContainText(`Credited amount · ${amounts[1]}`);
    await expect(events.last().locator('time')).toHaveAttribute('datetime',observed);
    await expect(lookup).not.toContainText(/DP-LOCAL-|AG-LOCAL-|MD-••••|hold recorded/);
    await page.goto('http://127.0.0.1:4313/');
    await page.getByRole('combobox',{name:'Review session state'}).selectOption(option);
    const player=page.getByRole('region',{name:'Example deposit status'});
    await expect(player.locator('dt')).toHaveText(['Requested amount','Credited amount']);
    await expect(player.locator('dd')).toHaveText(amounts.slice(0,2));
    await expect(player.locator('time')).toHaveAttribute('datetime',observed);
    await expect(player).not.toContainText(/DP-LOCAL|AG-LOCAL|••••|adjustment/i);
  }
});
