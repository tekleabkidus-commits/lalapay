import {expect, test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';

for (const width of [390, 800, 1280]) {
  test(`checkout receipt distinguishes pending confirmation, observed credit and ended access at ${width}px`, async ({page}) => {
    const errors: string[] = [], writes: string[] = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', request => { if (!['GET', 'HEAD'].includes(request.method())) writes.push(request.method()); });
    await page.setViewportSize({width, height: 900});
    await page.goto('http://127.0.0.1:4313');
    const chooser = page.getByRole('combobox', {name: 'Review session state'});
    const observation = page.getByRole('region', {name: 'Example deposit status'});
    const refresh = page.getByRole('button', {name: 'Refresh preview status'});
    const proceed = page.getByRole('button', {name: 'Continue', exact: true});
    await expect(chooser.getByRole('option', {name: 'Payment being confirmed (preview)'})).toBeAttached();
    for (const [scenario, credited] of [['confirmedExact', '1,000.00 ETB'], ['confirmedDownward', '500.00 ETB'], ['confirmedUpward', '1,500.00 ETB']]) {
      await chooser.selectOption(scenario);
      await expect(observation.getByRole('heading')).toHaveText('Payment confirmed');
      await expect(observation.locator('dt')).toHaveText(['Requested amount', 'Credited amount']);
      await expect(observation.locator('dd')).toHaveText(['1,000.00 ETB', credited]);
      await expect(observation.getByText('Payment method: Example bank transfer')).toBeVisible();
      await chooser.focus();
      await page.keyboard.press('Tab');
      await expect(refresh).toBeFocused();
      await page.keyboard.press('Enter');
      await expect(page.getByRole('status')).toHaveText('Preview checked. Your payment was confirmed.');
      await expect(proceed).toBeDisabled();
      await chooser.selectOption('offline');
      await expect(observation.getByRole('heading')).toHaveText('Last known payment status');
      await expect(observation.locator('dd')).toHaveText(['1,000.00 ETB', credited]);
      await expect(observation.getByText('At the last check, your payment was confirmed.')).toBeVisible();
      await expect(observation.locator('time')).toHaveAttribute('datetime', '2026-09-10T10:05:00Z');
      await chooser.selectOption('confirming');
      await expect(observation.getByRole('heading')).toHaveText('Confirming your payment');
      await expect(observation).not.toContainText(/credited amount|ETB|recovery|provider|agent is confirming/i);
      await refresh.click();
      await expect(page.getByRole('status')).toHaveText('Preview checked. Your payment is still being confirmed.');
      await chooser.selectOption('offline');
      await expect(observation.getByText('At the last check, your payment was still being confirmed.')).toBeVisible();
      await expect(observation.locator('dd')).toHaveCount(0);
    }
    await chooser.selectOption('missingObservation');
    await expect(observation.getByRole('heading')).toHaveText('Deposit status unavailable');
    await expect(observation.locator('time,dd')).toHaveCount(0);
    await refresh.click();
    await expect(page.getByRole('status')).toHaveText('Deposit status unavailable');
    await chooser.selectOption('offline');
    await expect(observation.getByRole('heading')).toHaveText('Deposit status unavailable');
    await expect(observation).not.toContainText(/confirmed|credited|ETB|bank transfer/i);
    await chooser.selectOption('missingReceipt');
    await expect(observation.getByRole('heading')).toHaveText('Receipt unavailable');
    await expect(observation).not.toContainText(/confirmed|credited|ETB|bank transfer/i);
    await refresh.click();
    await expect(page.getByRole('status')).toHaveText('Receipt amounts are unavailable.');
    await chooser.selectOption('offline');
    await expect(observation).not.toContainText(/confirmed|credited|ETB|bank transfer/i);
    await chooser.selectOption('confirmedUpward');
    expect(await undersizedTargets(page)).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    const audit = await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
    expect(audit.violations.filter(x => ['critical', 'serious'].includes(x.impact ?? ''))).toEqual([]);
    for (const boundary of ['expired', 'revoked', 'notfound', 'loading']) {
      await chooser.selectOption('confirmedUpward');
      await chooser.selectOption(boundary);
      await expect(observation).toHaveCount(0);
      await chooser.selectOption('offline');
      await expect(observation).toHaveCount(0);
      await expect(page.getByRole('status')).toBeEmpty();
    }
    expect(await page.evaluate(() => [localStorage.length, sessionStorage.length])).toEqual([0, 0]);
    expect(writes).toEqual([]);
    expect(errors).toEqual([]);
  });
}
