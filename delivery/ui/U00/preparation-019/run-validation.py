from pathlib import Path
import datetime,hashlib,json,subprocess,sys
OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');dest=OUT/f'validation-{stamp}';dest.mkdir()
script=OUT/'build-reconciliation.py';before=sha(script)
start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run([sys.executable,'-X','utf8',str(script)],capture_output=True)
(dest/'stdout.log').write_bytes(r.stdout);(dest/'stderr.log').write_bytes(r.stderr)
(dest/'RESULT.json').write_text(json.dumps({'command':[sys.executable,'-X','utf8',str(script)],'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':r.returncode,'scriptSha256':before,'scriptUnchanged':sha(script)==before,'stdoutSha256':sha(dest/'stdout.log'),'stderrSha256':sha(dest/'stderr.log'),'validationSha256':sha(OUT/'VALIDATION.json') if r.returncode==0 else None,'boundary':'Source identities/fact anchors only; no software or independent semantic acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'evidence':str(dest),'exitCode':r.returncode}));print(r.stdout.decode('utf-8','replace'));sys.exit(r.returncode)
