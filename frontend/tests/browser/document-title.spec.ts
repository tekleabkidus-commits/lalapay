import {test as base,expect} from '@playwright/test';
const harness='http://127.0.0.1:4320',artifactPort=4310;
const apps=[['agent-portal','LalaPay · Agent portal'],['backoffice','LalaPay · Tenant backoffice'],['saas-admin','LalaPay · SaaS administration'],['iframe-checkout','LalaPay · Checkout']] as const;
const test=base.extend<{clientErrors:void}>({clientErrors:[async({page},use)=>{const errors:string[]=[];page.on('pageerror',error=>errors.push(error.message));page.on('console',message=>{if(message.type()==='error')errors.push(message.text());});await page.route('**/favicon.ico',route=>route.fulfill({status:204}));await use();expect(errors).toEqual([]);},{auto:true}]});
for(const [index,[app,title]] of apps.entries())test(`${app} uses keyed built and runtime titles while preserving current app state`,async({page})=>{
 const built=`http://127.0.0.1:${artifactPort+index}`;const response=await page.request.get(built);expect(response.ok()).toBe(true);const initial=await response.text();expect(initial).toContain(`<title>${title}</title>`);expect(initial).not.toContain('__LALAPAY_DOCUMENT_TITLE__');await page.goto(built);await expect(page).toHaveTitle(title);
 await page.goto(`${harness}/?appcopy=${app}`);await expect(page).toHaveTitle(title);
 if(app==='agent-portal')await page.getByRole('button',{name:'Review exact amount',exact:true}).click();
 else if(app==='backoffice')await page.getByRole('button',{name:'Review severe confirmation',exact:true}).click();
 else if(app==='saas-admin')await page.getByRole('button',{name:'Refresh fixture',exact:true}).click();
 else{await page.getByRole('combobox',{name:'Review session state',exact:true}).selectOption('expired');await page.getByRole('combobox',{name:'Review session state',exact:true}).focus();}
 const financial=app==='agent-portal'||app==='backoffice';if(financial){await page.getByRole('dialog').getByRole('checkbox').check();await page.getByRole('dialog').getByRole('button').last().focus();}
 for(const value of ['Current title & <b>plain text</b>','A different document title',undefined]){
  await page.evaluate(title=>window.dispatchEvent(new CustomEvent('fixture-title-update',{detail:{title}})),value);await expect(page).toHaveTitle(value??title);await expect(page.locator('head title b')).toHaveCount(0);
  if(financial){await expect(page.getByRole('dialog')).toBeVisible();await expect(page.getByRole('dialog').getByRole('checkbox')).toBeChecked();await expect(page.getByRole('dialog').getByRole('button').last()).toBeEnabled();await expect(page.getByRole('dialog').getByRole('button').last()).toBeFocused();}
  else if(app==='saas-admin'){await expect(page.getByRole('status')).toHaveText('Fixture reviewed. No data source was queried.');await expect(page.getByRole('button',{name:'Refresh fixture',exact:true})).toBeFocused();}
  else{await expect(page.getByRole('combobox',{name:'Review session state',exact:true})).toHaveValue('expired');await expect(page.getByRole('combobox',{name:'Review session state',exact:true})).toBeFocused();}
 }
});
