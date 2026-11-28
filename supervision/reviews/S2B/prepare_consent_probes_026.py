from pathlib import Path
import shutil,json,hashlib
own=Path(__file__).resolve().parent;before=own/'review-024/frontend';out=own/'retest-026';work=out/'frontend';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();copied=[]
for rel in ['reviewer-harness/index.html','reviewer-harness/main.tsx','reviewer-tests/onbehalf.spec.ts','reviewer-tests/notice-repair.spec.ts','reviewer-serve.mjs','reviewer-manual.mjs','reviewer.notice.config.ts']:
 p=work/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(before/rel,p);assert sha(p)==sha(before/rel);copied.append({'path':rel,'sha256':sha(p),'byte_identical_B024':True})
# The original13 usable cases are rerun unchanged. The2 known heading-selector errors
# are instead selected from the byte-identical corrected B024 notice-only file.
config=(before/'reviewer.playwright.config.ts').read_text(encoding='utf-8').replace("testDir:'./reviewer-tests',","testDir:'./reviewer-tests',testMatch:'onbehalf.spec.ts',grepInvert:/changed and restored (dualTitle|singleTitle)/,")
(work/'reviewer.playwright.config.ts').write_text(config,encoding='utf-8')
(out/'B024-PROBE-REUSE.json').write_text(json.dumps({'copied':copied,'original_selection':'13 usable unchanged original cases; two known heading-role selector failures excluded','notice_selection':'2 unchanged corrected B024 notice cases','source_mutation':'NONE','harness_title_qualification':'B024 labels intentionally retained in byte-identical reviewer harness and drafts; source under test is immutable026'},indent=2)+'\n',encoding='utf-8')
for source,target in [('run_onbehalf_probes_024.py','run_consent_probes_026.py'),('run_notice_probe_repair_024.py','run_consent_notice_026.py')]:
 s=(own/source).read_text(encoding='utf-8').replace("out=own/'review-024'","out=own/'retest-026'");assert not (own/target).exists();(own/target).write_text(s,encoding='utf-8')
