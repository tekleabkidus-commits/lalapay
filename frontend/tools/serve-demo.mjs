import http from 'node:http';
import path from 'node:path';
import {readFile, stat} from 'node:fs/promises';
import {once} from 'node:events';

const labels = {
  'agent-portal': 'Agent portal',
  backoffice: 'Tenant backoffice',
  'saas-admin': 'SaaS administration',
  'iframe-checkout': 'Player checkout',
};
const css = `* { box-sizing: border-box; }
body { margin: 0; color: #183635; background: #f4f7f6; font: 1rem/1.6 Inter, system-ui, sans-serif; }
main { max-width: 46rem; margin: 10vh auto; padding: 1.25rem; }
h1 { margin: 0; font-size: clamp(2rem, 6vw, 3.5rem); line-height: 1.15; }
p { margin: .75rem 0 2rem; }
nav { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 15rem), 1fr)); gap: .8rem; }
a { padding: 1.1rem 1.25rem; color: #07594b; background: white; border: 1px solid #a6bcb6; border-radius: .5rem; font-weight: 650; }
a:hover { background: #e7f3ee; }
a:focus-visible { outline: 3px solid #07594b; outline-offset: 3px; }`;

async function checkBuiltEntry(app) {
  const root = path.resolve('apps', app, 'dist');
  try {
    const html = await readFile(path.join(root, 'index.html'), 'utf8');
    const manifest = JSON.parse(await readFile(path.join(root, '.vite', 'manifest.json'), 'utf8'));
    const entry = manifest['index.html'];
    function localMember(match) {
      const address = new URL(match[1], 'http://127.0.0.1/');
      if (address.origin !== 'http://127.0.0.1') throw new Error('external build resource');
      return decodeURIComponent(address.pathname).slice(1);
    }
    const scripts = [...html.matchAll(/<script\b[^>]*\bsrc=["']([^"']+)["'][^>]*>/gi)].map(localMember);
    const styles = [...html.matchAll(/<link\b(?=[^>]*\brel=["']stylesheet["'])[^>]*\bhref=["']([^"']+)["'][^>]*>/gi)].map(localMember);
    if (!entry?.isEntry || !scripts.includes(entry.file) ||
        (entry.css ?? []).some(file => !styles.includes(file))) throw new Error('entry mismatch');
    const members = new Set([...scripts, ...styles]);
    for (const resource of Object.values(manifest)) {
      for (const member of [resource.file, ...(resource.css ?? []), ...(resource.assets ?? [])]) members.add(member);
    }
    for (const member of members) {
      const file = path.resolve(root, member);
      if (!file.startsWith(root + path.sep)) throw new Error('invalid asset path');
      const info = await stat(file);
      if (!info.isFile() || info.size === 0) throw new Error('absent asset');
    }
  } catch (error) {
    throw new Error(`The ${labels[app]} build is missing or incomplete. Run npm run build from frontend. (${error.message})`);
  }
}

function chooserPage(origins) {
  const links = origins.map(([app, url]) => `<a href="${url}">${labels[app]}</a>`).join('\n');
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>LalaPay demo</title><link rel="stylesheet" href="/demo.css"></head>
<body><main><h1>LalaPay</h1><p>Choose a workspace to explore with synthetic data.</p><nav aria-label="Demo workspaces">${links}</nav></main></body></html>`;
}

function chooser(origins) {
  return http.createServer((req, res) => {
    res.setHeader('Content-Security-Policy', "default-src 'none'; style-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'");
    res.setHeader('X-Frame-Options', 'DENY');
    res.setHeader('Referrer-Policy', 'no-referrer');
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('Cache-Control', 'no-store');
    if (origins.length !== Object.keys(labels).length) res.writeHead(503).end();
    else if (req.url === '/') res.writeHead(200, {'Content-Type':'text/html; charset=utf-8'}).end(chooserPage(origins));
    else if (req.url === '/demo.css') res.writeHead(200, {'Content-Type':'text/css; charset=utf-8'}).end(css);
    else res.writeHead(404).end();
  });
}

export async function serveDemo(apps, createArtifactServer, requestedPort = '0') {
  const port = Number(requestedPort);
  if (!/^\d+$/.test(requestedPort) || !Number.isInteger(port) || port > 65535) {
    throw new Error('Choose a loopback port from 0 through 65535. Port 0 selects an available port.');
  }
  await Promise.all(apps.map(checkBuiltEntry));
  const servers = [];
  async function listen(server, assignedPort) {
    servers.push(server);
    server.listen(assignedPort, '127.0.0.1');
    await once(server, 'listening');
    return `http://127.0.0.1:${server.address().port}/`;
  }
  try {
    const origins = [];
    const url = await listen(chooser(origins), port);
    for (const app of apps) origins.push([app, await listen(createArtifactServer(app), 0)]);
    console.log(`LalaPay demo: ${url}`);
  } catch (error) {
    for (const server of servers) if (server.listening) server.close();
    throw error;
  }
}
