import {expect, test} from '@playwright/test';

test('staff, agent and player see their scoped view of the same processing observation', async ({page}) => {
  const reference = 'WD-LOCAL-PROCESSING';
  await page.goto('http://127.0.0.1:4311/');
  await page.getByRole('link', {name:'Withdrawals', exact:true}).click();
  const staff = page.getByRole('region', {name:'Withdrawals', exact:true});
  await staff.getByRole('button', {name:'Inspect ' + reference}).click();
  await expect(staff).toContainText('2,500.00 ETB');
  await expect(staff).toContainText('•••• 1234');
  await expect(staff).toContainText('Time in status');
  await expect(staff).toContainText('4 min');
  const observedAt = await staff.locator('time').first().getAttribute('datetime');
  if (!observedAt) throw new Error('Staff observation timestamp missing');
  expect(observedAt).toBe('2026-09-10T09:00:00Z');

  await page.getByRole('link', {name:'Support lookup', exact:true}).click();
  const support = page.getByRole('region', {name:'Support lookup', exact:true});
  const query = support.getByRole('textbox', {name:'Transaction reference'});
  await query.fill(reference);
  await query.press('Enter');
  await expect(support.getByRole('listitem').first()).toContainText('Withdrawal amount · 2,500.00 ETB');
  await expect(support.getByRole('listitem').last()).toContainText('Withdrawal processing · WD-••••');
  await expect(support.locator('time').first()).toHaveAttribute('datetime', observedAt);
  expect(await support.getByRole('list').locator('time').evaluateAll(items => items.map(i => i.getAttribute('datetime'))))
    .toEqual(['2026-09-10T08:54:00Z','2026-09-10T08:56:00Z']);
  await expect(support.getByRole('list')).not.toContainText(/WD-LOCAL|AG-LOCAL|1234|claim|settled|completed/i);

  await page.goto('http://127.0.0.1:4310/');
  const agent = page.getByRole('region', {name:'Assigned work', exact:true});
  await agent.getByRole('combobox', {name:'Work type'}).selectOption('withdrawals');
  await agent.getByRole('button', {name:'Open ' + reference}).click();
  await expect(agent).toContainText('Processing');
  await expect(agent).toContainText('2,500.00 ETB');
  await expect(agent).toContainText('•••• 1234');
  await expect(agent).toContainText('6 min');
  const agentTimes = await agent.locator('time').evaluateAll(times => times.map(time => time.getAttribute('datetime')));
  expect(new Set(agentTimes)).toEqual(new Set([observedAt]));

  await page.goto('http://127.0.0.1:4313/');
  const scenario = page.getByRole('combobox', {name:'Review session state'});
  const player = page.getByRole('region', {name:'Example withdrawal status'});
  await scenario.selectOption('withdrawalProcessing');
  await expect(player.getByRole('heading')).toHaveText('Your withdrawal is being processed');
  await expect(player).toContainText('Time in processing at last check');
  await expect(player).toContainText('4 minutes');
  await expect(player.locator('time')).toHaveAttribute('datetime', observedAt);
  await expect(player).not.toContainText(/WD-LOCAL|AG-LOCAL|ETB|1234|frozen|recovery|assignment|payout reference/i);

  await scenario.selectOption('offline');
  await expect(player.getByRole('heading')).toHaveText('Last known withdrawal status');
  await expect(player.locator('time')).toHaveAttribute('datetime', observedAt);
  await scenario.selectOption('revoked');
  await expect(player).toHaveCount(0);
});
