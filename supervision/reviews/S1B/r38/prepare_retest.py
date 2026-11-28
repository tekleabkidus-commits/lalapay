from pathlib import Path
import difflib,hashlib,json
R=Path(__file__).resolve().parent;source=R/'original_copy_callback_counterexample.py';original=source.read_text()
old="""t=threading.Thread(target=assess);t.start();assert entered.wait(1)
blocked=t.is_alive();assert blocked and out==[] and any(x['name']=='_obj' and x['source']=='result=value.copy()' for x in stacks)
release.set();t.join(3);assert not t.is_alive() and out==['CATALOG_PUBLIC_SCHEMA_INVALID']"""
new="""t=threading.Thread(target=assess);t.start()
try:
 t.join(1);blocked=t.is_alive();callback_entered=entered.is_set()
finally:
 release.set();t.join(3)
assert not t.is_alive() and out==['CATALOG_PUBLIC_SCHEMA_INVALID']
assert not blocked and not callback_entered and key.calls==0 and stacks==[]"""
assert original.count(old)==1
retest=original.replace(old,new).replace("'scope':'Actual Python builtin dictionary copy behavior with bounded synthetic callback; no I/O or runtime effects'","'scope':'Exact original bounded callback input with repair expectations: rejection before callback, zero equality, empty candidate stack; no I/O or runtime effects'")
(R/'copy_callback_retest.py').write_text(retest,encoding='utf-8')
(R/'callback-retest.diff').write_text(''.join(difflib.unified_diff(original.splitlines(True),retest.splitlines(True),fromfile='r37/copy_callback_counterexample.py',tofile='r38/copy_callback_retest.py')),encoding='utf-8')
assert source.read_bytes()==(R.parent/'r37/copy_callback_counterexample.py').read_bytes()
assert (R/'dictionary_copy_probe.py').read_bytes()==(R.parent/'r37/dictionary_copy_probe.py').read_bytes()
(R/'probe-origins.json').write_text(json.dumps({n:hashlib.sha256((R.parent/'r37'/n).read_bytes()).hexdigest() for n in ['dictionary_copy_probe.py','copy_callback_counterexample.py']},indent=2)+'\n',encoding='utf-8')
print('Exact original inputs retained; bounded callback expectations changed for repair and diff recorded.')
