import {expect, test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const width of [320, 1280]) test(`staff reads masked withdrawal reports and unresolved histories at ${width}px`, async ({page}) => {
  await page.setViewportSize({width, height:900});
  await page.goto('http://127.0.0.1:4311/');
  await page.getByRole('link', {name:'Support lookup', exact:true}).click();
  const lookup = page.getByRole('region', {name:'Support lookup', exact:true});
  const query = lookup.getByRole('textbox', {name:'Transaction reference'});
  const rows = lookup.getByRole('listitem');
  for (const [ref, mask, amount, labels] of [
    ['WD-LOCAL-ASSIGNED-31','WD-••••-31','875.00 ETB',['Withdrawal assignment','Withdrawal reassigned']],
    ['WD-LOCAL-FROZEN-20','WD-••••-20','2,500.00 ETB',['Withdrawal assignment','Withdrawal processing','Withdrawal frozen for review']],
    ['WD-LOCAL-CLAIMED-33','WD-••••-33','590.50 ETB',['Withdrawal assignment','Withdrawal processing','Agent reported payout']],
    ['WD-LOCAL-STAFF-CLAIM-34','WD-••••-34','842.00 ETB',['Withdrawal assignment','Withdrawal processing','Withdrawal frozen for review','Staff recorded payout on behalf of the agent']],
  ] as const) {
    await query.fill(ref);
    await query.press('Enter');
    await expect(query).toHaveValue('');
    await expect(rows.locator('strong')).toHaveText([...labels]);
    await expect(rows.first()).toContainText('Withdrawal amount · ' + amount);
    await expect(rows.last()).toContainText(mask);
    await expect(lookup.locator('time').first()).toHaveAttribute('datetime','2026-09-10T09:00:00Z');
    await expect(lookup.getByText('Provider finality outstanding')).toHaveCount(ref.includes('CLAIM') ? 1 : 0);
    await expect(lookup.getByRole('list')).not.toContainText(/WD-LOCAL-|TX-LOCAL-|AG-LOCAL-|staff-observation|•••• [0-9]{4}|confirmed|complete|settled|credited|unable to process/i);
  }
  expect((await new AxeBuilder({page}).include('#support-lookup').analyze()).violations).toEqual([]);
  expect(await lookup.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  await query.fill('WD-••••-34');
  await query.press('Enter');
  await expect(lookup).toContainText('No matching timeline.');
  await expect(rows).toHaveCount(0);
  const sample = lookup.getByRole('combobox', {name:'Support lookup example'});
  await sample.selectOption('staffClaimed');
  await lookup.getByRole('button', {name:'Open example timeline'}).click();
  await expect(rows.last()).toContainText('Staff recorded payout on behalf of the agent');
  for (const observation of ['stale','denied']) {
    await sample.selectOption(observation);
    await expect(lookup).toContainText('Support lookup unavailable.');
    await expect(query).toHaveCount(0);
    await expect(rows).toHaveCount(0);
  }
});
