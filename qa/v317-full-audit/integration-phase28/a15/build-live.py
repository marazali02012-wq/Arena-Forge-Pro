from pathlib import Path
from PIL import Image
import hashlib,json,base64,sys
D=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
base='1340f5724130f0ef2b16fbc560511d09b66d23b9c21997e6f0fa5f45771de04d'
source=Path(sys.argv[1]);atlas=Path(sys.argv[2]);out=Path(sys.argv[3]);raw=source.read_bytes();assert sha(raw)==base
assert sha(atlas.read_bytes())=='057c1edcc16010e6de91f37125ee3528321c2366355757de51d2ef1979bfaf72'
im=Image.open(atlas).convert('RGBA');assert im.size==(1536,2304);boxes=[]
for i in range(24):
 x=i%4*384;y=i//4*384;b=im.crop((x,y,x+384,y+384)).getchannel('A').getbbox();assert b and b[3]==340;boxes.append(b)
s=raw.decode();edits=[]
def add(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b,1);edits.append((a,b))
js=(D/'draw-live.js').read_text().replace('__ATLAS__',json.dumps('data:image/png;base64,'+base64.b64encode(atlas.read_bytes()).decode())).replace('__BOXES__',json.dumps(boxes))
a='function afpDrawAtlasUnit(u,R,C,x,y,px,k2){';add(a,js+'\n'+a)
a="  if(u.heroType==='af37_iskelet_kalkanli'&&afA14Draw(u,R,C,x,y,px,k2))return;";add(a,a+"\n  if(u.heroType==='af37_tas_devi'&&afA15Draw(u,R,C,x,y,px,k2))return;")
for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:add(a,"if(u.heroType==='af37_tas_devi'&&(%s)>0)u._afA15ContactAt=elapsed;"%amount+a)
rev=s
for a,b in reversed(edits):assert rev.count(b)==1;rev=rev.replace(b,a,1)
assert rev.encode()==raw
# Preserve the complete special definition, fallen marker logic, and prior A14 renderer.
for a,b in [('AF285_DEFS.af37_tas_devi={','AF285_DEFS.af37_zehirci={'),('function afA14Draw(','function afpDrawAtlasUnit(')]:
 begin=raw.index(a.encode());end=raw.index(b.encode(),begin);assert raw[begin:end] in s.encode()
start=raw.index(b'function drawFallenUnits(dt){');assert raw[start:start+500] in s.encode()
out.write_bytes(s.encode());r={'base':base,'output':sha(out.read_bytes()),'atlas':sha(atlas.read_bytes()),'bytes':out.stat().st_size,'edits':len(edits),'rollback_exact':True,'new_death_frames':0,'special_definition_unchanged':True,'grave_prefix_unchanged':True};(D/'build-live.json').write_text(json.dumps(r,indent=2));print(r)
start=s.rfind('<script',0,s.index('const afA15Sprite='));start=s.index('>',start)+1;end=s.index('</script>',s.index('const afA15Sprite='));(D/'syntax-live.js').write_text(s[start:end])
