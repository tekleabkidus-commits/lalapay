import AxeBuilder from '@axe-core/playwright';
import {expect, test} from '@playwright/test';

const origin = 'http://127.0.0.1:4311';
const withdrawal = 'WD-01KX6FHJ00W8YN3VCMXP9SE041';

for (const width of [320, 800, 1280]) {
  test(`Agent management selects a single tenant agent and rechecks each tab at ${width}px`, async ({page}) => {
    const unexpected: string[] = [];
    page.on('pageerror', error => unexpected.push(error.message));
    page.on('request', request => {
      if (new URL(request.url()).origin !== origin || request.method() !== 'GET'
        || ['xhr', 'fetch'].includes(request.resourceType())) unexpected.push(request.url());
    });
    await page.setViewportSize({width, height: 880});
    await page.goto(origin);
    await page.getByRole('link', {name: 'Agent administration'}).focus();
    await page.keyboard.press('Enter');
    await expect(page.getByRole('heading', {name: 'Agent administration', level: 1})).toBeFocused();
    await expect(page).toHaveTitle('Agent administration · Tenant backoffice');
    const roster = page.getByRole('region', {name: 'Agent roster', exact: true});
    const panel = roster.getByRole('tabpanel');
    const tab = (name: string) => roster.getByRole('tab', {name, exact: true});
    await expect(roster.getByRole('button', {name: 'AG-LOCAL-FLOAT', exact: true})).toHaveAttribute('aria-pressed', 'true');
    await expect(panel).toContainText('In effect.');
    const freeze = panel.locator('summary').filter({hasText: 'Active to Risk frozen'});
    await freeze.focus();
    await page.keyboard.press('Enter');
    await expect(panel.getByText(withdrawal, {exact: false})).toBeVisible();
    await tab('Agent lifecycle').focus();
    await page.keyboard.press('ArrowRight');
    await expect(tab('Agent capabilities')).toBeFocused();
    await expect(panel).toContainText('An emergency stop on this agent prevents new work.');
    await page.keyboard.press('ArrowRight');
    await expect(panel).toContainText('AG-LOCAL-NORTH');
    await expect(panel).toContainText('AG-LOCAL-WEST');
    await page.keyboard.press('End');
    await expect(tab('Payment accounts')).toBeFocused();
    const prior = panel.locator('details').first();
    await prior.locator('summary').focus();
    await page.keyboard.press('Enter');
    await expect(prior.getByText(/6081/)).toBeVisible();
    expect(await roster.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
    expect((await new AxeBuilder({page}).include('main').analyze()).violations).toEqual([]);

    await roster.getByRole('button', {name: 'AG-LOCAL-FLOAT-ZERO'}).click();
    await expect(tab('Agent lifecycle')).toHaveAttribute('aria-selected', 'true');
    await expect(panel).toContainText('No lifecycle transitions recorded.');
    await expect(roster).not.toContainText(/1742|6081|AG-LOCAL-NORTH|WD-01/);
    await tab('Payment accounts').click();
    await expect(panel).toContainText('This agent has no payment accounts.');
    await tab('Agent capabilities').click();
    await expect(panel).toContainText('The agent is awaiting activation.');
    await roster.getByRole('combobox', {name: 'Filter agents by status'}).selectOption('BLOCKED');
    await expect(roster.getByRole('tablist')).toHaveCount(0);
    await expect(roster).toContainText('No agents match this status.');
    await page.getByRole('link', {name: 'Float transfers', exact: true}).click();
    await expect(page.getByRole('region', {name: 'Float transfers', exact: true})).toBeVisible();
    await expect(page.locator('#agent-administration')).toHaveCount(0);
    await page.goBack();
    await expect(roster).toBeVisible();
    expect(unexpected).toEqual([]);
  });
}

test('A mounted management view drops restricted details and stays on its own page', async ({page}) => {
  await page.setViewportSize({width: 390, height: 844});
  await page.goto('http://127.0.0.1:4320/agent-administration.html?expanded#agent-administration');
  const roster = page.locator('#agent-administration');
  const tab = (name: string) => roster.getByRole('tab', {name: name + ' ' + name, exact: true});
  const change = (name: string) => page.evaluate(value => {
    window.dispatchEvent(new CustomEvent('agent-admin-observation', {detail: value}));
  }, name);
  await expect(roster).toContainText(withdrawal);
  await change('noCase');
  await expect(roster).not.toContainText(withdrawal);
  await tab('Payment accounts').click();
  await roster.getByRole('tabpanel').locator('summary').first().click();
  await expect(roster).toContainText('6081');
  await change('noAccountHistory');
  await tab('Payment accounts').click();
  await expect(roster).not.toContainText(/6081|Staff approval required|Automatic approval/);
  await change('profileOnly');
  await expect(tab('Payment accounts')).toHaveCount(0);
  await expect(roster).not.toContainText(/ETB|1742|6081|reconciliation discrepancy/);
  expect(await roster.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  expect((await new AxeBuilder({page}).include('main').analyze()).violations).toEqual([]);
  for (const name of ['stale', 'foreign', 'expired', 'saas', 'denied']) {
    await change(name);
    await expect(roster.getByRole('table')).toHaveCount(0);
    await expect(roster.getByRole('tablist')).toHaveCount(0);
    await expect(roster).not.toContainText(/AG-LOCAL|WD-01|ETB|••••/);
    await expect(page.locator('#staff-transfers,#staff-funding-requests,#staff-posted-ledger')).toHaveCount(0);
    await expect(page).toHaveURL(/#agent-administration$/);
  }
  await expect(page.locator('nav a[href="#agent-administration"]')).toHaveCount(0);
  const skip = page.getByRole('link', {name: 'Skip to content'});
  for (const keyboard of [true, false]) {
    await skip.focus();
    if (keyboard) await page.keyboard.press('Enter');
    else await skip.click();
    await expect(page.getByRole('main')).toBeFocused();
    await expect(page).toHaveURL(/#agent-administration$/);
    await expect(roster).toContainText('Agent profile access unavailable.');
    await expect(page.locator('#staff-transfers')).toHaveCount(0);
  }
  await change('current');
  await expect(tab('Agent lifecycle')).toHaveAttribute('aria-selected', 'true');
});
