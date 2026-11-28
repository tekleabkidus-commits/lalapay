from pathlib import Path
OUT=Path(__file__).resolve().parent
body=(OUT.parent/'preparation-015/run-prototype.py').read_text().replace('deposit-dialog-015','withdrawal-dialog-017').replace('deposit-dialogs.spec.ts','withdrawal-dialogs.spec.ts').replace('4986','4988').replace('015 is new preparation','017 is new preparation').replace('eight new deposit-dialog','ten new withdrawal-dialog').replace('Eight new deposit-dialog','Ten new withdrawal-dialog')
(OUT/'run-prototype.py').write_text(body,encoding='utf-8')
print('Prepared017 isolated prototype runner.')
