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

for (const width of [390, 800, 1280]) {
  test(`checkout renders the bound confirmed credit and clears it on session loss at ${width}px`, async ({page}) => {
    const calls: string[] = [];
    page.on('request', request => {
      if (!['GET', 'HEAD'].includes(request.method()) || ['fetch', 'xhr'].includes(request.resourceType())) calls.push(request.method());
    });
    await page.setViewportSize({width, height: 900});
    await page.goto('http://127.0.0.1:4313');
    const chooser = page.getByRole('combobox', {name: 'Review session state'});
    const status = page.getByRole('region', {name: 'Example deposit status'});
    const choices = [
      {scenario: 'confirmed', credited: '100.00 ETB', customized: false},
      {scenario: 'confirmedLess', credited: '80.00 ETB', customized: true},
      {scenario: 'confirmedMore', credited: '120.00 ETB', customized: true},
    ];
    for (const {scenario, credited, customized} of choices) {
      await expect(chooser.locator(`option[value="${scenario}"]`)).toHaveCount(1);
      await chooser.selectOption(scenario);
      await expect(status.getByRole('heading')).toHaveText('Payment confirmed');
      await expect(status.getByText('Credited amount', {exact:true}).locator('xpath=following-sibling::dd[1]')).toHaveText(credited);
      await expect(status.getByText('Requested amount', {exact:true})).toHaveCount(customized ? 1 : 0);
      await expect(status.getByText('Bank transfer. The credited amount reflects the payment received.')).toHaveCount(customized ? 1 : 0);
      if (customized) await expect(status.getByText('Requested amount', {exact:true}).locator('xpath=following-sibling::dd[1]')).toHaveText('100.00 ETB');
      await expect(status).not.toContainText('agent is confirming');
      await expect(page.getByRole('button', {name:'Continue', exact:true})).toBeDisabled();
      const observed = await status.locator('time').getAttribute('datetime');
      await chooser.selectOption('offline');
      await expect(status.getByRole('heading')).toHaveText('Last known payment status');
      await expect(status.getByText('At the last check, your deposit was confirmed.')).toBeVisible();
      await page.getByRole('button', {name:'Refresh preview status'}).click();
      await expect(status.locator('time')).toHaveAttribute('datetime', observed!);
      await expect(status).toContainText(credited);
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    }
    for (const boundary of ['revoked', 'expired', 'notfound', 'loading']) {
      await chooser.selectOption('confirmedLess');
      await chooser.selectOption(boundary);
      await chooser.selectOption('offline');
      await expect(status).toHaveCount(0);
      await expect(page.getByText('80.00 ETB', {exact:true})).toHaveCount(0);
    }
    await chooser.selectOption('confirmedMore');
    await page.reload();
    await expect(chooser).toHaveValue('loading');
    await expect(status).toHaveCount(0);
    expect(await page.evaluate(() => [localStorage.length, sessionStorage.length])).toEqual([0, 0]);
    expect(calls).toEqual([]);
  });
}

for (const width of [390, 800, 1280]) {
  test(`checkout shows only the supplied player outcome and clears it after expiry at ${width}px`, async ({page}) => {
    const activity: string[] = [];
    page.on('request', request => {
      if (['fetch', 'xhr'].includes(request.resourceType()) || !['GET', 'HEAD'].includes(request.method())) activity.push(request.method());
    });
    await page.setViewportSize({width, height: 900});
    await page.goto('http://127.0.0.1:4313');
    const chooser = page.getByRole('combobox', {name:'Review session state'});
    const deposit = page.getByRole('region', {name:'Example deposit status'});
    const withdrawal = page.getByRole('region', {name:'Example withdrawal status'});

    await expect(chooser.locator('option[value="paymentNotFound"]')).toHaveCount(1);
    await chooser.selectOption('paymentNotFound');
    await expect(deposit.getByRole('heading')).toHaveText('Payment not found');
    await expect(deposit).toContainText('DEP-EXAMPLE-001');
    await expect(deposit).toContainText('contact support');
    await chooser.selectOption('paymentExpired');
    await expect(deposit.getByRole('heading')).toHaveText('The payment window has expired');
    await expect(deposit).toContainText('If you already paid');
    await chooser.selectOption('expired');
    await expect(deposit).toHaveCount(0);
    await expect(page.getByText('This checkout session has ended')).toBeVisible();
    await chooser.selectOption('noAgent');
    await expect(deposit.getByRole('heading')).toHaveText('No agents available right now');

    for (const [scenario, title] of [
      ['withdrawalWaiting','Finding an agent'], ['withdrawalProcessing','Your withdrawal is being processed'],
      ['withdrawalCancelPending','Cancellation in progress'], ['withdrawalStartFailed','Your withdrawal could not start'],
      ['withdrawalPaid','Your withdrawal was paid'], ['withdrawalCancelledByPlayer','You cancelled this withdrawal'],
      ['withdrawalCancelledByProvider','The site cancelled this withdrawal'],
      ['withdrawalDestinationIssue','The payout details could not be used'], ['withdrawalCancelled','Your withdrawal could not be completed'],
    ]) {
      await chooser.selectOption(scenario);
      await expect(withdrawal.getByRole('heading')).toHaveText(title);
      await expect(deposit).toHaveCount(0);
      await expect(withdrawal.getByText('Your held funds have been returned.')).toHaveCount(
        ['withdrawalCancelledByPlayer','withdrawalCancelledByProvider','withdrawalDestinationIssue','withdrawalCancelled'].includes(scenario) ? 1 : 0
      );
      await expect(withdrawal.getByText('•••• 4321')).toHaveCount(scenario === 'withdrawalPaid' ? 1 : 0);
      await expect(withdrawal.getByText(/Time waiting at the last observation:/)).toHaveCount(
        ['withdrawalWaiting','withdrawalProcessing'].includes(scenario) ? 1 : 0
      );
      await expect(withdrawal).not.toContainText(/agent identity|frozen|investigation|recovery.pending/i);
      await expect(page.getByRole('button',{name:/cancel withdrawal/i})).toHaveCount(0);
      await chooser.selectOption('offline');
      await expect(withdrawal.getByRole('heading')).toHaveText('Last known payment status');
      await expect(withdrawal).toContainText(title);
      await expect(page.getByRole('button',{name:'Continue',exact:true})).toBeDisabled();
    }
    await chooser.selectOption('revoked');
    await chooser.selectOption('offline');
    await expect(withdrawal).toHaveCount(0);
    await chooser.selectOption('providerUnavailable');
    await expect(page.getByText('Payment service temporarily unavailable')).toBeVisible();
    await chooser.selectOption('checkoutError');
    await expect(page.getByText('CHECKOUT-EXAMPLE-001')).toBeVisible();
    await chooser.selectOption('notfound');
    await expect(page.getByText('CHECKOUT-EXAMPLE-001')).toHaveCount(0);
    expect(activity).toEqual([]);
    expect(await page.evaluate(() => [localStorage.length, sessionStorage.length])).toEqual([0, 0]);
  });
}

test('checkout renders the session copy pack for both projected cancellation categories', async ({page}) => {
  await page.goto('http://127.0.0.1:4320/?appcopy=iframe-checkout&cancellation-copy');
  const chooser = page.getByRole('combobox', {name:'Review session state'});
  const status = page.getByRole('region', {name:'Example withdrawal status'});
  await chooser.selectOption('withdrawalCancelledByPlayer');
  await expect(status.getByRole('heading')).toHaveText('Player cancellation from the session pack');
  await chooser.selectOption('withdrawalCancelledByProvider');
  await expect(status.getByRole('heading')).toHaveText('Provider cancellation from the session pack');
  await chooser.selectOption('offline');
  await expect(status).toContainText('Provider cancellation from the session pack');
});
