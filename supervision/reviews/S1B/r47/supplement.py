from pathlib import Path
import csv,hashlib,json
R=Path(__file__).resolve().parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
name='reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';base=P/'implementation-playbook-1.0.1';catalog={x['path']:x for x in csv.DictReader((base/'PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
assert sha(base/name)==catalog[name]['sha256'];out=R/'reviewed-sources';out.mkdir();(out/'api09.md').write_bytes((base/name).read_bytes())
result={'source_path':'implementation-playbook-1.0.1/'+name,'source_sha256':sha(base/name),'copy':'reviewed-sources/api09.md','approved_inventory_join':True,'purpose':'Confirm new TENANT_MISMATCH 403/nonretryable/S catalog row; full security-event implementation remains pending.'}
(R/'supplement.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result))
