import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
const topup='FR-01M2QJ2WP00000000000000001',cashout='FR-01M2T66HG00000000000000002',approved='FR-01M2W7DYC00000000000000005';
for(const width of [320,1280]) test('Agent funding history distinguishes review, dual approval and posted credits and debits at '+width+'px',async({page})=>{
  await page.setViewportSize({width,height:900});await page.goto('http://127.0.0.1:4310/');
  await page.getByRole('link',{name:'Funding request history',exact:true}).click();
  const history=page.getByRole('region',{name:'Funding request history',exact:true}),request=history.getByLabel('Funding request',{exact:true}),
    example=history.getByLabel('Funding history example'),posting=history.getByRole('heading',{name:'Ledger posting',exact:true});
  await expect(request.locator('option')).toHaveCount(7);
  await expect(history.locator('dd')).toHaveText(['Top-up','800.00 ETB','Under review']);
  await example.selectOption('earlier');await expect(history.locator('dd').last()).toHaveText('Submitted');
  await example.selectOption('current');await request.selectOption(approved);
  await expect(history.locator('dd')).toHaveText(['Cash-out','600.00 ETB','Approved — awaiting second approval']);
  await expect(posting).toHaveCount(0);await expect(history.locator('ol li').last()).toContainText('First approval recorded');
  await request.selectOption(cashout);await expect(history.locator('dd')).toHaveText(['Cash-out','350.00 ETB','Executed']);
  await expect(history.getByText('FFR-'+cashout,{exact:true})).toBeVisible();await expect(history).toContainText('Staff deduction · −350.00 ETB');
  await request.selectOption(topup);await expect(history.getByText('FFR-'+topup,{exact:true})).toBeVisible();
  await expect(history).toContainText('Staff top-up · +10,000.00 ETB');await expect(history.locator('time').last()).toHaveAttribute('datetime','2026-09-17T12:00:00Z');
  expect((await new AxeBuilder({page}).include('#funding-history').analyze()).violations).toEqual([]);
  expect(await history.evaluate(el=>el.scrollWidth<=el.clientWidth+1)).toBe(true);
  await expect(history.getByRole('button')).toHaveCount(0);await expect(history).not.toContainText(/local-post-|local-funding-post|agent-demo|bank_ref|proof_digest/);
  await request.selectOption('FR-01M2TD28R00000000000000003');await expect(history).toContainText('The transfer is not yet visible.');
  await expect(history).toContainText('You may resubmit with the same proof.');await expect(posting).toHaveCount(0);
  await request.selectOption('FR-01M2TKY0000000000000000007');await expect(history).toContainText('This proof cannot be used again.');
  await request.selectOption('FR-01M2TGG4C00000000000000004');await expect(history.locator('dd').last()).toHaveText('Withdrawn');
  await example.selectOption('off');await expect(history).toContainText('Existing requests remain visible.');await expect(request.locator('option')).toHaveCount(7);
  await example.selectOption('stale');await expect(history.getByText('Stale',{exact:true})).toBeVisible();
  await expect(history.locator('time').nth(1)).toHaveAttribute('datetime','2026-09-19T10:15:00Z');
  await example.selectOption('missing');await expect(history).toContainText('A verified funding request history is unavailable.');await expect(request).toHaveCount(0);
  await example.selectOption('current');await page.getByLabel('Float account example').selectOption('zero');await expect(history).toContainText('No funding requests in this verified history.');
  await page.getByLabel('Float account example').selectOption('revoked');await expect(history.locator('time,dd,select')).toHaveCount(0);
  await expect(page.getByRole('link',{name:'Funding request history',exact:true})).toHaveCount(0);
});
test('mounted funding history rejects stale, changed and unauthorised reads',async({page})=>{
  await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal&floatReads');
  const history=page.getByRole('region',{name:'Funding request history',exact:true});
  const send=(name:string,detail:object|null)=>page.evaluate(({name,detail})=>window.dispatchEvent(new CustomEvent(name,{detail})),{name,detail});
  await expect(history.locator('dd').last()).toHaveText('Submitted');
  await send('fixture-funding-read',{example:'current'});await expect(history.locator('dd').last()).toHaveText('Under review');
  for(const change of [{example:'earlier'},{example:'current',amount:'850.00'},null]) {
    await send('fixture-funding-read',change);await expect(history.locator('dd,time')).toHaveCount(0);
    await send('fixture-funding-read',{example:'current'});await expect(history.locator('dd').last()).toHaveText('Under review');
  }
  await send('fixture-float-read',{example:'switched'});await expect(history.locator('dd,time')).toHaveCount(0);
  await send('fixture-float-read',{example:'revoked'});await expect(history).toContainText('Funding request history access unavailable.');
});
