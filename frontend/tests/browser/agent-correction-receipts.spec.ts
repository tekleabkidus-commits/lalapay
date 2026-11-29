import { expect, test } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const original = 'FT-01K5J6PE000000000000000002';
const correction = 'FT-01K5J6PE000000000000000003';

for (const width of [320, 800, 1280]) {
  test(`Agent follows a posted full correction on their own account at ${width}px`, async ({ page }) => {
    const origin = 'http://127.0.0.1:4310';
    const unexpected: string[] = [];
    page.on('pageerror', error => unexpected.push(error.message));
    page.on('request', request => {
      if (new URL(request.url()).origin !== origin || request.method() !== 'GET'
        || ['fetch','xhr'].includes(request.resourceType())) unexpected.push(request.url());
    });
    await page.setViewportSize({ width, height: 900 });
    await page.goto(origin + '/');
    await page.getByRole('link', { name: 'Float transfer history', exact: true }).click();
    const history = page.getByRole('region', { name: 'Float transfer history', exact: true });
    const observation = history.getByLabel('Transfer history observation');
    const receipt = history.locator('article');
    const viewOriginal = history.getByRole('button', { name: 'View original transfer', exact: true });
    const viewCorrection = history.getByRole('button', { name: 'View posted correction', exact: true });

    await expect(receipt).toContainText(original);
    await expect(receipt).toContainText('−250.00 ETB');
    await expect(receipt).not.toContainText(correction);
    await expect(viewCorrection).toHaveCount(0);

    await observation.selectOption({ label: 'September 20 history' });
    await expect(receipt).toContainText(correction);
    await expect(receipt).toContainText('+250.00 ETB');
    await expect(receipt).toContainText('12,525.75 ETB');
    await expect(receipt).toContainText('•••• 0042');
    await expect(receipt).not.toContainText(/650\.00 ETB|350\.00 ETB|STAFF-LOCAL|FINANCE-1[24]/);
    expect(await history.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
    expect((await new AxeBuilder({ page }).include('#transfer-history').analyze()).violations).toEqual([]);

    await viewOriginal.focus();
    await page.keyboard.press('Enter');
    await expect(receipt.getByRole('heading', { name: new RegExp(original) })).toBeFocused();
    await expect(receipt).toContainText('−250.00 ETB');
    await expect(receipt).toContainText('12,275.75 ETB');
    await expect(receipt).not.toContainText(/(?:^|[^\d])50\.00 ETB|600\.00 ETB|650\.00 ETB/);
    await viewCorrection.focus();
    await page.keyboard.press('Space');
    await expect(receipt.getByRole('heading', { name: new RegExp(correction) })).toBeFocused();
    await expect(receipt).toContainText('+250.00 ETB');
    await page.getByLabel('Float account example').selectOption('revoked');
    await expect(history.locator('article, time, select')).toHaveCount(0);
    await expect(history).not.toContainText(/FT-01|ETB|0042/);
    expect(unexpected).toEqual([]);
  });
}

test('An unavailable original cannot be opened or identified from the correction', async ({ page }) => {
  await page.goto('http://127.0.0.1:4310/');
  const history = page.getByRole('region', { name: 'Float transfer history', exact: true });
  const observation = history.getByLabel('Transfer history observation');
  await observation.selectOption({ label: 'September 20 history with an unavailable linked receipt' });
  await expect(history.locator('article')).toContainText(correction);
  await expect(history.locator('article')).toContainText('+250.00 ETB');
  await expect(history).toContainText('The linked receipt is unavailable in this observation.');
  await expect(history).not.toContainText(original);
  await expect(history.getByRole('button', { name: /View original transfer|View posted correction/ })).toHaveCount(0);
  await observation.selectOption({ label: 'September 19 history' });
  await expect(history.locator('article')).toContainText(original);
  await expect(history).not.toContainText(correction);
});

test('A mounted Agent receipt rechecks the account and observation behind its link', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('http://127.0.0.1:4320/agent-transfer-corrections.html');
  const history = page.getByRole('region', { name: 'Float transfer history Float transfer history' });
  const send = (name: string) => page.evaluate(value => {
    window.dispatchEvent(new CustomEvent('agent-transfer-observation', { detail: value }));
  }, name);
  const viewOriginal = history.getByRole('button', { name: 'View original transfer View original transfer' });
  await expect(history).toContainText(original);
  await expect(history).not.toContainText(correction);
  await send('later');
  await viewOriginal.focus();
  await page.keyboard.press('Enter');
  await expect(history.locator('article h3')).toBeFocused();
  await expect(history.locator('article')).toContainText(original);
  expect(await history.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  await send('revoked');
  await expect(history.locator('article,time,button')).toHaveCount(0);
  await expect(history).not.toContainText(/FT-01|ETB|0042/);
  await send('foreignLink');
  await expect(history.getByRole('button', { name: /View original transfer|View posted correction/ })).toHaveCount(0);
  await expect(history.locator('article')).not.toContainText(original);
});

test('Repeated navigation focuses the linked receipt even on the same page', async ({ page }) => {
  await page.goto('http://127.0.0.1:4320/agent-transfer-corrections.html');
  const history = page.getByRole('region', { name: 'Float transfer history Float transfer history' });
  await expect(history).toContainText(original);
  await page.evaluate(() => window.dispatchEvent(new CustomEvent('agent-transfer-observation', { detail: 'samePage' })));
  const link = history.getByRole('button', { name: 'View original transfer View original transfer' });
  for (let activation = 0; activation < 2; activation++) {
    await link.focus();
    await link.press('Enter');
    await expect(history.getByRole('heading', { name: new RegExp(original) })).toBeFocused();
  }
});
