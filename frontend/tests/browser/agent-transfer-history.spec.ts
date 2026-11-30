import { expect, test } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const width of [320, 800, 1280]) {
  test(`Agent reads both sides of their own transfer history at ${width}px`, async ({ page }) => {
    const writes: string[] = [];
    const errors: string[] = [];
    page.on('request', request => {
      if (!['GET', 'HEAD'].includes(request.method())) writes.push(request.method());
    });
    page.on('pageerror', error => errors.push(error.message));
    page.on('console', message => {
      const optionalIcon = message.location().url === 'http://127.0.0.1:4310/favicon.ico'
        && message.text().includes('404 (Not Found)');
      if (message.type() === 'error' && !optionalIcon) errors.push(message.text());
    });

    await page.setViewportSize({ width, height: 900 });
    await page.goto('http://127.0.0.1:4310/');
    const title = 'Float transfer history';
    const nav = page.getByRole('link', { name: title, exact: true });
    await nav.focus();
    await page.keyboard.press('Enter');
    const history = page.getByRole('region', { name: title, exact: true });
    await expect(history).toBeInViewport();
    await expect(history).toContainText('Outgoing');
    await expect(history).toContainText('•••• 0042');
    await expect(history).toContainText('New transfers are disabled. Your posted receipts remain available.');
    await expect(history).toContainText('Recipient recovery was evaluated.');
    await expect(history.locator('article time')).toHaveAttribute('datetime', '2026-09-19T10:00:00Z');
    await expect(history).toContainText('−250.00 ETB');
    await expect(history).toContainText('12,275.75 ETB');
    await expect(history).not.toContainText(/125\.00 ETB|12,525\.75 ETB|FT-LOCAL-LEDGER/);
    const older = history.getByRole('button', { name: 'Older transfers', exact: true });
    const newer = history.getByRole('button', { name: 'Newer transfers', exact: true });
    await older.focus();
    await page.keyboard.press('Enter');
    await expect(history).toContainText('Incoming');
    await expect(history).toContainText('•••• 0087');
    await expect(history.locator('article time')).toHaveAttribute('datetime', '2026-09-19T09:00:00Z');
    await expect(history).toContainText('+500.00 ETB');
    await expect(history).toContainText('12,650.75 ETB');
    await expect(history).toContainText('125.00 ETB');
    await expect(history).toContainText('12,525.75 ETB');
    await expect(older).toBeDisabled();
    expect(await history.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
    expect((await new AxeBuilder({ page }).include('#transfer-history').analyze()).violations).toEqual([]);
    await newer.click();
    await expect(history).toContainText('Outgoing');
    await expect(history).not.toContainText(/125\.00 ETB|12,525\.75 ETB/);

    const account = page.getByLabel('Float account example');
    await older.click();
    await account.selectOption('revoked');
    await expect(history).not.toContainText(/ETB|FT-/);
    await expect(nav).toHaveCount(0);
    await account.selectOption('current');
    await expect(history).toContainText('Outgoing');
    await account.selectOption('stale');
    await expect(history.getByText('Stale', { exact: true })).toBeVisible();
    await expect(history.locator('time[datetime="2026-09-19T10:15:00Z"]')).toBeVisible();
    await account.selectOption('manual');
    await expect(history).toContainText('A verified transfer history is unavailable.');
    await account.selectOption('zero');
    await expect(history).toContainText('No posted transfers in this period.');
    await expect(history).not.toContainText(/ETB|FT-/);
    await expect(page.getByRole('region', { name: 'Posted ledger', exact: true })).toHaveCount(1);
    expect(errors).toEqual([]);
    expect(writes).toEqual([]);
  });
}

test('Expanded transfer copy preserves exact amounts and paging on a narrow screen', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal&expanded');
  const history = page.getByRole('region', { name: 'Float transfer history Float transfer history' });
  const older = history.getByRole('button', { name: 'Older transfers Older transfers' });
  await older.focus();
  await page.keyboard.press('Space');
  await expect(history.getByText('Recovered from your account Recovered from your account')).toBeVisible();
  await expect(history.getByText('125.00 ETB', { exact: true })).toBeVisible();
  expect(await history.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  for (const button of await history.getByRole('button').all()) {
    const box = await button.boundingBox();
    expect(box?.width).toBeGreaterThanOrEqual(44);
    expect(box?.height).toBeGreaterThanOrEqual(44);
  }
});

test('A missing continuation keeps the verified receipt reachable', async ({ page }) => {
  await page.goto('http://127.0.0.1:4310/');
  await page.getByRole('link', { name: 'Float transfer history', exact: true }).click();
  const history = page.getByRole('region', { name: 'Float transfer history', exact: true });
  const newer = history.getByRole('button', { name: 'Newer transfers' });
  const older = history.getByRole('button', { name: 'Older transfers' });
  await page.getByLabel('Float account example').selectOption('replacement');
  await expect(history).toContainText('Outgoing');
  await older.click();
  await expect(history).toContainText('This transfer history page is unavailable.');
  await expect(history.locator('article')).toHaveCount(0);
  await expect(older).toBeDisabled();
  await newer.click();
  await expect(history).toContainText('Outgoing');
  await expect(history).toContainText('−250.00 ETB');
  await expect(history.getByText('No posted transfers in this period.')).toHaveCount(0);
});
