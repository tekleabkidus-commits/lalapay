import {expect, test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';

for (const width of [320, 390, 1280]) {
  test(`checkout destination correction confirms exactly the reviewed sample at ${width}px`, async ({page}) => {
    const errors: string[] = [], writes: string[] = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', req => {
      if (!['GET','HEAD'].includes(req.method()) || ['fetch','xhr'].includes(req.resourceType()) ||
        new URL(req.url()).origin !== 'http://127.0.0.1:4313') writes.push(req.url());
    });
    await page.setViewportSize({width, height: 844});
    await page.goto('http://127.0.0.1:4313/?destination=untrusted-query&acknowledged=true');
    const states = page.getByRole('combobox', {name: 'Review session state'});
    const section = page.getByRole('region', {name: 'Withdrawal destination preview'});
    const sample = section.getByRole('combobox', {name: 'Sample destination'});
    const details = section.getByRole('button', {name: 'Review details'});
    const check = section.getByRole('checkbox', {name: 'I checked these sample details.'});
    const confirm = section.getByRole('button', {name: 'Confirm sample review'});
    await states.selectOption('withdrawalDestination');
    await expect(page.getByRole('button', {name: 'Withdrawal', exact: true})).toHaveAttribute('aria-pressed', 'true');
    await expect(sample).toHaveValue(''); await expect(details).toBeDisabled();
    await sample.selectOption('bank'); await details.click();
    await expect(section.getByRole('heading', {name:'Review your destination'})).toBeFocused();
    await expect(section).toContainText('Bank example'); await expect(section).toContainText('Sample Holder Alpha');
    await expect(section).toContainText('DEMO-BANK-ALPHA'); await expect(section).toContainText('Wrong details will cancel the withdrawal.');
    await expect(check).not.toBeChecked(); await expect(confirm).toBeDisabled();
    await check.focus(); await page.keyboard.press('Space'); await expect(confirm).toBeEnabled();
    await section.getByRole('button', {name:'Change destination'}).click(); await expect(details).toBeEnabled();
    await details.click(); await expect(check).not.toBeChecked(); await expect(confirm).toBeDisabled();
    await section.getByRole('button', {name:'Change destination'}).click();
    await sample.selectOption('wallet'); await details.click();
    await expect(check).not.toBeChecked(); await expect(section).not.toContainText(/ALPHA|untrusted-query/);
    await expect(section).toContainText('Wallet example'); await expect(section).toContainText('Sample Holder Bravo');
    await expect(section).toContainText('DEMO-WALLET-BRAVO'); await expect(confirm).toBeDisabled();
    expect(await undersizedTargets(page)).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    const audit = await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
    expect(audit.violations.filter(v => v.impact === 'serious' || v.impact === 'critical')).toEqual([]);
    await check.check(); await confirm.click();
    await expect(section.getByRole('heading', {name:'Sample review complete'})).toBeFocused();
    await expect(section).toContainText('No withdrawal was created.');
    await expect(section).toContainText('BRAVO'); await expect(section).not.toContainText(/DEMO-|Sample Holder|ALPHA/);
    await expect(check).toHaveCount(0); await expect(confirm).toHaveCount(0);
    await states.selectOption('offline'); await expect(section).toHaveCount(0);
    await expect(page.getByRole('main')).not.toContainText(/ALPHA|BRAVO|DEMO-|Sample Holder/);
    await states.selectOption('withdrawalDestination'); await expect(sample).toHaveValue('');
    await sample.selectOption('bank'); await details.click(); await check.check();
    await page.getByRole('button', {name:'Deposit', exact:true}).click();
    await expect(section).toHaveCount(0); await expect(page.getByRole('heading',{name:'Payment submitted'})).toBeVisible();
    await states.selectOption('withdrawalDestination'); await expect(sample).toHaveValue('');
    for (const state of ['expired','revoked','notfound']) {
      await sample.selectOption('wallet'); await details.click(); await check.check();
      await states.selectOption(state); await expect(section).toHaveCount(0);
      await states.selectOption('withdrawalDestination'); await expect(sample).toHaveValue('');
    }
    await sample.selectOption('wallet'); await details.click(); await check.check();
    await page.reload(); await expect(states).toHaveValue('loading'); await expect(section).toHaveCount(0);
    expect(await page.evaluate(() => [localStorage.length,sessionStorage.length])).toEqual([0,0]);
    expect(errors).toEqual([]); expect(writes).toEqual([]);
  });
}
