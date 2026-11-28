from pathlib import Path
own=Path(__file__).resolve().parent
for before,after in [('capture_withdrawal_017.py','capture_method_repair_018.py'),('run_withdrawal_017.py','run_method_repair_018.py'),('run_withdrawal_probes_017.py','run_method_probes_018.py')]:
 text=(own/before).read_text(encoding='utf-8').replace("out=own/'review-017'","out=own/'retest-018'").replace('review-016/snapshot','review-017/snapshot').replace('review-015/npm-cache','review-017/npm-cache').replace('S2A-REQ-017','S2A-REQ-018').replace('REQ017/','REQ018/').replace('REQ016/','REQ017/').replace('bed17e3905fda9cad7ec8f2b3e9cd2647afb7d1efb2bb2e637b4742477ec71d3','852bcf3ff05857eaad7f339b09b17fcd3161be06245e21faeef7f1b509eafd9e')
 target=own/after;assert not target.exists();target.write_text(text,encoding='utf-8')
