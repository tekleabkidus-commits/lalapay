import {expect, test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';

for (const width of [390, 800, 1280]) {
  test(`checkout withdrawal waiting and processing stay bound to their own preview at ${width}px`, async ({page}, info) => {
    const errors: string[] = [], requests: string[] = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', request => {
      if (!['GET','HEAD'].includes(request.method()) || ['fetch','xhr'].includes(request.resourceType()) ||
        new URL(request.url()).origin !== 'http://127.0.0.1:4313') requests.push(request.url());
    });
    await page.setViewportSize({width, height: 900});
    await page.goto('http://127.0.0.1:4313/?status=FROZEN_FOR_REVIEW&cancellable=true&amount=99999.00');
    const chooser = page.getByRole('combobox', {name: 'Review session state'});
    const withdrawalTab = page.getByRole('button', {name: 'Withdrawal', exact: true});
    const depositTab = page.getByRole('button', {name: 'Deposit', exact: true});
    const withdrawal = page.getByRole('region', {name: 'Example withdrawal status'});
    const deposit = page.getByRole('region', {name: 'Example deposit status'});
    const refresh = page.getByRole('button', {name: 'Refresh preview status'});
    await expect(page.getByText('Choose a deposit or withdrawal example to explore its status with sample data.')).toBeVisible();
    const mark = page.locator('.checkout-wordmark svg[aria-hidden="true"]');
    await expect(mark).toBeVisible();
    expect(await mark.locator('path').evaluate(path => (path as SVGPathElement).getTotalLength())).toBeGreaterThan(40);
    await expect(withdrawalTab).toBeVisible();
    await expect(withdrawalTab).toBeDisabled();
    await expect(withdrawal).toHaveCount(0);
    await chooser.selectOption('confirmedDownward');
    await expect(deposit).toContainText('500.00 ETB');
    await withdrawalTab.focus();
    await page.keyboard.press('Space');
    await expect(chooser).toHaveValue('withdrawalFindingAgent');
    await expect(withdrawalTab).toHaveAttribute('aria-pressed', 'true');
    await expect(deposit).toHaveCount(0);
    await expect(withdrawal.getByRole('heading')).toHaveText('Finding an agent');
    await expect(withdrawal).toContainText('2 minutes');
    await expect(withdrawal.locator('time')).toHaveAttribute('datetime', '2026-09-10T11:02:00Z');
    await refresh.click();
    await expect(page.getByRole('status')).toContainText('Still finding an agent');
    await chooser.selectOption('withdrawalProcessing');
    await expect(withdrawal.getByRole('heading')).toHaveText('Your withdrawal is being processed');
    await expect(withdrawal).toContainText('4 minutes');
    await expect(withdrawal.locator('time')).toHaveAttribute('datetime', '2026-09-10T09:00:00Z');
    await withdrawalTab.click();
    await expect(chooser).toHaveValue('withdrawalProcessing');
    await expect(withdrawal).not.toContainText(/frozen|recovery|review|agent name|cancell|paid|credited|released|ETB|99999/iu);
    await expect(page.getByRole('button', {name: /cancel|pay out|release|approve/i})).toHaveCount(0);
    await expect(page.getByRole('button', {name: 'Continue', exact: true})).toBeDisabled();
    await expect(page.getByRole('status')).toBeEmpty();
    await chooser.focus(); await page.keyboard.press('Tab');
    await expect(refresh).toBeFocused();
    await page.keyboard.press('Enter'); await expect(page.getByRole('status')).toHaveText('Preview checked. Your withdrawal is being processed.');
    const geometry = await page.evaluate(() => {
      const guide = document.querySelector('.checkout-guide')!.getBoundingClientRect();
      const card = document.querySelector('.checkout-card')!.getBoundingClientRect();
      return {stacked: card.top >= guide.bottom, sideBySide: card.left > guide.right, overflow: document.documentElement.scrollWidth > innerWidth};
    });
    expect(geometry).toEqual({stacked: width === 390, sideBySide: width !== 390, overflow: false});
    expect(await undersizedTargets(page)).toEqual([]);
    const audit = await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
    expect(audit.violations.filter(v => ['critical','serious'].includes(v.impact ?? ''))).toEqual([]);
    await page.screenshot({path: info.outputPath('withdrawal-processing-'+width+'.png'), fullPage: true});
    await chooser.selectOption('offline');
    await expect(withdrawal.getByRole('heading')).toHaveText('Last known withdrawal status');
    await expect(withdrawal).toContainText('At the last check, your withdrawal was being processed.');
    await expect(withdrawal).toContainText('4 minutes');
    await refresh.click(); await expect(withdrawal.locator('time')).toHaveAttribute('datetime','2026-09-10T09:00:00Z');
    await expect(depositTab).toBeDisabled(); await expect(withdrawalTab).toBeDisabled();
    await depositTab.evaluate(button => (button as HTMLButtonElement).click());
    await expect(withdrawal).toContainText('At the last check');
    await chooser.selectOption('withdrawalProcessing');
    await depositTab.click(); await expect(withdrawal).toHaveCount(0);
    await expect(deposit.getByRole('heading')).toHaveText('Payment submitted');
    await chooser.selectOption('offline'); await expect(deposit.getByRole('heading')).toHaveText('Last known payment status');
    for (const boundary of ['revoked','expired','notfound','loading']) {
      await chooser.selectOption('withdrawalProcessing');
      await chooser.selectOption(boundary);
      await expect(withdrawal).toHaveCount(0); await expect(deposit).toHaveCount(0);
      await expect(page.locator('time')).toHaveCount(0);
      await expect(depositTab).toBeDisabled(); await expect(withdrawalTab).toBeDisabled();
      await withdrawalTab.evaluate(button => (button as HTMLButtonElement).click());
      await expect(chooser).toHaveValue(boundary);
      await chooser.selectOption('offline'); await expect(withdrawal).toHaveCount(0);
    }
    expect(await page.evaluate(() => [localStorage.length, sessionStorage.length])).toEqual([0,0]);
    expect({errors, requests}).toEqual({errors: [], requests: []});
  });
}

for (const width of [320, 390]) {
  test(`checkout withdrawal options fit the native control at ${width}px`, async ({page}) => {
    await page.setViewportSize({width, height: 844});
    await page.goto('http://127.0.0.1:4313/');
    const chooser = page.getByRole('combobox', {name: 'Review session state'});
    await chooser.selectOption('withdrawalFindingAgent');
    for (const label of ['Deposit', 'Withdrawal']) {
      const tab = page.getByRole('button', {name: label, exact: true});
      await tab.focus();
      await expect(tab).toBeFocused();
      const geometry = await tab.evaluate(button => {
        const range = document.createRange();
        range.selectNodeContents(button);
        const rects = [...range.getClientRects()];
        const bounds = button.getBoundingClientRect();
        return {lines: rects.length, fits: rects.every(rect => rect.left >= bounds.left && rect.right <= bounds.right),
          target: bounds.width >= 44 && bounds.height >= 44};
      });
      expect(geometry).toEqual({lines: 1, fits: true, target: true});
    }
    for (const label of ['Finding an agent', 'Withdrawal processing']) {
      await chooser.selectOption({label});
      const fits = await chooser.evaluate(select => {
        const control = select as HTMLSelectElement;
        const styles = getComputedStyle(control);
        const canvas = document.createElement('canvas').getContext('2d')!;
        canvas.font = styles.font;
        const textWidth = canvas.measureText(control.selectedOptions[0].text).width;
        // Keep room for the native dropdown arrow in addition to the computed padding.
        const availableWidth = control.clientWidth - parseFloat(styles.paddingLeft) - parseFloat(styles.paddingRight) - 24;
        return textWidth <= availableWidth;
      });
      expect(fits).toBe(true);
      await expect(page.getByRole('heading', {name: label === 'Finding an agent' ? label : 'Your withdrawal is being processed'})).toBeVisible();
    }
  });
}
