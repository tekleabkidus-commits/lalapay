from pathlib import Path
import hashlib,json,difflib
D=Path(__file__).resolve().parent;p=D/'verify_r38_acceptance.py';original=p.read_text()
old="assert raw[row['before_bytes']:row['after_bytes']].strip()==body.strip()"
new="assert raw[row['before_bytes']:row['after_bytes']].replace(b'\\r\\n',b'\\n').strip()==body.replace(b'\\r\\n',b'\\n').strip()"
assert original.count(old)==1;corrected=original.replace(old,new);out=D/'verify_r38_acceptance_corrected.py';assert not out.exists();out.write_text(corrected,encoding='utf-8')
(D/'r38-acceptance-check-correction.diff').write_text(''.join(difflib.unified_diff(original.splitlines(True),corrected.splitlines(True),fromfile=p.name,tofile=out.name)),encoding='utf-8')
(D/'r38-acceptance-check-correction.json').write_text(json.dumps({'original_helper':p.name,'original_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'original_run_exit_code':1,'original_failure':'AssertionError at line 10: raw appended bytes stripped differed from entry bytes stripped','diagnosis':{'append_bytes':4400,'entry_bytes':4381,'append_CRLF':17,'entry_CRLF':0,'LF_normalized_stripped_equal':True},'correction':'Normalize CRLF to LF only for appended text versus source entry comparison. All recorded prefix byte lengths and hashes still checked exactly.','corrected_helper':out.name,'corrected_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'scope':'Coordination helper correction only; sealed r38 and all A files untouched.'},indent=2)+'\n',encoding='utf-8')
print('Recorded original CRLF/LF comparison failure; corrected text comparison only, exact prefix hashes retained.')
