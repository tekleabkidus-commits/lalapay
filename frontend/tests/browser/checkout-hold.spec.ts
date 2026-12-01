import {test, expect} from '@playwright/test';

for (const width of [320, 390, 1280]) {
  test(`balance hold remains unresolved until a definitive outcome at ${width}px`, async ({page}) => {
    const requests: string[] = [];
    page.on('request', req => {
      if (req.method() !== 'GET' || ['fetch','xhr'].includes(req.resourceType())) requests.push(req.url());
    });
    await page.setViewportSize({width,height:850});
    await page.emulateMedia({reducedMotion:'reduce'});
    await page.goto('http://127.0.0.1:4313/');
    const state = page.getByRole('combobox',{name:'Review session state'});
    await state.selectOption('withdrawalDestination');
    const sample = page.getByRole('combobox',{name:'Sample destination'});
    await sample.selectOption('wallet');
    await page.getByRole('button',{name:'Review details'}).click();
    await page.getByRole('checkbox').check();
    await page.getByRole('button',{name:'Confirm sample review'}).click();
    await page.getByRole('button',{name:'View sample balance check'}).click();
    const pending = page.getByRole('heading',{name:'Checking your balance hold'});
    await expect(pending).toBeFocused();
    await expect(page.locator('.hold-spinner')).toHaveCSS('animation-name','none');
    const retry = page.getByRole('button',{name:'Start a new sample withdrawal'});
    await expect(retry).toHaveCount(0);
    await page.getByRole('button',{name:'Refresh preview'}).click();
    await expect(pending).toBeVisible();
    await state.selectOption('offline');
    await expect(page.getByRole('main')).toContainText('At the last check, the balance hold was still pending.');
    await expect(page.locator('.hold-spinner')).toHaveCount(0);
    for (const [option, guidance] of [
      ['withdrawalHoldProvider','The provider could not place the hold'],
      ['withdrawalHoldBalance','Check your available balance'],
    ]) {
      await state.selectOption(option);
      await expect(page.getByRole('heading',{name:'The balance hold failed'})).toBeVisible();
      await expect(page.getByRole('main')).toContainText(guidance);
      await expect(page.getByRole('main')).not.toContainText(/funds (?:were )?returned|payment was sent/i);
      await retry.click();
      await expect(page.getByRole('heading',{name:'Choose a sample destination'})).toBeFocused();
      await expect(sample).toHaveValue('');
    }
    await state.selectOption('withdrawalHoldBalance');
    await state.selectOption('offline');
    await expect(retry).toHaveCount(0);
    await state.selectOption('revoked');
    await expect(page.getByRole('main')).not.toContainText('Check your available balance');
    expect(requests).toEqual([]);
  });
}
