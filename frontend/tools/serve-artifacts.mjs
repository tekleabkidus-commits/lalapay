/** Local verification host only. Production headers belong to infrastructure/03. */
import http from 'node:http';
import path from 'node:path';
import {readFile} from 'node:fs/promises';
const [app,port]=process.argv.slice(2);
if(!['agent-portal','backoffice','saas-admin','iframe-checkout'].includes(app))throw new Error('Select one declared app');
const root=path.resolve('apps',app,'dist');
const policy="default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'";
http.createServer(async(req,res)=>{
 res.setHeader('Content-Security-Policy',policy);
 res.setHeader('Referrer-Policy','no-referrer');res.setHeader('X-Content-Type-Options','nosniff');res.setHeader('Cache-Control',req.url?.startsWith('/assets/')?'public, max-age=31536000, immutable':'no-store');
 if(app!=='iframe-checkout')res.setHeader('X-Frame-Options','DENY');
 try {const pathname=decodeURIComponent(new URL(req.url??'/', 'http://127.0.0.1').pathname);const target=path.resolve(root,'.'+pathname);
  if(target!==root&&!target.startsWith(root+path.sep)){res.writeHead(404).end();return;}
  const file=pathname==='/'?path.join(root,'index.html'):target;
  const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json'}[path.extname(file)];
  if(!mime){res.writeHead(404).end();return;}
  const content=await readFile(file);res.setHeader('Content-Type',mime);res.end(content);
 }catch{res.writeHead(404).end('Not found');}
}).listen(Number(port),'127.0.0.1',()=>console.log(`${app} local artifact review on ${port}; checkout framing remains denied until the tenant/session policy is ratified`));
