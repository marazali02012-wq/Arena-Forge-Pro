#!/usr/bin/env python3
"""M04 local label ownership and grounded ram atlas only; no combat changes."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
assert src.resolve()!=dst.resolve()
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="cb4c65d1fbb67e1ef5b0111823914870ca0ed67cbc5bdd9d38fc5e2f2a6900fd"
s=raw.decode("utf-8")
edits=[
("function af285Emit(k,u,o){","const af310RamLabelOwners=new WeakMap();\nfunction af285Emit(k,u,o){"),
("  af285Fx.push(f);\n  return f;","  if(k==='label'&&u?.heroType==='afn_sicrayan_kocbasi')af310RamLabelOwners.set(f,u);\n  af285Fx.push(f);\n  return f;"),
("  const u=units.find(v=>v&&v.heroType===f.card&&v.team===f.team&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.03);","  const owner=af310RamLabelOwners.get(f);\n  const u=owner?(owner.hp>0&&units.includes(owner)?owner:null):units.find(v=>v&&v.heroType===f.card&&v.team===f.team&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.03);"),
("  const pos=t?af285Pos(t):c;\n  af285FxFrame(name,frame,pos.x,pos.y+2,(pos.px||c.px)*sc,1,f.team==='enemy');","  const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);\n  af285FxFrame(name,frame,pos.x,pos.y+2,(pos.px||c.px)*sc,1,f.team==='enemy');")
]
for old,new in edits:
    assert s.count(old)==1,old
    s=s.replace(old,new,1)
back=s
for old,new in reversed(edits):
    assert back.count(new)==1,new
    back=back.replace(new,old,1)
assert back.encode("utf-8")==raw
dst.write_bytes(s.encode("utf-8"))
print("M04_RENDER_ONLY_REVERSE_DIFF_PASS",hashlib.sha256(dst.read_bytes()).hexdigest())
