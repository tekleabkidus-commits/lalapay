"""Actual native stdin finding format and safe stream projection; never-issued synthetic content only."""
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'application/tooling/security'))
from scan_gates import gitleaks_tool,guarded_secret_command,run_command,save
out=BASE/'stdin-controls'/sys.argv[1];out.mkdir(parents=True)
scanner=gitleaks_tool(ROOT,out)
seed='gh'+'p_'+hashlib.sha256(b'S1A never issued SCN049-F02 stream projection control').hexdigest()[:36]
content=('synthetic = "'+seed+'"\n').encode();digest=hashlib.sha256(content).hexdigest()
result=guarded_secret_command(scanner,['stdin'],out,[out],out,'guarded-stdin',input_bytes=content)
argv=json.loads((out/'guarded-stdin.command.json').read_bytes())['argv']
code,raw,_=run_command(argv,out,out,'native-format',private=True,input_bytes=content)
native=json.loads(raw);assert code==20 and len(native)==1
safe=[{key:row[key] for key in ('RuleID','File','StartLine')} for row in native]
assert safe==[{'RuleID':'github-pat','File':'','StartLine':1}]
record={'native_exit':code,'native_safe_fields':safe,'stdin_sha256':digest,'interpreted':result,
        'scope':'Real scanner on synthetic stdin; line belongs to the hashed input stream, not a filesystem file.'}
assert seed not in json.dumps(record);save(out/'result.json',record)
print(json.dumps(record,indent=2))
assert result.get('scanner_exit_code')==20 and result.get('finding_count')==1 and result['findings'][0].get('stream_sha256')==digest,'Valid native stdin finding must retain safe evidence and its actual stream identity.'
