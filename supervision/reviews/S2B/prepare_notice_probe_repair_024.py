from pathlib import Path
import shutil,json,hashlib
own=Path(__file__).resolve().parent;out=own/'review-024';work=out/'frontend';history=out/'reviewer-selector-error';history.mkdir()
for rel in ['reviewer-tests/onbehalf.spec.ts','reviewer.playwright.config.ts']:shutil.copyfile(work/rel,history/Path(rel).name)
(history/'EXPLANATION.md').write_text('The first15 B probes yielded8passes,5true action-title consent failures, and2reviewer selector failures. The latter expected Notice title text to have a heading role; the observed component uses strong. Those2 stopped before recording transitions. A separately named test/config changes only that assertion to getByText and selects dualTitle/singleTitle. Original test/config/raw/traces remain. No submitted source is changed.\n',encoding='utf-8')
source=(work/'reviewer-tests/onbehalf.spec.ts').read_text(encoding='utf-8');updated=source.replace("dialog(page).getByRole('heading',{name:value,exact:true})","dialog(page).getByText(value,{exact:true})");assert source!=updated
(work/'reviewer-tests/notice-repair.spec.ts').write_text(updated,encoding='utf-8')
config=(work/'reviewer.playwright.config.ts').read_text(encoding='utf-8').replace("testDir:'./reviewer-tests',","testDir:'./reviewer-tests',testMatch:'notice-repair.spec.ts',grep:/changed and restored (dualTitle|singleTitle)/,").replace('../independent-probes/','../independent-probes-notice-02/')
(work/'reviewer.notice.config.ts').write_text(config,encoding='utf-8');script=(own/'run_onbehalf_probes_024.py').read_text(encoding='utf-8').replace("out/'independent-probes'","out/'independent-probes-notice-02'").replace('--config=reviewer.playwright.config.ts','--config=reviewer.notice.config.ts');(own/'run_notice_probe_repair_024.py').write_text(script,encoding='utf-8')
supp=json.loads((own/'review-017/SUPPLEMENTAL-CONSENT-SOURCE.json').read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest()
for r in supp:
 data=(own/'review-017/governing-source'/r['path']).read_bytes();assert sha(data)==r['sha256'];p=out/'governing-source'/r['path'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
(out/'SUPPLEMENTAL-CONSENT-SOURCE.json').write_text(json.dumps({'prior_frozen_origin':'review-017/governing-source','qualification':'Supplemental governing source bytes outside905packet, matched to previously frozen source hashes; no source mutation or new implementation acceptance.','records':supp},indent=2)+'\n',encoding='utf-8')
