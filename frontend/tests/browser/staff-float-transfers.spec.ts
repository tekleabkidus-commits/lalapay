import { expect, test } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const incoming = 'FT-01K5J6PE000000000000000001';
const outgoing = 'FT-01K5J6PE000000000000000002';
const correction = 'FT-01K5J6PE000000000000000003';

for (const width of [320, 800, 1280]) {
  test(`Staff inspects the two legs of a posted float transfer at ${width}px`, async ({ page }) => {
    const origin = 'http://127.0.0.1:4311';
    const unexpected: string[] = [];
    page.on('request', request => {
      if (new URL(request.url()).origin !== origin || request.method() !== 'GET'
        || ['fetch', 'xhr'].includes(request.resourceType())) unexpected.push(request.url());
    });
    page.on('pageerror', error => unexpected.push(error.message));

    await page.setViewportSize({ width, height: 900 });
    await page.goto(origin + '/?float_transfers.view=true&tenant=unbound');
    await page.getByRole('link', { name: 'Float transfers', exact: true }).click();
    const workbench = page.getByRole('region', { name: 'Float transfers', exact: true });
    const example = workbench.getByLabel('Transfer workbench example');
    const kind = workbench.getByLabel('Transfer kind');
    const details = (id: string) => workbench.locator('details').filter({
      has: page.locator('summary').filter({ hasText: id }),
    });
    await expect(workbench.locator('summary')).toHaveCount(3);
    const received = details(incoming);
    await received.locator('summary').focus();
    await page.keyboard.press('Enter');
    await expect(received).toContainText('−500.00 ETB');
    await expect(received).toContainText('+500.00 ETB');
    await expect(received).toContainText('12,650.75 ETB');
    await expect(received).toContainText('125.00 ETB');
    await expect(received).toContainText('12,525.75 ETB');
    await expect(received).toContainText('•••• 0087');
    await expect(received).toContainText('Relationship version');
    await expect(received).toContainText('Transfer policy version');
    await expect(workbench).toContainText('Internal float movement is excluded from tenant top-ups and revenue.');
    expect(await workbench.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
    const scan = await new AxeBuilder({ page }).include('#staff-transfers').analyze();
    expect(scan.violations).toEqual([]);

    const date = workbench.getByLabel('Posting date (UTC)');
    await date.fill('2026-09-19');
    await expect(workbench.locator('summary')).toHaveCount(2);
    const party = workbench.getByLabel('Parent or child');
    await party.selectOption({ label: '•••• 0042' });
    await expect(workbench.locator('summary')).toHaveCount(1);
    await expect(workbench.locator('summary')).toContainText(outgoing);
    const reference = workbench.getByLabel('Transfer reference');
    await reference.fill(incoming);
    await expect(workbench).toContainText('No posted transfers match these filters.');
    await reference.fill('');
    await party.selectOption({ label: 'All participants' });
    await date.fill('');
    await kind.selectOption({ label: 'Full correction' });
    await expect(workbench.locator('summary')).toHaveCount(1);
    const corrected = details(correction);
    await corrected.locator('summary').click();
    await expect(corrected).toContainText(outgoing);
    await expect(corrected).toContainText('−250.00 ETB');
    await expect(corrected).toContainText('+250.00 ETB');
    await expect(corrected).toContainText('STAFF-LOCAL-FINANCE-12');
    await expect(corrected).toContainText('STAFF-LOCAL-FINANCE-14');

    await example.selectOption({ label: 'Transfer permission removed' });
    await expect(workbench.locator('summary, time')).toHaveCount(0);
    await expect(workbench).not.toContainText(/FT-01|ETB/);
    await example.selectOption({ label: 'Tenant session changed' });
    await expect(workbench.locator('summary, time')).toHaveCount(0);
    await expect(workbench).not.toContainText(/FT-01|ETB/);
    await example.selectOption({ label: 'Verified empty history' });
    await expect(workbench.locator('summary')).toHaveCount(0);
    await example.selectOption({ label: 'Current transfer history' });
    await expect(workbench.locator('summary')).toHaveCount(3);
    expect(unexpected).toEqual([]);
  });
}

test('An already mounted staff workbench rechecks the supplied observation and grant', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('http://127.0.0.1:4320/staff-transfers.html');
  const workbench = page.getByRole('region', { name: 'Float transfers Float transfers', exact: true });
  const replace = (name: string) => page.evaluate(value => {
    window.dispatchEvent(new CustomEvent('staff-transfer-observation', { detail: value }));
  }, name);
  await expect(workbench.locator('summary')).toHaveCount(2);
  await replace('current');
  const receipt = workbench.locator('details').filter({ has: page.locator('summary').filter({ hasText: outgoing }) });
  await receipt.locator('summary').click();
  await expect(receipt).toContainText('Corrected by Corrected by');
  await expect(receipt).toContainText(correction);
  await expect(receipt).toContainText('50.00 ETB');
  await expect(receipt).toContainText('600.00 ETB');
  expect(await workbench.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  await replace('earlier');
  await expect(workbench).toContainText('A verified transfer history is unavailable.');
  await expect(workbench.locator('details')).toHaveCount(0);
  await replace('current');
  await expect(workbench.locator('details')).toHaveCount(3);
  await replace('denied');
  await expect(workbench).toContainText('Transfer history access unavailable.');
  await expect(workbench).not.toContainText(/FT-01|ETB|STAFF-LOCAL/);
  await expect(page.locator('a[href="#staff-transfers"]')).toHaveCount(0);
});
