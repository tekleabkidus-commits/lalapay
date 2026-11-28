from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;p=OUT/'draft/tests/browser/metric-context.spec.ts'
old=p.read_bytes();before=b'for(const asOf of [null,';after=b'for(const asOf of [undefined,null,'
assert old.count(before)==1 and not (OUT/'PROBE-EXTENSION.json').exists()
p.write_bytes(old.replace(before,after))
(OUT/'PROBE-EXTENSION.json').write_text(json.dumps({'path':'tests/browser/metric-context.spec.ts','beforeSha256':hashlib.sha256(old).hexdigest(),'afterSha256':hashlib.sha256(p.read_bytes()).hexdigest(),'change':'One literal undefined case added before null to explicitly exercise the absent optional prop, after original9 probes passed on fixed primitive. No assertion/production/harness change.','lineEndingsUnchanged':old.count(b'\r\n')==p.read_bytes().count(b'\r\n')},indent=2)+'\n',encoding='utf-8');print('One absent-observation case added; original baseline and first fixed9PASS preserved.')
