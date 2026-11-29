import {test,expect} from '@playwright/test';

for(const key of ['Control+Home','Control+ArrowLeft','Control+Shift+ArrowLeft','Control+a'])test(`combobox ${key} returns to native text editing without committing an option`,async({page})=>{
 await page.goto('http://127.0.0.1:4310');
 const input=page.getByRole('combobox',{name:'Review topic'}),selection=page.getByRole('status',{name:'Review topic'});
 const topics=page.getByRole('listbox',{name:'Review topic',exact:true});
 await input.focus();await page.keyboard.press('End');await page.keyboard.press('ArrowDown');await page.keyboard.press('ArrowDown');
 await expect(topics.getByRole('option',{name:'Withdrawals',exact:true})).toHaveAttribute('aria-selected','true');
 await page.keyboard.press(key);
 expect(await input.evaluate(element=>(element as HTMLInputElement).selectionStart)).toBe(0);
 if(key.includes('Shift')||key.endsWith('+a'))expect(await input.evaluate(element=>(element as HTMLInputElement).selectionEnd)).toBe('Deposits'.length);
 await expect(input).toBeFocused();await expect(input).not.toHaveAttribute('aria-activedescendant',/.+/);
 await page.keyboard.press('Enter');await expect(input).toHaveValue('Deposits');await expect(selection).toHaveText('Selected topic: Deposits');
 // Returning explicitly to list navigation still permits a chosen option to commit.
 await page.keyboard.press('ArrowDown');await page.keyboard.press('ArrowDown');await page.keyboard.press('Enter');
 await expect(input).toHaveValue('Withdrawals');await expect(input).toBeFocused();
});

test('combobox pointer caret placement clears list focus and preserves native selection',async({page})=>{
 await page.goto('http://127.0.0.1:4310');
 const input=page.getByRole('combobox',{name:'Review topic'}),selection=page.getByRole('status',{name:'Review topic'});
 const topics=page.getByRole('listbox',{name:'Review topic',exact:true});
 await input.focus();await page.keyboard.press('End');await page.keyboard.press('ArrowDown');await page.keyboard.press('ArrowDown');
 await expect(topics.getByRole('option',{name:'Withdrawals',exact:true})).toHaveAttribute('aria-selected','true');
 await input.click({position:{x:5,y:20}});
 expect(await input.evaluate(element=>(element as HTMLInputElement).selectionStart)).toBe(0);
 await expect(input).toBeFocused();await expect(input).not.toHaveAttribute('aria-activedescendant',/.+/);
 await page.keyboard.press('Enter');await expect(input).toHaveValue('Deposits');await expect(selection).toHaveText('Selected topic: Deposits');
 await topics.getByRole('option',{name:'Withdrawals',exact:true}).click();await expect(input).toHaveValue('Withdrawals');await expect(input).toBeFocused();
});
