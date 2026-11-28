from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent;created=[]
for name in ('bootstrap/cache','storage/logs','storage/framework/cache','storage/framework/views','storage/framework/sessions','storage/framework/testing','storage/app/private'):
 p=R/'application'/name;existed=p.exists();p.mkdir(parents=True,exist_ok=True);created.append({'path':'application/'+name,'already_existed':existed})
log=R/'logs/full-regression.log';p=R/'runtime-directory-correction.json';assert not p.exists();p.write_text(json.dumps({'reason':'Isolated B copy had no generated bootstrap/cache; initial suite could not boot. Required writable runtime directories created only under B. Candidate source remains unchanged.','retained_failed_raw_log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),'initial_result':'341 tests,2037 assertions,44 errors,2 failures,2 warnings; exit2','directories':created},indent=2)+'\n',encoding='utf-8');print('B runtime directories prepared; initial raw failure retained.')
