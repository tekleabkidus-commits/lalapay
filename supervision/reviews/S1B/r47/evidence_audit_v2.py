"""Correct B's initial count: 245 run-input blobs plus 15 preserved A58 handoffs."""
from pathlib import Path
p=Path(__file__).resolve().parent/'evidence_audit.py'
s=p.read_text(encoding='utf-8')
s=s.replace('assert len(blobs)==245','assert len(blobs)==260')
s=s.replace('helpers={};total=0','helpers={};total=0;used=set()')
s=s.replace(" actual={x['path']:x['sha256'] for x in inputs}"," used.update(x['sha256'] for x in inputs+m.get('extra_inputs',[]))\n actual={x['path']:x['sha256'] for x in inputs}")
s=s.replace("assert len(continuity['live'])==15","assert len(continuity['live'])==15\nassert len(used)==245 and set(blobs)-used=={x['before_sha256'] for x in continuity['live']}")
s=s.replace("'unique_verified_blobs':245","'unique_verified_blobs':260,'run_input_blobs':245,'prior_handoff_blobs':15")
s=s.replace("'blobs':245","'blobs':260")
exec(compile(s,str(p)+' [corrected accounting]', 'exec'))
