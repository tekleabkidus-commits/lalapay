from pathlib import Path
own=Path(__file__).resolve().parent
for before,after in [('capture_deposit_015.py','capture_withdrawal_017.py'),('run_deposit_015.py','run_withdrawal_017.py'),('run_deposit_probes_015.py','run_withdrawal_probes_017.py')]:
 text=(own/before).read_text(encoding='utf-8').replace('review-015','review-017').replace('review-014/snapshot','review-016/snapshot').replace('review-014/npm-cache','review-015/npm-cache').replace('S2A-REQ-015','S2A-REQ-017').replace('REQ015/','REQ017/').replace('REQ014/','REQ016/').replace('1817c7c7990fc3c95377246fb7c768e50818b56118d64e993665fb6fb37981b8','bed17e3905fda9cad7ec8f2b3e9cd2647afb7d1efb2bb2e637b4742477ec71d3')
 target=own/after;assert not target.exists();target.write_text(text,encoding='utf-8')
