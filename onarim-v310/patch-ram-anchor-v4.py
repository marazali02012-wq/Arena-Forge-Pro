#!/usr/bin/env python3
"""M04 local label ownership, edge-aware pre-impact caption and grounded ram atlas; no combat changes."""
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
("  const pos=t?af285Pos(t):c;\n  af285FxFrame(name,frame,pos.x,pos.y+2,(pos.px||c.px)*sc,1,f.team==='enemy');","  const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);\n  af285FxFrame(name,frame,pos.x,pos.y+2,(pos.px||c.px)*sc,1,f.team==='enemy');"),
("  const half=ctx.measureText(text).width*.5+6;\n  const labelX=f.card==='af37_kilicli_asker'?pos.x-(f.team==='ally'?1:-1)*Math.max(half+12,pos.px*.95):pos.x;\n  const x=Math.max(half,Math.min(W-half,labelX));\n  ctx.fillStyle='rgba(9,14,22,.78)';","  const half=ctx.measureText(text).width*.5+6;\n  const ram=f.card==='afn_sicrayan_kocbasi';\n  if(ram){\n    const fade=Math.max(0,Math.min(1,(.86-p*f.life)/.18));\n    if(fade<=0)return;\n    ctx.globalAlpha*=fade;\n  }\n  let back=0;\n  if(ram&&f.lane===0){\n    const origin=af285At(f.lane,f.x0).x,preferred=f.team==='enemy'?1:-1;\n    const distance=half+pos.px*.55+6;\n    const room=preferred>0?W-origin:origin;\n    const side=room>=distance+half+4?preferred:-preferred;\n    back=side*distance;\n  }\n  const labelX=f.card==='af37_kilicli_asker'?pos.x-(f.team==='ally'?1:-1)*Math.max(half+12,pos.px*.95):pos.x;\n  const x=Math.max(half,Math.min(W-half,labelX+back));\n  if(ram&&f.lane===0){\n    const r={team:f.team,left:x-half,right:x+half,top:y-size-2,bottom:y+2};\n    if(af310RamCaptionRects.some(q=>q.team===r.team&&q.left<r.right+3&&q.right>r.left-3&&q.top<r.bottom+3&&q.bottom>r.top-3))return;\n    af310RamCaptionRects.push(r);\n  }\n  ctx.fillStyle='rgba(9,14,22,.78)';"),
("function af285Draw(){","const af310RamCaptionRects=[];\nfunction af285Draw(){\n  af310RamCaptionRects.length=0;")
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
