from pathlib import Path
import base64,sys,hashlib
src,dst=map(Path,sys.argv[1:]);p=Path(__file__).parent
b=src.read_bytes()
assert hashlib.sha256(b).hexdigest()=='7e27b52b4db87efa04da57d6dd12dc557b529ba9a7e6fafce573963e9e246b15'
s=b.decode()
def one(a,b):
 global s
 assert s.count(a)==1,repr(a)
 s=s.replace(a,b,1)
a="else if(o.k==='zone'){side.zones.push({lane,x:ev.x,r:o.r||sp.r||.12,until:elapsed+o.dur,dps:o.dps*dm,kind:o.kind||'burn',slow:!!o.slow,vuln:o.vuln||0,acc:0,tick:0,color:sp.c,t0:elapsed,cc,opt});}"
one(a,a[:-1]+"if(sp.id==='ru_wall')afV310WallZones.add(side.zones[side.zones.length-1]);}")
a='function af332DrawZones(){'
asset=base64.b64encode((p/'wall.webp').read_bytes()).decode()
one(a,(p/'wall.js').read_text().replace('@WALL_ATLAS@',asset)+'\n'+a)
a="for(const side of [af327S,af327E]){if(!side)continue;for(const z of side.zones){const X=laneX(z.x),Y=laneY(z.lane,X),rr=z.r*W*.84,left=z.until-elapsed,a=Math.min(1,left/.5);"
one(a,a+"\n  if(afV310WallDraw(z,X,Y,rr,left))continue;")
dst.write_bytes(s.encode())
