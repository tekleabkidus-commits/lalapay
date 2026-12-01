import AxeBuilder from '@axe-core/playwright';
import {expect, test} from '@playwright/test';

for (const width of [320, 1280]) {
  test(`staff can review tenant settings and return to the workbench at ${width}px`, async ({page}) => {
    await page.setViewportSize({width, height: 850});
    await page.goto('http://127.0.0.1:4311/#review');
    await page.getByRole('link', {name: 'Tenant administration'}).focus();
    await page.keyboard.press('Enter');
    await expect(page.getByRole('heading', {name: 'Tenant administration', level: 1})).toBeFocused();
    await expect(page).toHaveTitle('Tenant administration · Tenant backoffice');
    await expect(page.getByRole('tab', {name: 'Tenant settings'})).toHaveAttribute('aria-selected', 'true');
    const table = page.getByRole('table', {name: 'Effective financial settings versions'});
    await expect(table.getByRole('row')).toHaveCount(3);
    await expect(table.getByRole('row').last()).toContainText('Africa/Nairobi');
    await expect(page.getByRole('main')).toContainText('Highland Pay');
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
    expect((await new AxeBuilder({page}).analyze()).violations).toEqual([]);
    await page.locator('.skip-link').focus();
    await page.keyboard.press('Enter');
    await expect(page.getByRole('main')).toBeFocused();
    await expect(page).toHaveURL(/#tenant-administration$/);
    await page.goBack();
    await expect(page.locator('#review')).toBeFocused();
  });
}

test('revoking settings permissions clears restricted fields from the mounted page', async ({page}) => {
  await page.goto('http://127.0.0.1:4320/tenant-administration.html#tenant-administration');
  const change = (detail: Record<string, unknown> | null) => page.evaluate(value => {
    window.dispatchEvent(new CustomEvent('tenant-admin-observation', {detail: value}));
  }, detail);
  const main = page.getByRole('main');
  await expect(main).toContainText('Africa/Nairobi');
  await change({grants: ['settings.financial.view']});
  await expect(main).not.toContainText(/Nairobi|Highland Pay|Staff · 024/);
  await expect(main).toContainText('Africa/Addis_Ababa');
  await change({grants: ['settings.branding.view']});
  await expect(main).not.toContainText(/Africa\/Addis_Ababa|900 seconds/);
  await expect(main).toContainText('Highland Pay');
  for (const patch of [{tenant: 'different'}, {staff: 'different'}, {session: 'different'}, {revision: 5},
    {current: false}, {realm: 'saas'}, {realm: 'agent'}, null]) {
    await change(patch);
    await expect(main).not.toContainText(/Nairobi|Addis_Ababa|Highland Pay/);
  }
  await expect(page.getByRole('link', {name: 'Tenant administration'})).toHaveCount(0);
  await expect(main.getByRole('status')).toHaveText('Tenant administration access unavailable.');
});

test('each administration section follows its own access and keyboard focus after revocation', async ({page}) => {
  await page.setViewportSize({width: 320, height: 850});
  await page.goto('http://127.0.0.1:4320/tenant-administration.html?expanded#tenant-administration');
  const tab = (label: string) => page.getByRole('tab', {name: label + ' ' + label, exact: true});
  const replace = (grants: string[]) => page.evaluate(value => {
    window.dispatchEvent(new CustomEvent('tenant-admin-observation', {detail: {grants: value}}));
  }, grants);
  await tab('Tenant settings').focus();
  await page.keyboard.press('ArrowRight');
  await expect(tab('Operational controls')).toBeFocused();
  await expect(page.getByRole('tabpanel')).toContainText('EC-DEMO-01');
  await page.keyboard.press('End');
  await expect(tab('Staff access')).toBeFocused();
  await expect(page.getByRole('tabpanel')).toContainText('Staff directory');
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
  await replace(['settings.branding.view']);
  await expect(tab('Tenant settings')).toBeFocused();
  await expect(page.getByRole('main')).not.toContainText(/Staff directory|EC-DEMO-01/);
  await replace([]);
  await expect(page.getByRole('heading', {level: 1})).toBeFocused();
  await expect(page.getByRole('tab')).toHaveCount(0);
});

test('an explicit tenant viewer cannot navigate into default Agent, financial or review fixtures', async ({page}) => {
  const harness = 'http://127.0.0.1:4320/tenant-administration.html';
  await page.goto(harness + '#tenant-administration');
  const nav = page.getByRole('navigation');
  const main = page.getByRole('main');
  for (const patch of [null, {realm: 'saas'}, {tenant: 'foreign'}, {current: false}, {grants: ['settings.branding.view']}]) {
    await page.evaluate(value => {
      window.dispatchEvent(new CustomEvent('tenant-admin-observation', {detail: value}));
    }, patch);
    await expect(nav.getByRole('link', {name: /Agent administration|Agent float|Review workbench|Deposits/i})).toHaveCount(0);
    await page.evaluate(() => { location.hash = '#agent-administration'; });
    await expect(main).toContainText('Agent profile access unavailable.');
    await expect(main).not.toContainText('AG-LOCAL-FLOAT');
    await page.evaluate(() => { location.hash = '#staff-agent-float'; });
    await expect(main.getByRole('status')).toHaveText('No staff workspace is available for this session.');
    await expect(main.locator('#review, #staff-agent-float, #staff-deposits, #history, #frozen-review-examples')).toHaveCount(0);
    await page.getByRole('link', {name: 'LalaPay home'}).click();
    await expect(page).toHaveURL(harness + '#tenant-administration');
  }
  await expect(main).toContainText('Highland Pay');
  await expect(main).not.toContainText('Africa/Addis_Ababa');
});

test('a separately supplied financial observation stays accessible without enabling sibling fixtures', async ({page}) => {
  await page.goto('http://127.0.0.1:4320/tenant-administration.html?with-float#tenant-administration');
  await page.getByRole('link', {name: 'Agent float', exact: true}).click();
  const main = page.getByRole('main');
  await expect(main.getByRole('heading', {name: 'AG-LOCAL-FLOAT-ZERO'})).toBeVisible();
  await expect(main).not.toContainText(/12,500.75|Review full debt write-off/);
  await expect(main.locator('#staff-transfers, #staff-posted-ledger, #staff-deposits, #history')).toHaveCount(0);
  await expect(page.getByRole('navigation').getByRole('link')).toHaveCount(1);
});

test('concurrent staff observations share a principal and lose granular access when the viewer changes', async ({page}) => {
  const harness = 'http://127.0.0.1:4320/tenant-administration.html';
  await page.goto(harness + '?with-agent#tenant-administration');
  await expect(page.getByRole('main')).toContainText('Highland Pay');
  await expect(page.getByRole('link', {name: 'Agent administration'})).toHaveCount(0);
  await page.evaluate(() => { location.hash = '#agent-administration'; });
  await expect(page.getByRole('main')).not.toContainText('AG-LOCAL-FLOAT');
  await page.goto(harness + '?with-agent&matching#agent-administration');
  const main = page.getByRole('main');
  await expect(main).toContainText('AG-LOCAL-FLOAT');
  await expect(main).toContainText('10,000.00 ETB');
  await page.evaluate(() => window.dispatchEvent(new CustomEvent('tenant-admin-observation', {detail: {grants: ['agents.view']}})));
  await expect(main).toContainText('AG-LOCAL-FLOAT');
  await expect(main).not.toContainText('10,000.00 ETB');
  for (const detail of [{tenant: 'other'}, {staff: 'other'}, {session: 'other'}, {realm: 'saas'}, {current: false}, null]) {
    await page.evaluate(value => window.dispatchEvent(new CustomEvent('tenant-admin-observation', {detail: value})), detail);
    await expect(main).toContainText('Agent profile access unavailable.');
  }
  await page.evaluate(() => window.dispatchEvent(new Event('tenant-admin-unbind')));
  await expect(main).toContainText('Agent profile access unavailable.');
  await expect(page.getByRole('link', {name: 'Tenant administration'})).toHaveCount(0);
});

test('removing the last supplied observation on a mounted workspace cannot re-enable fixture mode', async ({page}) => {
  await page.goto('http://127.0.0.1:4320/tenant-administration.html#tenant-administration');
  await expect(page.getByRole('main')).toContainText('Highland Pay');
  await page.evaluate(() => window.dispatchEvent(new Event('tenant-admin-unbind')));
  await expect(page.getByRole('main')).toContainText('Tenant administration access unavailable.');
  await expect(page.getByRole('navigation').getByRole('link')).toHaveCount(0);
  await page.evaluate(() => { location.hash = '#review'; });
  await expect(page.getByRole('main')).toContainText('No staff workspace is available');
});

test('an explicitly missing initial viewer waits for a bound observation', async ({page}) => {
  await page.goto('http://127.0.0.1:4320/tenant-administration.html?loading#tenant-administration');
  await expect(page.getByRole('main')).toContainText('Tenant administration access unavailable.');
  await expect(page.getByRole('navigation').getByRole('link')).toHaveCount(0);
  await page.evaluate(() => window.dispatchEvent(new CustomEvent('tenant-admin-observation', {detail: {}})));
  await expect(page.getByRole('main')).toContainText('Highland Pay');
});
