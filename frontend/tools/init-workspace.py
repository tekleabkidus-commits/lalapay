"""One-time writer of isolated U0 package manifests; no shared root mutation."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
for name in ['design-system', 'api-client', 'realtime-client', 'shared-utils']:
    folder = root / 'packages' / name
    folder.mkdir(parents=True, exist_ok=True)
    data = {'name': '@lalapay/'+name, 'private': True, 'version':'0.0.0', 'type':'module', 'exports':{'.':'./src/index.ts'}}
    if name == 'design-system':
        data['exports']['./styles.css'] = './src/styles.css'
        data['dependencies'] = {'react':'19.2.8','@lalapay/shared-utils':'0.0.0'}
    (folder/'package.json').write_text(json.dumps(data,indent=2)+'\n', encoding='utf-8')
for index, name in enumerate(['agent-portal', 'backoffice', 'saas-admin', 'iframe-checkout']):
    folder = root/'apps'/name
    (folder/'src').mkdir(parents=True,exist_ok=True)
    data={'name':'@lalapay/'+name,'private':True,'version':'0.0.0','type':'module',
          'scripts':{'dev':f'vite --host 127.0.0.1 --port {4310+index} --strictPort', 'build':'vite build'},
          'dependencies':{'@lalapay/design-system':'0.0.0','@lalapay/shared-utils':'0.0.0','@lalapay/api-client':'0.0.0','@lalapay/realtime-client':'0.0.0','react':'19.2.8','react-dom':'19.2.8'}}
    (folder/'package.json').write_text(json.dumps(data,indent=2)+'\n', encoding='utf-8')
    title = {'agent-portal':'Agent portal','backoffice':'Tenant backoffice','saas-admin':'SaaS administration','iframe-checkout':'Checkout'}[name]
    (folder/'index.html').write_text(f'<!doctype html>\n<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/><meta name="referrer" content="no-referrer"/><title>LalaPay · {title}</title></head><body><div id="root"></div><script type="module" src="/src/main.tsx"></script></body></html>\n', encoding='utf-8')
    (folder/'vite.config.ts').write_text("import { defineConfig } from 'vite';\nexport default defineConfig({build:{manifest:true,target:'es2022'},server:{host:'127.0.0.1',strictPort:true}});\n", encoding="utf-8")

