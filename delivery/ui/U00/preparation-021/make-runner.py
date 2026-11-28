from pathlib import Path
OUT=Path(__file__).resolve().parent
body=(OUT.parent/'preparation-017/run-prototype.py').read_text().replace('ten new withdrawal-dialog','four document-title').replace('017','021').replace('withdrawal-dialog-021','document-title-021').replace('4988','4996')
body=body.replace("test=work/'tests/browser/withdrawal-dialogs.spec.ts';test.write_text(test.read_text().replace('127.0.0.1:4320','127.0.0.1:4996'),encoding='utf-8')","test=work/'tests/browser/document-title.spec.ts';test.write_text(test.read_text().replace('127.0.0.1:4320','127.0.0.1:4996').replace('artifactPort=4310','artifactPort=4992'),encoding='utf-8')")
body=body.replace("testMatch:'withdrawal-dialogs.spec.ts'","testMatch:'document-title.spec.ts'")
body=body.replace("webServer:[{command:'node tools/serve-dialog-harness.mjs'","webServer:[...['agent-portal','backoffice','saas-admin','iframe-checkout'].map((app,index)=>({command:`node tools/serve-artifacts.mjs ${app} ${4992+index}`,url:`http://127.0.0.1:${4992+index}`,reuseExistingServer:false})),{command:'node tools/serve-dialog-harness.mjs'")
body=body.replace('Ten new withdrawal-dialog cases only; no default full suite or source-owner acceptance','Four title cases against built apps and runtime actual-App harness only; no default full suite or source-owner acceptance')
(OUT/'run-prototype.py').write_text(body,encoding='utf-8')
print('Prepared isolated4992–4996prototype;four selected title cases')
