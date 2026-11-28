"""Preserve B's exact probe and adapt only its filesystem bindings for author reproduction."""
from pathlib import Path
base=Path(__file__).resolve().parent;original=base/'probes/ignore_bypass_original.py'
source=original.read_text();old="R=Path(__file__).resolve().parents[1];W=R/'packet';sys.path.insert(0,str(W/'application/tooling/security'))"
assert old in source
source=source.replace(old,"R=Path(__file__).resolve().parents[1]/sys.argv[1];W=Path(__file__).resolve().parents[3];R.mkdir();sys.path.insert(0,str(W/'application/tooling/security'))")
target=base/'probes/ignore_bypass.py';assert not target.exists();target.write_text(source,encoding='utf-8')
print('Only root/output binding line adapted; exact original retained.')
