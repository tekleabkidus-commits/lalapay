import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
for(const width of [320,1280]) test('Agent posted ledger follows account cursors and posting dates at '+width+'px',async({page})=>{
  await page.setViewportSize({width,height:900});await page.goto('http://127.0.0.1:4310/');
  await page.getByRole('link',{name:'Posted ledger',exact:true}).click();
  const ledger=page.getByRole('region',{name:'Posted ledger',exact:true}),older=ledger.getByRole('button',{name:'Older ledger page'}),
    newer=ledger.getByRole('button',{name:'Newer ledger page'}),date=ledger.getByLabel('Posting date (UTC)');
  await expect(ledger.locator('tbody tr')).toHaveCount(3);
  await expect(ledger.locator('tbody tr').first()).toContainText('−75.00 ETB');
  await expect(ledger.locator('tbody tr').first()).toContainText('12,500.75 ETB');
  await expect(ledger.locator('tbody tr').last()).toContainText('FT-LOCAL-LEDGER-15');
  expect((await new AxeBuilder({page}).include('#posted-ledger').analyze()).violations).toEqual([]);
  expect(await ledger.evaluate(el=>el.scrollWidth<=el.clientWidth+1)).toBe(true);
  await older.click();await expect(ledger.locator('tbody tr')).toHaveCount(3);
  for(const ref of ['MD-LOCAL-LEDGER-14','DP-LOCAL-LEDGER-13','WD-LOCAL-LEDGER-12']) await expect(ledger.getByRole('cell',{name:ref,exact:true})).toBeVisible();
  await older.click();await expect(ledger.locator('tbody tr')).toHaveCount(1);await expect(ledger).toContainText('+10,000.00 ETB');await expect(older).toBeDisabled();
  await newer.click();await expect(ledger).toContainText('DP-LOCAL-LEDGER-13');
  await date.fill('2026-09-17');await expect(ledger).toContainText('Staff top-up');await expect(newer).toBeDisabled();
  await date.fill('2026-09-16');await expect(ledger).toContainText('No posted entries in this selection.');
  await date.fill('2026-09-15');await expect(ledger).toContainText('A verified ledger page is unavailable.');
  await ledger.getByRole('button',{name:'All posting dates'}).click();await expect(ledger).toContainText('FT-LOCAL-LEDGER-15');
  const example=page.getByLabel('Float account example');
  await example.selectOption('stale');await expect(ledger.getByText('Stale',{exact:true})).toBeVisible();
  await expect(ledger.locator('time').nth(1)).toHaveAttribute('datetime','2026-09-18T09:10:00Z');
  await example.selectOption('zero');await expect(ledger).toContainText('No posted entries in this selection.');
  for(const key of ['replacement','unavailable','switched','revoked']) {
    await example.selectOption(key);await expect(ledger.locator('tbody tr,time')).toHaveCount(0);
  }
  await expect(page.getByRole('link',{name:'Posted ledger',exact:true})).toHaveCount(0);
  await example.selectOption('suspended');await expect(ledger).toContainText('FT-LOCAL-LEDGER-15');
  await expect(ledger).not.toContainText(/local-post-|agent-demo|account-float-demo|correlation|evidence|saved-all/);
});
test('mounted Agent ledger pins known entries and cursor pages and clears read authority',async({page})=>{
  await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal&floatReads');
  const ledger=page.getByRole('region',{name:'Posted ledger',exact:true});
  const send=(name:string,detail:object|null)=>page.evaluate(({name,detail})=>window.dispatchEvent(new CustomEvent(name,{detail})),{name,detail});
  await expect(ledger.locator('tbody tr')).toHaveCount(3);
  for(const patch of [{row:{id:'other-post'}},{row:{amount:'-74.00'}},{page:{nextCursor:'foreign-next'}}]) {
    await send('fixture-ledger-read',patch);await expect(ledger.locator('tbody tr')).toHaveCount(0);
    await expect(ledger).toContainText('A verified ledger page is unavailable.');
    await send('fixture-ledger-read',{});await expect(ledger.locator('tbody tr')).toHaveCount(3);
  }
  await send('fixture-ledger-read',null);await expect(ledger.locator('tbody tr, time')).toHaveCount(0);
  await send('fixture-ledger-read',{});await ledger.getByRole('button',{name:'Older ledger page'}).click();
  await send('fixture-float-read',{example:'switched'});await expect(ledger.locator('tbody tr, time')).toHaveCount(0);
  await send('fixture-float-read',{example:'revoked'});await expect(ledger.getByText('Ledger access unavailable.')).toBeVisible();
  await expect(page.getByRole('link',{name:'Posted ledger',exact:true})).toHaveCount(0);
});
