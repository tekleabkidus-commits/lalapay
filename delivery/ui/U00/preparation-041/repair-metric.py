from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;live=ROOT/'frontend/packages/design-system/src/primitives.tsx';target=OUT/'draft/packages/design-system/src/primitives.tsx'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(live)=='1efe5201959eea7b9d35f5d9511cd6c78615f99f9907b4a50ecfef21f49cf365' and not target.exists()
old=live.read_bytes();before=b"  const t=useComponentText();const valid = (state === 'AVAILABLE' || state === 'STALE') && amount !== null;"
after=b"  const t=useComponentText();const hasAsOf=typeof asOf==='string' && asOf.trim().length>0;\r\n  const valid=amount!==null && (state==='AVAILABLE' || (state==='STALE' && hasAsOf));"
assert old.count(before)==1
new=old.replace(before,after).replace(b"{state === 'STALE' && <StatusBadge",b"{valid && state === 'STALE' && <StatusBadge",1).replace(b'{asOf && <p className="hint">{asOf}</p>}',b'{hasAsOf && <p className="hint">{asOf}</p>}',1)
assert new!=old and new.count(b'hasAsOf')==3
target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(new)
(OUT/'REPAIR-PREPARATION.json').write_text(json.dumps({'beforeSha256':sha(live),'afterSha256':sha(target),'changedPath':'packages/design-system/src/primitives.tsx','change':'Require nonblank string observation context for stale value; stale badge only with retained value; avoid rendering malformed/blank context. Existing valid formatting/source truth remains caller-owned.','beforeCRLF':old.count(b'\r\n'),'afterCRLF':new.count(b'\r\n'),'otherBytes':'Three exact bounded substitutions; rest unchanged','livePrimitiveStillUnchanged':sha(live)},indent=2)+'\n',encoding='utf-8');print(json.dumps({'draftPrimitiveSha256':sha(target),'livePrimitiveSha256':sha(live)}))
