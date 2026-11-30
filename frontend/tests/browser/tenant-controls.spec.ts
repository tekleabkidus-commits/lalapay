import AxeBuilder from '@axe-core/playwright';
import {expect, test} from '@playwright/test';

test('tenant controls distinguish restrictions and clear expanded facts on scope or grant change', async ({page}) => {
  await page.setViewportSize({width: 320, height: 860});
  await page.goto('http://127.0.0.1:4320/tenant-controls.html');
  const region = page.getByRole('region', {name: 'Operational controls'});
  const toggle = async (summary: string) => {
    const target = region.locator('summary').filter({hasText: summary});
    await target.focus();
    await page.keyboard.press('Enter');
  };
  const change = (state: string) => page.evaluate(detail =>
    window.dispatchEvent(new CustomEvent('control-observation', {detail})), state);
  await toggle('Manual deposits');
  await expect(region.getByText('Missing · Provider player lookup')).toBeVisible();
  await expect(region.getByText('PSP callback deposits · Unavailable')).toBeVisible();
  await toggle('Outbound webhooks');
  await expect(region.getByText('Unavailable to this tenant')).toBeVisible();
  await toggle('Withdrawal payout proof');
  await expect(region.getByText('2,500.00 ETB')).toBeVisible();
  await toggle('Amount bounds · EC-DEMO-01');
  await expect(region.getByText('10,000.00 ETB')).toBeVisible();
  await toggle('Withdrawals · EC-DEMO-02');
  await expect(region.getByText(/Frozen, payout-claimed and exception cases are exempt/)).toBeVisible();
  await toggle('Agent AG-DEMO-14');
  await expect(region.getByText(/Assigned work can continue/)).toBeVisible();
  await toggle('Pending independent approval');
  await expect(region.getByText('STAFF-DEMO-05')).toBeVisible();
  await expect(region.locator('button, input, form')).toHaveCount(0);
  expect(await region.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  expect(await region.locator('summary').first().evaluate(el => el.getBoundingClientRect().height >= 44)).toBe(true);
  expect((await new AxeBuilder({page}).include('main').analyze()).violations).toEqual([]);
  await change('audit');
  await expect(region.getByRole('heading', {name: 'Feature setting history'})).toBeVisible();
  await expect(region).not.toContainText(/STAFF-DEMO-05|2,500.00|10,000.00|Provider player lookup/);
  await change('empty');
  await expect(region.getByText('No active controls in this observation.')).toBeVisible();
  await change('stale');
  await expect(region.locator('summary')).toHaveCount(0);
  await expect(region).not.toContainText(/No active controls|AP-DEMO|ETB/);
  await change('denied');
  await expect(region).toHaveCount(0);
});
