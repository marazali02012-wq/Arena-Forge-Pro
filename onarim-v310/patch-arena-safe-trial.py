#!/usr/bin/env python3
"""Isolated arena layout experiment; never apply automatically to a release.
Keep the spell HUD byte-identical. Echo uses its separate original artwork.
"""
from pathlib import Path
import sys
p=Path(sys.argv[1]); target=Path(sys.argv[2]); assert p.resolve()!=target.resolve()
s=p.read_bytes(); out=s
def replace(old,new):
    global out
    assert out.count(old)==1, old[:100]
    out=out.replace(old,new,1)
replace(b'const centers=AF_LANE_CENTERS;',b'const centers=af310ArenaLaneCenters();')
replace(b'const AF_LANE_CENTERS=[.315,.5,.685];',b'''const AF_LANE_CENTERS=[.315,.5,.685];
// AF310_ARENA_SAFE_TRIAL: preserve original HUD; fit the ten shared arenas above it.
const AF310_SAFE_CENTERS=[.30,.445,.59];
function af310ArenaLaneCenters(){return gameMode==='echo'?AF_LANE_CENTERS:AF310_SAFE_CENTERS;}''')
replace(b'const c=H*AF_LANE_CENTERS[l];return{c,top:c-H*AF_ROAD_HALF,bot:c+H*AF_ROAD_HALF,faceBot:c+H*(AF_ROAD_HALF+AF_FACE_H)}',b'const c=H*af310ArenaLaneCenters()[l];return{c,top:c-H*AF_ROAD_HALF,bot:c+H*AF_ROAD_HALF,faceBot:c+H*(AF_ROAD_HALF+AF_FACE_H)}')
replace(b'r=A.rows,c=AF_LANE_CENTERS,dv=1.2;',b'r=A.rows,c=af310ArenaLaneCenters(),dv=1.2;')
replace(b'F2b=Math.min(.84,Math.max(c[2]+.05,2*c[2]-D2b));',b"F2b=Math.min(gameMode==='echo'?.84:.64,Math.max(c[2]+.05,2*c[2]-D2b));")
replace(b'const sy=AF349_LANE_SOURCE_CENTERS[artKey]||[0,.315,.5,.685,1],dy=[0,AF_LANE_CENTERS[0],AF_LANE_CENTERS[1],AF_LANE_CENTERS[2],1];',b'''const c=af310ArenaLaneCenters(),source=AF349_LANE_SOURCE_CENTERS[artKey]||[0,.315,.5,.685,1];
  const edge=AFP295_ARENAS[artKey]?.rows?.[5]/AFP295_SRC_H;
  const mapped=gameMode!=='echo'&&Number.isFinite(edge)&&edge>source[3]&&edge<1;
  const sy=mapped?[...source.slice(0,4),edge,1]:source,dy=mapped?[0,...c,.64,1]:[0,...c,1];''')
replace(b'for(let i=0;i<4;i++){\n    const sy0=Math.round(rec.image.naturalHeight*sy[i]);',b'for(let i=0;i<sy.length-1;i++){\n    const sy0=Math.round(rec.image.naturalHeight*sy[i]);')
# Preserve the previous >=24 px M01 paired separation despite the reduced lane gap.
replace(b'return Math.sign(u._afSkeletonCloneSide)*Math.min(px*.30,g*.20);',
        b"return Math.sign(u._afSkeletonCloneSide)*Math.min(px*.30,g*(gameMode==='echo'?.20:.25));")
start=b'<style id="AF_BATTLE_SKILL_ACCESS_REPOSITION_V1">'
def section(v):
    i=v.index(start);return v[i:v.index(b'</style>',i)+8]
assert section(s)==section(out)
target.write_bytes(out)
print('Trial produced; original HTML unchanged; spell CSS identical')
