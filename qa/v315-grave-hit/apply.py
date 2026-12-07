#!/usr/bin/env python3
"""Presentation-only candidate, gated to the exact V315 Play AAB HTML."""
import hashlib, sys
from pathlib import Path
source, dest = map(Path, sys.argv[1:])
data = source.read_bytes()
assert hashlib.sha256(data).hexdigest() == '109c5cd7d338494d105b4822da9a573886b606b9e163f1967a9a417a948c5fd2'
def change(old, new):
    global data
    a,b=old.encode(),new.encode()
    assert data.count(a)==1,(old[:100],data.count(a))
    data=data.replace(a,b,1)
change(
"    if(f.grave){if(f.life>0)af311DrawGrave(f,x,y,a);continue;}",
"    if(f.grave)continue; // visible separate ground-marker pass; life is decremented here only")
change("function drawFallenUnits(dt){",
"""// Draw markers above unit artwork so a winning minion cannot hide the grave under its feet.
function af316DrawGraves(){
  for(const f of fallenUnits){
    if(!f.grave||f.life<=0)continue;
    const x=laneX(f.x+(f._af310VisualDX||0)), y=laneY(f.lane,x)+1;
    af311DrawGrave(f,x,y,Math.min(1,f.life/f.max));
  }
}
function drawFallenUnits(dt){""")
change("af328DrawTeamMarks();af320Order.forEach(af320DrawHud);",
       "af328DrawTeamMarks();af316DrawGraves();af320Order.forEach(af320DrawHud);")
change("life:1.65,max:1.65,heroType:u.heroType||null,graveId:", "life:2.45,max:2.45,heroType:u.heroType||null,graveId:")
# Dampen only ordinary minions. Boss, commander, stun animation and legitimate combat displacement stay unchanged.
change("const hT=env.t-st.hurtAt,hurt=.36*(hT<0?0:hT<.032?hT/.032:Math.max(0,1-(hT-.032)/.116));",
       "const hT=env.t-st.hurtAt,hurt=(env.softMinionHurt?.18:.36)*(hT<0?0:hT<.032?hT/.032:Math.max(0,1-(hT-.032)/(env.softMinionHurt?.068:.116)));")
change("cls:R.cls,lunge:lunge/Math.max(1,k*K.Hs)};",
       "cls:R.cls,lunge:lunge/Math.max(1,k*K.Hs),softMinionHurt:af311UsesGrave(u)&&!u._af205Boss};")
change("const hurtRecent = !u._afBattleGhost && now - st.hurtAt < .15; /* v2.97 G08 */",
       "const gentleHurt = !u.isBoss && !u._af205Boss && !u.isCommander && u.enemyType !== 'boss';\n   const hurtRecent = !u._afBattleGhost && now - st.hurtAt < (gentleHurt ? .09 : .15);")
change("!(hurtRecent && attackAge > recovery * .45)",
       "!(hurtRecent && !gentleHurt && attackAge > recovery * .45)")
change("!hurtRecent && realWind", "(!hurtRecent || gentleHurt) && realWind")
change("!hurtRecent && !u._af290WindAt", "(!hurtRecent || gentleHurt) && !u._af290WindAt")
change("} else if (!u._afBattleGhost && now - st.hurtAt < .15) {",
       "} else if (hurtRecent && (!gentleHurt || !moving)) {")
change("frame = Math.min(7, Math.floor(Math.max(0, now - st.hurtAt) * 25));",
       "frame = Math.min(gentleHurt ? 1 : 7, Math.floor(Math.max(0, now - st.hurtAt) * 25));")
dest.write_bytes(data)
print(hashlib.sha256(data).hexdigest())
