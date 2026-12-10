from pathlib import Path
import re,sys,hashlib
s=Path(sys.argv[1]).read_bytes()
needles=[
 b"  const V=AF321.view(K,x,y,k,fsVis*rig.f);st.V=V;st.K=K;",
 b"function af285BoneWall(u, amount, duration){",
 b"const d=afBulkRig[u.heroType];",
 b"if(K.name===u.heroType)env.bulkGrip=AF321.bulkPose(u,af285PoseOf(u),elapsed);",
 b"plan(u){\n    if(u.absorb>0&&u.absorbUntil>elapsed)return null;\n    return af285Front(u,.185).length?{t:u,x:u.x}:null;\n  },",
 b"check(u){return af285Front(u,.205).length>0;},",
 b"impact(u){af285BoneWall(u,Math.ceil(u.maxHp*.22),2.8);",
 b"return af285Foes(u,u.lane,u.x,reach).filter(v=>dir*(v.x-u.x)>=-.006)",
]
for n in needles: assert s.count(n)==1,(n,s.count(n))
marker=re.findall(rb'\}\)\(\);\n{2,6}</script>\n<script id="v246HeroicHomeLayout">',s)
assert len(marker)==1
print(hashlib.sha256(s).hexdigest(),len(needles)+1,'unique observation/source anchors')
