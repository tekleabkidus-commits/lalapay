from pathlib import Path
import sys,json,hashlib
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'application/tooling/migrations'))
import migration_lint as ml
import foundation_sql as fs
from test_migration_lint import meta
checks=[]
def reject(name,sql,change=None):
 m=meta(sql)
 if change:change(m)
 errors=ml.lint(sql,m);checks.append({'name':name,'rejected':bool(errors),'rules':sorted({x['rule'] for x in errors})});assert errors,name
for column in ('id','tenant_id','event_id','event_type','schema_version','resource_type','resource_id','resource_version','payload','created_at'):
 reject('outbox-omit-'+column,fs.OUTBOX.replace('NEW.'+column,'OLD.'+column))
for role in ('PUBLIC','app_ro','fixture_loader'):
 reject('widen-role-'+role,'GRANT SELECT, INSERT ON TABLE public.outbox_messages TO '+role+';')
for privilege in ('UPDATE','DELETE','TRUNCATE','ALL'):
 reject('widen-privilege-'+privilege,'GRANT '+privilege+' ON TABLE public.audit_events TO app_rw;')
for text in fs.exact_statements():
 reject('nontransactional-'+hashlib.sha256(text.encode()).hexdigest()[:8],text,lambda m:m.update(transactional=False))
for call in ('now(1)','gen_random_uuid(1)','pg_sleep(1)','public.now()','dangerous()'):
 reject('default-'+call,'CREATE TABLE IF NOT EXISTS audit_events (created_at TIMESTAMPTZ DEFAULT '+call+');')
reject('purge-nonpublished',fs.OUTBOX.replace("OLD.status = ''PUBLISHED''","OLD.status = ''PENDING''"))
out=R/'independent-schema-results.json';assert not out.exists();out.write_text(json.dumps({'status':'PASS_STATIC_NEGATIVES','cases':checks,'scope':'In-memory linter calls only; no PostgreSQL syntax/execution/privilege assertion'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','negative_cases':len(checks)}))
