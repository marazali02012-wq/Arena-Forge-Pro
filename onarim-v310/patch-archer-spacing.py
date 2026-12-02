#!/usr/bin/env python3
"""M03 isolated render-only candidate; never modifies input."""
import hashlib, sys
from pathlib import Path

src, dst = map(Path, sys.argv[1:])
assert src.resolve() != dst.resolve()
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "e11d23abaac46250a2c6dd62e3be0afdbb873199a3189bd7186dc7f5fe742b37"
s = raw.decode("utf-8")
helper = """// M03 isolated candidate: rear archer visual offset; no simulation coordinates changed.
function af310ArcherVisualDX(u,px){
  if(!playing||!u||u._afBattleGhost||u.hp<=0||u.heroType!=='af37_orman_okcu'||!u._af214GroupMember||u._afSkeletonCloneSide!==1||!u._af290Group)return 0;
  const front=units.find(v=>v!==u&&v.hp>0&&v.heroType===u.heroType&&v.team===u.team&&v.lane===u.lane&&v._af290Group===u._af290Group&&v._afSkeletonCloneSide===-1);
  if(!front)return 0;
  const dir=u.team==='enemy'?-1:1;
  const x=laneX(u.x),gap=dir*(laneX(front.x)-x);
  const need=Math.max(0,Math.min(px*.50,px*.42-gap));
  const room=dir===1?x-laneX(.005):laneX(.995)-x;
  return -dir*Math.min(need,Math.max(0,room));
}
"""
edits=[
("function af320DrawHeroLegacy(u){",helper+"function af320DrawHeroLegacy(u){"),
("const x=laneX(u.x),px=af320BodyPx(R,u.lane),y=","const px=af320BodyPx(R,u.lane),x=laneX(u.x)+af310ArcherVisualDX(u,px),y="),
("const px=af320BodyPx(R,u.lane)*(u._af205Boss?1.32:1),x=laneX(u.x)+af285PoseDX(u,px),k2=px/C.h;",
"const px=af320BodyPx(R,u.lane)*(u._af205Boss?1.32:1),x=laneX(u.x)+af285PoseDX(u,px)+af310ArcherVisualDX(u,px),k2=px/C.h;")
]
for old,new in edits:
    assert s.count(old)==1, old
    s=s.replace(old,new,1)
back=s
for old,new in reversed(edits):
    assert back.count(new)==1
    back=back.replace(new,old,1)
assert back.encode("utf-8")==raw
dst.write_bytes(s.encode("utf-8"))
print("M03_RENDER_ONLY_REVERSE_DIFF_PASS",hashlib.sha256(dst.read_bytes()).hexdigest())
