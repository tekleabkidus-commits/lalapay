from pathlib import Path
import difflib
own=Path(__file__).resolve().parent;out=own/'retest-018';work=out/'frontend';(work/'reviewer-fallback-tests-02').mkdir()
before=(work/'reviewer-fallback-tests/fallback.spec.ts').read_text(encoding='utf-8')
after=before.replace('actual empty and blank copy fallback resets only material method changes','actual empty fallback and explicit blank method reset only material changes').replace("for(const copy of [{},{bank:''},{bank:'Bank transfer',resultLabel:'Current result label'},{}])","for(const copy of [{},{bank:'Bank transfer',resultLabel:'Current result label'},{}])")
assert before!=after
(work/'reviewer-fallback-tests-02/fallback.spec.ts').write_text(after,encoding='utf-8')
(out/'FALLBACK-PROBE-CORRECTION.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='first/fallback.spec.ts',tofile='second/fallback.spec.ts')),encoding='utf-8')
config=(work/'reviewer.fallback.config.ts').read_text(encoding='utf-8').replace('./reviewer-fallback-tests','./reviewer-fallback-tests-02').replace('independent-fallback-probes','independent-fallback-probes-02')
(work/'reviewer.fallback.02.config.ts').write_text(config,encoding='utf-8')
script=(own/'run_fallback_probes_018.py').read_text(encoding='utf-8').replace("logs=out/'independent-fallback-probes'","logs=out/'independent-fallback-probes-02'").replace('--config=reviewer.fallback.config.ts','--config=reviewer.fallback.02.config.ts')
target=own/'run_fallback_probes_018_02.py';assert not target.exists();target.write_text(script,encoding='utf-8')
