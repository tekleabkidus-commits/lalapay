import AxeBuilder from '@axe-core/playwright';
import { expect, test, type Locator } from '@playwright/test';

async function openFirstCase(workbench: Locator) {
  const detail = workbench.locator('details').first();
  await detail.locator('summary').focus();
  await detail.locator('summary').press('Enter');
  await expect(detail).toHaveAttribute('open', '');
  return detail;
}

async function expectUnposted(detail: Locator) {
  await expect(detail.locator('dt').filter({
    hasText: /^(Source ledger entry|Recipient ledger entry|Balance after posting|Recipient recovery|Recipient balance after recovery)$/,
  })).toHaveCount(0);
  await expect(detail.getByRole('button')).toHaveCount(0);
  await expect(detail).toContainText('No funds were held or moved by this transfer.');
  await expect(detail).not.toContainText(/\bFT-[0-9A-Z]+-(?:OUT|IN)\b/);
}

for (const width of [320, 800, 1280]) {
  test(`Staff reads approved and pending transfer corrections without a posting at ${width}px`, async ({ page }) => {
    const origin = 'http://127.0.0.1:4311';
    const errors: string[] = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', request => {
      if (new URL(request.url()).origin !== origin || request.method() !== 'GET'
        || ['fetch', 'xhr'].includes(request.resourceType())) errors.push(request.url());
    });
    await page.setViewportSize({ width, height: 900 });
    await page.goto(origin + '/?float_transfers.correct=true');
    await page.getByRole('link', { name: 'Float transfers', exact: true }).click();
    const workbench = page.getByRole('region', { name: 'Float transfers', exact: true });
    const status = workbench.getByLabel('Transfer status');
    const example = workbench.getByLabel('Transfer workbench example');

    await expect(workbench.locator('summary')).toHaveCount(3);
    await status.selectOption({ label: 'Approved' });
    const approved = await openFirstCase(workbench);
    await expect(approved).toContainText('500.00 ETB');
    await expect(approved).toContainText(/insufficient available/i);
    await expectUnposted(approved);
    expect(await workbench.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
    expect((await new AxeBuilder({ page }).include('#staff-transfers').analyze()).violations).toEqual([]);

    await example.selectOption({ label: 'Earlier transfer history' });
    await status.selectOption({ label: 'Awaiting approval' });
    const pending = await openFirstCase(workbench);
    await expect(pending).toContainText('250.00 ETB');
    await expectUnposted(pending);
    await pending.locator('summary').press('Enter');
    await expect(pending).not.toHaveAttribute('open', '');
    await expect(pending.locator('summary')).toBeFocused();
    await example.selectOption({ label: 'Transfer permission removed' });
    await expect(workbench.locator('details, time')).toHaveCount(0);
    await expect(workbench).not.toContainText(/FT-01|ETB|STAFF-LOCAL/);
    await example.selectOption({ label: 'Tenant session changed' });
    await expect(workbench.locator('details, time')).toHaveCount(0);
    await example.selectOption({ label: 'Current transfer history' });
    await expect(workbench.locator('summary')).toHaveCount(3);
    expect(errors).toEqual([]);
  });
}

test('Terminal cases retain their status and reason without a ledger entry', async ({ page }) => {
  await page.goto('http://127.0.0.1:4311/');
  await page.getByRole('link', { name: 'Float transfers', exact: true }).click();
  const workbench = page.getByRole('region', { name: 'Float transfers', exact: true });
  const status = workbench.getByLabel('Transfer status');
  await status.selectOption({ label: 'Draft' });
  const draft = await openFirstCase(workbench);
  await expect(draft).toContainText('Draft');
  await expectUnposted(draft);
  const terminal = [
    ['Rejected', 'Correction rejected after staff review'],
    ['Withdrawn', 'Parent withdrew the draft'],
    ['Superseded', 'A changed preview required a new correction intent'],
  ];
  for (const [label, reason] of terminal) {
    await status.selectOption({ label });
    const detail = await openFirstCase(workbench);
    await expect(detail).toContainText(label);
    await expect(detail).toContainText(reason);
    await expectUnposted(detail);
  }
  await status.selectOption({ label: 'All statuses' });
  const before = await workbench.locator('summary').allTextContents();
  expect(before).toHaveLength(3);
  await workbench.getByRole('button', { name: 'Older transfer cases' }).click();
  expect(await workbench.locator('summary').allTextContents()).not.toEqual(before);
  await expect(workbench.getByRole('status', { name: '' }).filter({ hasText: 'Page 2 of' })).toBeFocused();
  await workbench.getByRole('button', { name: 'Newer transfer cases' }).click();
  await expect(workbench.locator('summary')).toHaveText(before);
});

test('Removing staff authority clears a mounted non-posted correction with expanded labels', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('http://127.0.0.1:4320/staff-transfers.html');
  const workbench = page.getByRole('region', { name: 'Float transfers Float transfers', exact: true });
  const status = workbench.getByRole('combobox', { name: 'Transfer status Transfer status' });
  await status.selectOption({ label: 'Awaiting approval Awaiting approval' });
  const detail = await openFirstCase(workbench);
  await expect(detail).toContainText('250.00 ETB');
  await expectUnposted(detail);
  expect(await workbench.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  await page.evaluate(() => window.dispatchEvent(new CustomEvent('staff-transfer-observation', { detail: 'denied' })));
  await expect(workbench.locator('details, time')).toHaveCount(0);
  await expect(workbench).not.toContainText(/FT-01|ETB|STAFF-LOCAL/);
});

test('Missing, saved and verified empty observations remain distinguishable', async ({ page }) => {
  await page.goto('http://127.0.0.1:4311/');
  const workbench = page.getByRole('region', { name: 'Float transfers', exact: true });
  const status = workbench.getByLabel('Transfer status');
  const example = workbench.getByLabel('Transfer workbench example');
  await example.selectOption({ label: 'Unposted history unavailable' });
  await status.selectOption({ label: 'All statuses' });
  await expect(workbench.locator('summary')).toHaveCount(3);
  await expect(workbench).toContainText('A verified unposted transfer history is unavailable.');
  await status.selectOption({ label: 'Approved' });
  await expect(workbench.locator('summary')).toHaveCount(0);
  await expect(workbench).not.toContainText('No transfer cases in this period.');
  await example.selectOption({ label: 'Saved transfer history' });
  await status.selectOption({ label: 'Approved' });
  await expect(workbench.getByText('Saved observation', { exact: true })).toBeVisible();
  await expect(workbench.locator('time[datetime="2026-09-20T09:15:00.000Z"],time[datetime="2026-09-20T09:15:00Z"]')).toBeVisible();
  await example.selectOption({ label: 'Verified empty history' });
  await status.selectOption({ label: 'All statuses' });
  await expect(workbench).toContainText('No transfer cases in this period.');
});
