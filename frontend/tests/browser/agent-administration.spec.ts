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

for (const width of [320, 800, 1280]) {
  test(`Roster operations retain their observations and worklist scope at ${width}px`, async ({page}) => {
    await page.setViewportSize({width, height: 880});
    await page.goto(origin + '/#agent-administration');
    const roster = page.getByRole('region', {name: 'Agent roster', exact: true});
    const table = roster.getByRole('table', {name: 'Agent roster', exact: true});
    const buttons = table.getByRole('button');
    const first = 'AG-LOCAL-FLOAT', second = 'AG-LOCAL-FLOAT-ZERO';
    const link = table.getByRole('link', {name: 'Open deposits for ' + first + ' (2)', exact: true});
    await expect(link).toBeVisible();
    await expect(table).toContainText(/confidence/i);
    await expect(table).toContainText(/probation/i);
    await expect(table.getByRole('link', {name: 'Open deposits for ' + second + ' (0)', exact: true})).toBeVisible();
    const sort = roster.getByRole('combobox', {name: 'Sort agents by'});
    await sort.selectOption('referenceDescending');
    await expect(buttons.first()).toHaveText(second);
    for (const order of ['mostDeposits', 'mostWithdrawals', 'bestDepositRank', 'bestWithdrawalRank']) {
      await sort.selectOption(order);
      await expect(buttons.first()).toHaveText(first);
    }
    const work = roster.getByRole('combobox', {name: 'Filter agents by open assignments'});
    await work.selectOption('withoutDeposits');
    await expect(buttons).toHaveCount(1);
    await expect(buttons).toHaveText(second);
    await expect(roster.getByRole('tablist')).toHaveCount(0);
    await work.selectOption('all');
    const presence = roster.getByRole('combobox', {name: 'Filter agents by presence'});
    await presence.selectOption('IDLE');
    await expect(roster.getByRole('status')).toHaveText('No agents match these filters.');
    await presence.selectOption('all');
    for (const name of ['Agent presence', 'Open assignments', 'Agent performance']) {
      await roster.getByRole('tab', {name, exact: true}).click();
      await expect(roster.getByRole('tabpanel').getByRole('heading', {name, exact: true})).toBeVisible();
      expect(await roster.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
      expect((await new AxeBuilder({page}).include('#agent-administration').analyze()).violations).toEqual([]);
    }
    expect(await roster.locator('a:visible').evaluateAll(links => links.every(link => {
      const box = link.getBoundingClientRect();
      return box.width >= 44 && box.height >= 44;
    }))).toBe(true);
    await link.focus();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(/agent-work=deposits.*#agent-administration$/);
    await expect(page.getByRole('heading', {name: 'Open assignments for ' + first})).toBeVisible();
    await expect(page.getByRole('heading', {name: 'Assigned worklist', exact: true})).toBeFocused();
    await expect(page).toHaveTitle('Assigned worklist · Tenant backoffice');
    await expect(page.locator('#staff-deposits')).toContainText('DP-LOCAL-OPS-1');
    await expect(page.locator('#staff-withdrawals,#staff-transfers,#agent-administration')).toHaveCount(0);
    await page.goBack();
    await expect(link).toBeVisible();
    await table.getByRole('link', {name: 'Open withdrawals for ' + second + ' (0)', exact: true}).click();
    await expect(page.getByRole('heading', {name: 'Open assignments for ' + second})).toBeVisible();
    await expect(page.locator('#staff-withdrawals')).not.toContainText('WD-LOCAL-OPS-3');
    await page.reload();
    await expect(page.getByRole('heading', {name: 'Open assignments for ' + second})).toBeVisible();
    await page.getByRole('link', {name: 'Back to Agent administration'}).click();
    await expect(link).toBeVisible();
  });
}

test('Mounted roster and destination recheck each grant and discard protected sort and filters', async ({page}) => {
  await page.goto('http://127.0.0.1:4320/agent-administration.html#agent-administration');
  const roster = page.locator('#agent-administration');
  const change = (name: string) => page.evaluate(value => {
    window.dispatchEvent(new CustomEvent('agent-admin-observation', {detail: value}));
  }, name);
  const sort = roster.getByLabel('Sort agents by');
  await roster.getByRole('tab', {name:'Agent presence'}).click();
  await expect(roster.getByRole('tabpanel')).toContainText('Last activity');
  await sort.selectOption('bestDepositRank');
  await roster.getByLabel('Filter agents by open assignments').selectOption('withoutDeposits');
  await change('presenceOnly');
  await roster.getByRole('tab', {name: 'Agent presence'}).click();
  await expect(roster.getByRole('tabpanel')).toContainText('Stopped by emergency control');
  await expect(roster.getByRole('tabpanel')).not.toContainText(/Last activity|08:57/);
  await expect(sort).toHaveValue('referenceAscending');
  await expect(roster.getByRole('table').first().getByRole('button')).toHaveCount(2);
  await expect(roster).not.toContainText(/Deposit rank|Most open deposits|Open assignments|Best withdrawal rank/);
  await change('rankOnly');
  await expect(roster).toContainText('Deposit rank');
  await expect(roster.getByRole('table').first()).not.toContainText(/confidence|probation/i);
  await expect(roster.getByRole('tab', {name: 'Agent performance'})).toHaveCount(0);
  await expect(roster.getByLabel('Filter agents by presence')).toHaveCount(0);
  await change('performanceOnly');
  await roster.getByRole('tab', {name: 'Agent performance'}).click();
  await expect(roster.getByRole('tabpanel')).not.toContainText(/0\.842000|Previous published ranks/);
  await change('listOnly');
  await expect(roster.getByRole('link')).toHaveCount(0);
  await expect(roster.getByLabel('Filter agents by open assignments')).toHaveCount(0);
  await change('withdrawalsOnly');
  await expect(roster.getByRole('link', {name: /Open deposits for/})).toHaveCount(0);
  await roster.getByRole('link', {name: 'Open withdrawals for AG-LOCAL-FLOAT (1)', exact: true}).click();
  await expect(page.locator('#staff-withdrawals')).toContainText('WD-LOCAL-OPS-3');
  await expect(page.locator('#staff-withdrawals').getByRole('button', {name: /inspect|detail/i})).toHaveCount(0);
  for (const name of ['pending', 'depositsOnly', 'stale', 'foreign', 'expired', 'saas', 'denied']) {
    await change(name);
    await expect(page.getByRole('status')).toContainText('Assigned worklist unavailable.');
    await expect(page.locator('main')).not.toContainText(/AG-LOCAL|WD-LOCAL|DP-LOCAL|ETB/);
    await expect(page.locator('#staff-withdrawals,#staff-deposits,#staff-transfers')).toHaveCount(0);
  }
  await page.getByRole('link', {name: 'Back to Agent administration'}).click();
  await expect(roster).toContainText('Agent profile access unavailable.');
});

test('Expanded roster copy fits a narrow screen and malformed worklist links clear case data', async ({page}) => {
  await page.setViewportSize({width: 320, height: 880});
  await page.goto('http://127.0.0.1:4320/agent-administration.html?expanded#agent-administration');
  const roster = page.locator('#agent-administration');
  await roster.getByRole('tab', {name: 'Agent performance Agent performance'}).click();
  await expect(roster.getByRole('table').first()).toContainText('Probation Probation');
  expect(await roster.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  expect((await new AxeBuilder({page}).include('#agent-administration').analyze()).violations).toEqual([]);
  for (const search of ['agent-work=deposits&agent-ref=AG-OTHER', 'agent-work=unknown&agent-ref=AG-LOCAL-FLOAT',
    'agent-work=deposits&agent-ref=AG-LOCAL-FLOAT&agent-ref=AG-LOCAL-FLOAT-ZERO']) {
    await page.goto(origin + '/?' + search + '#agent-administration');
    await expect(page.getByRole('status')).toContainText('Assigned worklist unavailable.');
    await expect(page.locator('main')).not.toContainText(/AG-LOCAL|DP-LOCAL|WD-LOCAL|ETB/);
  }
});
