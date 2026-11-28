import {createRequire} from 'node:module';
import {spawn} from 'node:child_process';
import {writeFile} from 'node:fs/promises';
import path from 'node:path';
const work=path.resolve('frontend/.verification/statement-display-031-prototype-20260909T115914Z/frontend'),out=path.resolve('delivery/ui/U00/preparation-031'),require=createRequire(path.join(work,'package.json')),{chromium}=require('playwright');
const server=spawn(process.execPath,['tools/serve-dialog-harness.mjs'],{cwd:work,windowsHide:true,stdio:'pipe'});let stdout='',stderr='';server.stdout.on('data',b=>stdout+=b);server.stderr.on('data',b=>stderr+=b);
let browser;
try{
 let ready=false;for(let attempt=0;attempt<100;attempt++){try{ready=(await fetch('http://127.0.0.1:4996')).ok;}catch{}if(ready)break;await new Promise(resolve=>setTimeout(resolve,100));}if(!ready)throw Error('Server response timed out');
 browser=await chromium.launch({channel:'msedge',headless:true});const page=await browser.newPage({viewport:{width:800,height:900}});await page.goto('http://127.0.0.1:4996/?statement=corrected&expanded');await page.locator('#statement-display-examples').getByRole('button',{name:'View revision 2 View revision 2',exact:true}).click();
 const data=await page.evaluate(()=>({width:innerWidth,documentWidth:document.documentElement.scrollWidth,elements:[...document.querySelectorAll('body *')].map(e=>({tag:e.tagName,class:e.className,text:e.textContent?.slice(0,100),left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right,width:e.getBoundingClientRect().width})).filter(e=>e.right>innerWidth)}));
 await writeFile(path.join(out,'OVERFLOW-DIAGNOSTIC.json'),JSON.stringify(data,null,2)+'\n');await page.locator('#statement-display-examples').screenshot({path:path.join(out,'overflow-800.png')});console.log(JSON.stringify(data));
}finally{await browser?.close();server.kill();await writeFile(path.join(out,'overflow-server.stdout.log'),stdout);await writeFile(path.join(out,'overflow-server.stderr.log'),stderr);}
