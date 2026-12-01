import {expect, test} from '@playwright/test';

test('mounted SaaS views use only explicitly supplied authority and clear revoked data', async ({page}) => {
  await page.goto('http://127.0.0.1:4320/saas-administration.html');
  const select = (mode:string) => page.evaluate(detail => window.dispatchEvent(new CustomEvent('saas-authority', {detail})), mode);
  const directory = page.getByRole('region',{name:'Company directory'});
  const protectedReasons = page.getByRole('region',{name:'Protected reasons'}), catalog = protectedReasons.getByRole('table');
  const operational = page.getByRole('tab',{name:'Operational performance'}), portfolioDemo = page.getByLabel('Portfolio example');
  const reasonDemo = page.getByLabel('Operator view example'), reasonLink = page.getByRole('link',{name:'Protected reasons'});
  await expect(directory).toBeVisible();
  await expect(catalog).toBeVisible();
  await expect(portfolioDemo).toBeVisible();
  await expect(reasonDemo).toBeVisible();

  await select('portfolioDenied');
  await expect(directory).toHaveCount(0);
  await expect(operational).toHaveCount(0);
  await expect(catalog).toHaveCount(0);
  await expect(reasonLink).toHaveCount(0);
  await expect(reasonDemo).toHaveCount(0);
  await expect(portfolioDemo).toHaveCount(0);

  await select('directory');
  await expect(directory).toBeVisible();
  await expect(catalog).toHaveCount(0);
  await expect(operational).toHaveCount(0);
  await select('reasonsDenied');
  await expect(directory).toHaveCount(0);
  await expect(catalog).toHaveCount(0);
  await expect(operational).toHaveCount(0);

  await select('reasons');
  await expect(catalog).toBeVisible();
  await expect(reasonLink).toBeVisible();
  await expect(directory).toHaveCount(0);
  await expect(operational).toHaveCount(0);
  await select('joined');
  await expect(directory).toBeVisible();
  await expect(operational).toBeVisible();
  await expect(catalog).toBeVisible();
  await directory.getByLabel('Company profile').selectOption('DEMO-TENANT-001');
  await protectedReasons.getByRole('button',{name:/INVALID_ACCOUNT_NUMBER/}).click();
  await expect(protectedReasons.getByText('INVALID_ACCOUNT_NUMBER',{exact:true})).toBeVisible();
  await select('removed');
  await expect(directory).toBeVisible();
  await expect(directory.getByLabel('Company profile')).toHaveCount(0);
  await expect(operational).toHaveCount(0);
  await expect(protectedReasons).not.toContainText('INVALID_ACCOUNT_NUMBER');
  await expect(reasonLink).toHaveCount(0);
  for (const mode of ['foreign','tenant','loading','demo']) {
    await select(mode);
    await expect(directory).toHaveCount(0);
    await expect(operational).toHaveCount(0);
    await expect(catalog).toHaveCount(0);
    await expect(portfolioDemo).toHaveCount(0);
    await expect(reasonDemo).toHaveCount(0);
  }
});
