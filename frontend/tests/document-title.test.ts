import {afterEach,describe,expect,it,vi} from 'vitest';
import type {IndexHtmlTransformContext,Plugin,UserConfig} from 'vite';
const apps=[
 {name:'agent-portal',copy:'../apps/agent-portal/src/app-copy.ts',load:()=>import('../apps/agent-portal/vite.config.ts'),title:'LalaPay · Agent portal'},
 {name:'backoffice',copy:'../apps/backoffice/src/app-copy.ts',load:()=>import('../apps/backoffice/vite.config.ts'),title:'LalaPay · Tenant backoffice'},
 {name:'saas-admin',copy:'../apps/saas-admin/src/app-copy.ts',load:()=>import('../apps/saas-admin/vite.config.ts'),title:'LalaPay · SaaS administration'},
 {name:'iframe-checkout',copy:'../apps/iframe-checkout/src/app-copy.ts',load:()=>import('../apps/iframe-checkout/vite.config.ts'),title:'LalaPay · Checkout'},
] as const;
const fixtures=[
 ['default',undefined],['escaped Unicode','ላላPay & <b>plain</b>'],['matched token','Price $& receipt'],
 ['dollar token','Literal $$ receipt'],['suffix token',"Literal $' receipt"],['prefix token','Literal $` receipt'],
 ['unmatched captures','Literal $1 and $<amount> receipt'],['empty',''],['closing markup','</title><script>plain text</script> $& $$'],
] as const;
const html='<!doctype html><html><head><title>__LALAPAY_DOCUMENT_TITLE__</title></head><body><main>Retained page</main></body></html>';
afterEach(()=>{for(const app of apps)vi.doUnmock(app.copy);vi.resetModules();});
for(const app of apps)describe(`${app.name} built document title`,()=>{
 it.each(fixtures)('preserves %s catalog text as escaped literal title',async(_label,fixture)=>{
  const title=fixture??app.title;vi.resetModules();vi.doMock(app.copy,()=>({appCopy:{documentTitle:title}}));
  const {default:config}=await app.load();const plugin=(config as UserConfig).plugins?.find(candidate=>(candidate as Plugin)?.name==='app-document-title') as Plugin;
  expect(plugin).toBeDefined();const hook=plugin.transformIndexHtml;expect(typeof hook).toBe('function');
  if(typeof hook!=='function')throw new Error('Expected callable actual app title hook');
  const output=await hook.call({} as ThisParameterType<typeof hook>,html,{path:'/',filename:'index.html'} as IndexHtmlTransformContext);
  const escaped=title.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
  expect(output).toBe(`<!doctype html><html><head><title>${escaped}</title></head><body><main>Retained page</main></body></html>`);
 });
});
