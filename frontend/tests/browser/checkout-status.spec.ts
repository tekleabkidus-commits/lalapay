import {expect, test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';

for (const width of [390, 800, 1280]) {
  test(`checkout submitted deposit status survives only a same-session outage at ${width}px`, async ({page}) => {
    const writes: string[] = [];
    const errors: string[] = [];
    const reads: string[] = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', request => {
      if (!['GET', 'HEAD'].includes(request.method())) writes.push(request.method());
      if (['fetch', 'xhr'].includes(request.resourceType())) reads.push(request.url());
    });
    await page.setViewportSize({width, height: 900});
    await page.goto('http://127.0.0.1:4313');
    const chooser = page.getByRole('combobox', {name: 'Review session state'});
    const observation = page.getByRole('region', {name: 'Example deposit status'});
    const refresh = page.getByRole('button', {name: 'Refresh preview status'});
    const proceed = page.getByRole('button', {name: 'Continue', exact: true});
    await chooser.selectOption('offline');
    await expect(observation).toHaveCount(0);
    await expect(proceed).toBeDisabled();
    await chooser.selectOption('submitted');
    await expect(observation.getByRole('heading')).toHaveText('Payment submitted');
    await expect(observation.getByText('The agent is confirming your payment.')).toBeVisible();
    await expect(observation.getByText('Time waiting at the last observation: 2 minutes.')).toBeVisible();
    await expect(observation.locator('time').last()).toHaveAttribute('datetime', '2026-09-10T10:02:00Z');
    await expect(proceed).toBeDisabled();
    await chooser.focus();
    await page.keyboard.press('Tab');
    await expect(refresh).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page.getByRole('status')).toHaveText('Preview checked. The payment is awaiting confirmation.');
    await chooser.selectOption('offline');
    await expect(observation.getByRole('heading')).toHaveText('Last known payment status');
    await expect(observation.getByText('At the last check, the agent was confirming your payment.')).toBeVisible();
    await refresh.click();
    await expect(page.getByRole('status')).toHaveText('The status could not be refreshed. Reconnect to check again.');
    await expect(observation.locator('time').last()).toHaveAttribute('datetime', '2026-09-10T10:02:00Z');
    expect(await undersizedTargets(page)).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    const audit = await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
    expect(audit.violations.filter(issue => ['critical', 'serious'].includes(issue.impact ?? ''))).toEqual([]);
    for (const boundary of ['revoked', 'expired', 'notfound', 'loading']) {
      await chooser.selectOption('submitted');
      await chooser.selectOption(boundary);
      await expect(observation).toHaveCount(0);
      await expect(page.locator('time')).toHaveCount(0);
      await expect(refresh).toHaveCount(0);
      await expect(proceed).toBeDisabled();
      await chooser.selectOption('offline');
      await expect(observation).toHaveCount(0);
      await expect(page.getByRole('status')).toBeEmpty();
    }
    await chooser.selectOption('submitted');
    await page.reload();
    await expect(chooser).toHaveValue('loading');
    await chooser.selectOption('offline');
    await expect(observation).toHaveCount(0);
    expect(await page.evaluate(() => [localStorage.length, sessionStorage.length])).toEqual([0, 0]);
    expect(reads).toEqual([]);
    expect(writes).toEqual([]);
    expect(errors).toEqual([]);
  });
}
