from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='fdba4d5f0c1fe1bcce6b73977f3d9c0df3a53b1dade51bbe05825df57c713fa6'
a=b"""    let px=0;try{px=af320BodyPx(af320Resolve(u),u.lane);}catch(_){px=0;}if(!(px>0))continue;
    const x=laneX(u.x),y=(u._afBattleGhost&&Number.isFinite(u._afBattleGhostY)?u._afBattleGhostY:laneY(u.lane,x));"""
b=b"""    // Kolosus's own atlas contact shadow follows the clamped sprite anchor, even at spawn.
    // Keep the global fallback until every live atlas state is ready.
    if((u.isBoss||u.enemyType==='boss')&&
      (u._afpBossArtKey==='colossus.stone_golem'||gameMode==='boss'&&u.team==='enemy'&&window.__AFPColossusPvEContext?.active&&!af290Unit(u))&&
      afpColossusAtlasImageV36074('idle')&&afpColossusAtlasImageV36074('walk')&&afpColossusAtlasImageV36074('attack')&&afpColossusAtlasImageV36074('hurt'))continue;
"""+a
assert src.count(a)==1
res=src.replace(a,b)
assert res.count(b)==1 and res.replace(b,a)==src
Path(sys.argv[2]).write_bytes(res)
print(hashlib.sha256(res).hexdigest())
