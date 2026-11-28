from pathlib import Path
own=Path(__file__).resolve().parent
edits=[('capture_child_copy_014.py','capture_deposit_015.py'),('run_child_copy_014.py','run_deposit_015.py'),('run_child_probes_014.py','run_deposit_probes_015.py')]
for before,after in edits:
 text=(own/before).read_text(encoding='utf-8')
 text=text.replace('review-014','review-015').replace('review-013','review-014').replace('S2A-REQ-014','S2A-REQ-015').replace('REQ014/','REQ015/').replace('REQ013/','REQ014/')
 text=text.replace('2ac88a106e5bf2bce6e26742d41d5c3a9d98dd2769662866471b8a148e5a1ab5','1817c7c7990fc3c95377246fb7c768e50818b56118d64e993665fb6fb37981b8')
 target=own/after;assert not target.exists();target.write_text(text,encoding='utf-8')
