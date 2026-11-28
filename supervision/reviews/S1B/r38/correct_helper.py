from pathlib import Path
import json,hashlib,difflib
R=Path(__file__).resolve().parent;original=R/'independent_controls.py';old=original.read_text();assert old.count('execute_catalog_reconciliation')==1
new=old.replace('execute_catalog_reconciliation','execute_catalog_recovery');target=R/'independent_controls_corrected.py';assert not target.exists();target.write_text(new,encoding='utf-8')
(R/'B-helper-correction.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='retained_B_initial',tofile='B_corrected')),encoding='utf-8')
(R/'B-helper-correction.json').write_text(json.dumps({'initial_helper_sha256':hashlib.sha256(original.read_bytes()).hexdigest(),'initial_failure_log':'logs/independent_controls.log','cause':'B helper used nonexistent execute_catalog_reconciliation instead of actual execute_catalog_recovery; no candidate defect.','only_change':'executor attribute name','failed_helper_and_log_retained':True,'candidate_changes':False},indent=2)+'\n',encoding='utf-8')
print('Retained B helper AttributeError and corrected only executor name in a separate helper.')
