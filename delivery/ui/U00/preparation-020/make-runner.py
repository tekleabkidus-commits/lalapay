from pathlib import Path
OUT=Path(__file__).resolve().parent
body=(OUT.parent/'preparation-017/run-prototype.py').read_text().replace('ten new withdrawal-dialog','thirteen new frozen-dialog and two corrected withdrawal-copy').replace('017','020').replace('withdrawal-dialog-020','frozen-dialog-020').replace('4988','4991')
body=body.replace("test=work/'tests/browser/withdrawal-dialogs.spec.ts';test.write_text(test.read_text().replace('127.0.0.1:4320','127.0.0.1:4991'),encoding='utf-8')","for rel in ['tests/browser/withdrawal-dialogs.spec.ts','tests/browser/frozen-dialogs.spec.ts']:\n test=work/rel;test.write_text(test.read_text().replace('127.0.0.1:4320','127.0.0.1:4991'),encoding='utf-8')")
body=body.replace("testMatch:'withdrawal-dialogs.spec.ts',workers:1","testMatch:['frozen-dialogs.spec.ts','withdrawal-dialogs.spec.ts'],grep:/frozen|method copy change/,workers:1")
body=body.replace('Ten new withdrawal-dialog cases only; no default full suite or source-owner acceptance','Thirteen new frozen-dialog plus two corrected withdrawal-copy cases only; no default full suite or source-owner acceptance')
(OUT/'run-prototype.py').write_text(body,encoding='utf-8')
print('Prepared isolated4991prototype;15 selected cases expected')
