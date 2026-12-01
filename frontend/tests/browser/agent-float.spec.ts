import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for(const width of [320,1280]) test(`Agent dashboard reads the four own float amounts at ${width}px`, async({page})=>{
  await page.setViewportSize({width,height:900});
  await page.goto('http://127.0.0.1:4310/');
  await page.getByRole('link',{name:'Digital float',exact:true}).click();
  const dashboard=page.getByRole('region',{name:'Digital float',exact:true}), example=dashboard.getByLabel('Float account example');
  await expect(dashboard.locator('dt')).toHaveText(['Available now','Balance','Reserved for assigned deposits','Locked pending confirmation']);
  await expect(dashboard.locator('dd')).toHaveText(['10,000.00 ETB','12,500.75 ETB','1,800.25 ETB','700.50 ETB']);
  await expect(dashboard).toContainText('Account revision 7');
  await expect(dashboard.locator('time')).toHaveAttribute('datetime','2026-09-18T09:00:00Z');
  await expect(dashboard.getByRole('button')).toHaveCount(0);
  await expect(dashboard).not.toContainText(/agent-demo|account-float-demo|DP-LOCAL|post funds/i);
  await example.selectOption('replacement');
  await expect(dashboard.locator('dd')).toHaveText(['10,500.00 ETB','12,500.75 ETB','1,300.25 ETB','700.50 ETB']);
  await expect(dashboard).toContainText('Account revision 8');
  await expect(dashboard.locator('time')).toHaveAttribute('datetime','2026-09-18T09:12:00Z');
  expect((await new AxeBuilder({page}).include('#float-overview').analyze()).violations).toEqual([]);
  expect(await dashboard.evaluate(el=>el.scrollWidth<=el.clientWidth+1)).toBe(true);
  await example.selectOption('zero'); await expect(dashboard.locator('dd')).toHaveText(Array(4).fill('0.00 ETB'));
  await example.selectOption('stale'); await expect(dashboard.getByText('Stale',{exact:true})).toBeVisible();
  await expect(dashboard.locator('time').first()).toHaveAttribute('datetime','2026-09-18T09:00:00Z');
  await expect(dashboard.locator('time').last()).toHaveAttribute('datetime','2026-09-18T09:10:00Z');
  await example.selectOption('suspended'); await expect(dashboard).toContainText('Your agent account is suspended.');
  await expect(dashboard.locator('dd').first()).toHaveText('10,000.00 ETB');
  for(const key of ['switched','unavailable','revoked']) {
    await example.selectOption(key); await expect(dashboard.locator('dd, time')).toHaveCount(0);
    await expect(dashboard).not.toContainText(/ETB|Account revision/);
  }
});

test('a delayed or contradictory read cannot replace a newer account projection in the mounted Agent app',async({page})=>{
  await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal&floatReads');
  const dashboard=page.getByRole('region',{name:'Digital float',exact:true});
  const read=(example:string,patch={})=>page.evaluate(({example,patch})=>window.dispatchEvent(new CustomEvent('fixture-float-read',{detail:{example,patch}})),{example,patch});
  await expect(dashboard.locator('dd').first()).toHaveText('10,000.00 ETB');
  await read('replacement'); await expect(dashboard.locator('dd').first()).toHaveText('10,500.00 ETB');
  await read('current'); await expect(dashboard.locator('dd')).toHaveCount(0);
  await read('replacement'); await expect(dashboard.locator('dd').first()).toHaveText('10,500.00 ETB');
  await read('replacement',{response:{session:'agent-float-session',lifecycle:'ACTIVE',observedAt:'2026-09-18T09:12:00Z',state:'CURRENT',
    snapshot:{tenant:'tenant-demo',agent:'agent-demo',account:'account-float-demo',currency:'ETB',minorUnits:2,revision:8,
      asOf:'2026-09-18T09:12:00Z',ledger_balance:'12500.75',routing_exposure:'1400.25',hard_hold:'700.50',available_float:'10400.00'}}});
  await expect(dashboard.locator('dd')).toHaveCount(0);
  await read('replacement',{lifecycle:'SUSPENDED'}); await expect(dashboard.locator('dd')).toHaveCount(0);
  await read('switched'); await expect(dashboard.locator('dd')).toHaveCount(0);
  await read('revoked'); await expect(page.getByRole('link',{name:'Digital float',exact:true})).toHaveCount(0);
  await expect(dashboard).not.toContainText(/ETB|Account revision/);
  await read('zero'); await expect(dashboard.locator('dd')).toHaveText(Array(4).fill('0.00 ETB'));
});
