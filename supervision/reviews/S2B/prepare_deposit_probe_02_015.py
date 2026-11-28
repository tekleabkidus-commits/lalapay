from pathlib import Path
import shutil,difflib
own=Path(__file__).resolve().parent;out=own/'review-015';work=out/'frontend';failure=out/'probe-first-inputs';failure.mkdir()
for rel in ['reviewer-tests/deposit.spec.ts','reviewer.playwright.config.ts','reviewer-harness/main.tsx','reviewer-harness/index.html','reviewer-serve.mjs']:
 p=failure/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
p=work/'reviewer-tests/deposit.spec.ts';before=p.read_text(encoding='utf-8');old="await expect(check).toBeDisabled();await button.dispatchEvent('click');";new="await expect(check).toBeDisabled();await d.getByRole('button',{name:'Checking result…',exact:true}).dispatchEvent('click');";assert before.count(old)==1;after=before.replace(old,new);p.write_text(after,encoding='utf-8')
(out/'PROBE-LOCATOR-CORRECTION.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='first-busy-button-locator',tofile='correct-current-busy-label')),encoding='utf-8')
config=(work/'reviewer.playwright.config.ts').read_text(encoding='utf-8').replace('../independent-probes/','../independent-probes-02/');(work/'reviewer02.playwright.config.ts').write_text(config,encoding='utf-8')
runner=(own/'run_deposit_probes_015.py').read_text(encoding='utf-8').replace("'independent-probes'","'independent-probes-02'").replace("'--config=reviewer.playwright.config.ts'","'--config=reviewer02.playwright.config.ts','--grep=shared editable identity'");(own/'run_deposit_probe_02_015.py').write_text(runner,encoding='utf-8')
