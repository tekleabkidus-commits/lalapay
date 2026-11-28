from pathlib import Path
OUT=Path(__file__).resolve().parent
body=(OUT.parent/'preparation-014/run-prototype.py').read_text()
body=body.replace('child-copy-014','deposit-dialog-015').replace('child-copy.spec.ts','deposit-dialogs.spec.ts').replace('4984','4986')
body=body.replace("baseline='--baseline' in sys.argv;", "assert '--baseline' not in sys.argv,'015 is new preparation; no original-source baseline is claimed'\nbaseline=False;")
body=body.replace('Run one original-source regression or eight changed-draft cases in isolation.','Run eight new deposit-dialog cases in an isolated draft; no baseline claim.')
body=body.replace('Baseline executes only original-source local-expansion result regression; prototype executes eight new draft cases only','Eight new deposit-dialog cases only; no default full suite or source-owner acceptance')
(OUT/'run-prototype.py').write_text(body,encoding='utf-8')
print('Prepared isolated015 prototype runner.')
