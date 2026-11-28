/** Targeted repeated geometry observations against final copied inputs; no production or backend actions. */
import {createRequire} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
import path from 'node:path';
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
const out=path.dirname(fileURLToPath(import.meta.url)),root=path.resolve(out,'../../../..');
const run=process.argv[2]??'20260909T032042Z';
const work=path.join(root,`frontend/.verification/preparation-008-${run}/frontend`);
const evidence=path.join(out,`geometry-${run}${process.argv[3]??''}`);await mkdir(evidence,{recursive:false});
const require=createRequire(path.join(root,'frontend/package.json'));
const {chromium,expect}=require('@playwright/test');const {createServer}=await import(pathToFileURL(require.resolve('vite')).href);
const inputs=JSON.parse(await readFile(path.join(out,run,'INPUT-MANIFEST.json'),'utf8'));
for(const [rel,hash] of Object.entries(inputs))if(createHash('sha256').update(await readFile(path.join(work,rel))).digest('hex')!==hash)throw new Error(`Final input changed: ${rel}`);
const server=await createServer({configFile:false,root:path.join(work,'tests/harness/dialog'),cacheDir:path.join(evidence,'vite-cache'),server:{host:'127.0.0.1',port:4940,strictPort:true},plugins:[{name:'geometry-host-icon',configureServer(host){host.middlewares.use((request,response,next)=>{if(request.url==='/favicon.ico'){response.statusCode=204;response.end();return;}next();});}}]});
const observations=[],consoleErrors=[];let browser;let status='FAILED';let error;
try{
 await server.listen();if((await fetch('http://127.0.0.1:4940/favicon.ico')).status!==204)throw new Error('Test-host icon response not configured');browser=await chromium.launch({channel:process.platform==='win32'?'msedge':undefined,headless:true});
 for(const width of [390,1280])for(const trial of [1,2]){
  const page=await browser.newPage({viewport:{width,height:900}});page.on('console',message=>{if(message.type()==='error')consoleErrors.push(message.text());});await page.goto('http://127.0.0.1:4940/?collection');
  for(const phase of ['original','taller']){
   if(phase==='taller')await page.getByRole('button',{name:'Replace window with different heights'}).click();
   for(const requested of phase==='original'?[1,100,200,7]:[100,200,1]){
    await page.getByRole('textbox',{name:'Row in retained window'}).fill(String(requested));await page.getByRole('button',{name:'Go to row',exact:true}).click();
    const row=page.locator(`[data-row-key="row-${requested}"]`);await expect(row).toBeFocused();
    const geometry=await row.evaluate(element=>{const r=element.getBoundingClientRect(),view=element.closest('.collection-viewport'),v=view.getBoundingClientRect();return{focused:document.activeElement===element,rowTop:r.top,rowBottom:r.bottom,viewportTop:v.top,viewportBottom:v.bottom,scrollTop:view.scrollTop,scrollHeight:view.scrollHeight,clientHeight:view.clientHeight,mountedRows:view.querySelectorAll('[data-row-key]').length,intersectsViewport:r.bottom>v.top+1&&r.top<v.bottom-1};});
    observations.push({width,trial,phase,requested,...geometry});await writeFile(path.join(evidence,'OBSERVATIONS.json'),JSON.stringify(observations,null,2)+'\n');
    if(!geometry.focused||!geometry.intersectsViewport||geometry.mountedRows>=40)throw new Error('Visible-focus/DOM bound assertion failed: '+JSON.stringify(observations.at(-1)));
   }
  }
  await page.locator('.collection-viewport').screenshot({path:path.join(evidence,`first-row-${width}-trial-${trial}.png`)});await page.close();
 }
 if(consoleErrors.length)throw new Error('Console errors emitted during measured-row interactions');
 status='PASS_SCOPED';
}catch(caught){error=String(caught);process.exitCode=1;}finally{await browser?.close();await server.close();await writeFile(path.join(evidence,'RESULTS.json'),JSON.stringify({status,error,consoleErrors,observations:observations.length,finalInputManifestSha256:createHash('sha256').update(await readFile(path.join(out,run,'INPUT-MANIFEST.json'))).digest('hex'),limitations:['Repeated local Edge geometry observations only','No exact internal library race diagnosis or manual AT/device qualification']},null,2)+'\n');}
console.log(JSON.stringify({status,error,observations:observations.length,evidence}));
