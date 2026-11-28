import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
const twice=(text:string)=>`${text} ${text}`;

test('collection existing result follows local expansion and restoration',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal');const section=page.locator('#large-collection');
 await section.getByRole('radio',{name:'Paged view',exact:true}).check();await section.getByRole('button',{name:'Review EX-00001',exact:true}).click();
 const opened='Opened local details for EX-00001. No server request was made.';await expect(section.getByRole('status',{name:'Collection review result'})).toHaveText(opened);
 await section.getByRole('button',{name:'Expand example copy',exact:true}).click();await expect(section.getByRole('status',{name:twice('Collection review result'),exact:true})).toHaveText(twice(opened));
 await section.getByRole('combobox',{name:twice('Collection data state'),exact:true}).selectOption('error');await section.getByRole('button',{name:twice('Refresh local collection'),exact:true}).click();
 const refreshed='Local collection refreshed. No server request was made.';await expect(section.getByRole('status',{name:twice('Collection review result'),exact:true})).toHaveText(twice(refreshed));
 await section.getByRole('button',{name:twice('Restore example copy'),exact:true}).click();await expect(section.getByRole('status',{name:'Collection review result',exact:true})).toHaveText(refreshed);
});

for(const width of [390,800,1280])test(`agent child copy ${width}px preserves choices, result identity and paged window`,async({page},info)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto('http://127.0.0.1:4320/?childcopy=agent&expanded');
 const foundation=page.locator('#searchable-choice'),section=page.locator('#large-collection');
 await foundation.getByRole('button',{name:twice('Set selection to Statements'),exact:true}).click();await foundation.getByRole('button',{name:twice('Continue component review'),exact:true}).click();await foundation.getByRole('button',{name:twice('Show field error'),exact:true}).click();
 await expect(foundation.getByRole('combobox')).toHaveValue(twice('Statements'));await expect(foundation.getByRole('combobox')).toHaveAccessibleDescription(new RegExp('Choose an available review topic'));
 await section.getByRole('radio',{name:twice('Paged view'),exact:true}).check();await section.getByRole('button',{name:twice('Next page'),exact:true}).click();
 await section.getByRole('button',{name:twice('Review EX-00026'),exact:true}).click();await expect(section.getByRole('status',{name:twice('Collection review result'),exact:true})).toHaveText(twice('Opened local details for EX-00026. No server request was made.'));
 const draft=section.getByRole('textbox',{name:twice('Example reference filter'),exact:true});await draft.fill('unapplied draft');await draft.focus();
 expect(await undersizedTargets(page)).toEqual([]);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
 const audit=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(audit.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 await foundation.screenshot({path:info.outputPath(`foundation-child-${width}.png`)});
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-child-copy',{detail:{}})));
 const currentDraft=section.getByRole('textbox',{name:'Example reference filter',exact:true});await expect(currentDraft).toHaveValue('unapplied draft');await expect(currentDraft).toBeFocused();
 await expect(foundation.getByRole('combobox')).toHaveValue('Statements');await expect(foundation.getByRole('combobox')).toHaveAttribute('aria-invalid','true');await expect(foundation.getByText('Component review continued. No command was sent.',{exact:true})).toBeVisible();
 await expect(section.getByRole('radio',{name:'Paged view',exact:true})).toBeChecked();await expect(section.locator('[data-row-key="example-26"]')).toHaveAttribute('aria-rowindex','27');await expect(section.getByRole('status',{name:'Collection review result',exact:true})).toHaveText('Opened local details for EX-00026. No server request was made.');
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-child-copy',{detail:{collection:{opened:'Reviewed {reference}',filterLabel:'Reference draft'},foundation:{selection:'Topic {topic}'}}})));
 await expect(section.getByRole('status',{name:'Collection review result',exact:true})).toHaveText('Reviewed EX-00026');await expect(section.getByRole('textbox',{name:'Reference draft',exact:true})).toHaveValue('unapplied draft');await expect(foundation.getByRole('status',{name:'Review topic',exact:true})).toHaveText('Topic Statements');
});

for(const width of [390,800,1280])test(`typed child copy ${width}px wraps expanded context and translates completed identity`,async({page},info)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto('http://127.0.0.1:4320/?childcopy=backoffice&expanded');const section=page.locator('#typed-confirmations');
 await section.getByRole('button',{name:twice('Block example'),exact:true}).click();const dialog=page.getByRole('dialog');await expect(dialog.getByRole('button',{name:twice('Cancel'),exact:true})).toBeFocused();
 await dialog.getByRole('textbox').fill('REVIEW REVIEW');await dialog.getByRole('checkbox').check();const confirm=dialog.getByRole('button',{name:twice('Complete local review'),exact:true});await expect(confirm).toBeEnabled();
 expect(await undersizedTargets(page)).toEqual([]);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);const audit=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(audit.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 await dialog.screenshot({path:info.outputPath(`typed-child-${width}.png`)});await confirm.focus();await page.keyboard.press('Enter');await expect(dialog).toBeVisible();await page.keyboard.press('Space');await expect(dialog).toHaveCount(0);
 await expect(section.getByRole('status',{name:twice('Typed confirmation result'),exact:true})).toContainText(twice('Block example'));
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-child-copy',{detail:{}})));await expect(section.getByRole('button',{name:'Block example',exact:true})).toBeFocused();await expect(section.getByRole('status',{name:'Typed confirmation result',exact:true})).toHaveText('The Block example interaction was reviewed locally. No financial or administrative action was submitted.');await expect(dialog).toHaveCount(0);
});

test('typed child copy resets material consent and preserves unrelated or equal packs',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?childcopy=backoffice');const section=page.locator('#typed-confirmations');await expect(section.getByRole('status')).toHaveText('');await section.getByRole('button',{name:'Reversal example',exact:true}).click();const dialog=page.getByRole('dialog');
 const consent=async()=>{await dialog.getByRole('textbox').fill('REVIEW');await dialog.getByRole('checkbox').check();};await consent();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-child-copy',{detail:{confirmation:{heading:'Updated examples'}}})));await expect(dialog.getByRole('textbox')).toHaveValue('REVIEW');await expect(dialog.getByRole('checkbox')).toBeChecked();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-child-copy',{detail:{confirmation:{reversalConsequence:'Reviewing this local example does not reverse a payment or change a ledger.'}}})));await expect(dialog.getByRole('textbox')).toHaveValue('REVIEW');await expect(dialog.getByRole('checkbox')).toBeChecked();
 for(const field of ['reversalConsequence','context','affirmation']){
  await page.evaluate(key=>window.dispatchEvent(new CustomEvent('fixture-child-copy',{detail:{confirmation:{[key]:'Changed review text'}}})),field);await expect(dialog.getByRole('textbox')).toHaveValue('');await expect(dialog.getByRole('checkbox')).not.toBeChecked();await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await consent();
 }
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-child-copy',{detail:{confirmation:{affirmation:'Changed review text',challengeWord:'CHECK'}}})));await expect(dialog.getByRole('textbox')).toHaveValue('');await expect(dialog.getByRole('checkbox')).not.toBeChecked();await dialog.getByRole('textbox').fill('CHECK');await dialog.getByRole('checkbox').check();await dialog.getByRole('button',{name:'Complete local review',exact:true}).click();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-child-copy',{detail:{confirmation:{reversal:'Selected reversal',result:'Reviewed {kind}'}}})));await expect(section.getByRole('status')).toHaveText('Reviewed Selected reversal');await expect(section.getByRole('button',{name:'Selected reversal',exact:true})).toBeFocused();
});
