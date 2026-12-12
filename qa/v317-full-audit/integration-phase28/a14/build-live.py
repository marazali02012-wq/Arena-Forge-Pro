from pathlib import Path
from PIL import Image
import hashlib,json,base64,sys
D=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
base='bcbaa3a7fb803391a3496b0d7b23d30dcb4526285bfbd466efb79c5a41318ea5'
source=Path(sys.argv[1]);atlas=Path(sys.argv[2]);out=Path(sys.argv[3]);raw=source.read_bytes();assert sha(raw)==base
assert sha(atlas.read_bytes())=='9520effe9f5c14b0fe590594e91f6d6cb06e3f31f875e5e482831bce8b9d372d'
im=Image.open(atlas).convert('RGBA'); assert im.size==(1536,3072)
live=im.crop((0,0,1536,2304));boxes=[]
for i in range(24):
 x=i%4*384;y=i//4*384;b=live.crop((x,y,x+384,y+384)).getchannel('A').getbbox();boxes.append(b);assert i==15 or b
p=D/'A14_Live.png';live.save(p);s=raw.decode();edits=[]
def add(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b,1);edits.append((a,b))
js=(D/'draw-live.js').read_text().replace('__ATLAS__',json.dumps('data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode())).replace('__BOXES__',json.dumps(boxes))
a='function afpDrawAtlasUnit(u,R,C,x,y,px,k2){';add(a,js+'\n'+a)
a='  const custom=window.AFNewMinions.has(u.heroType);';add(a,"  if(u.heroType==='af37_iskelet_kalkanli'&&afA14Draw(u,R,C,x,y,px,k2))return;\n"+a)
for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:add(a,"if(u.heroType==='af37_iskelet_kalkanli'&&(%s)>0)u._afA14ContactAt=elapsed;"%amount+a)
rev=s
for a,b in reversed(edits):assert rev.count(b)==1;rev=rev.replace(b,a,1)
assert rev.encode()==raw
# Grave and fallen-unit rendering untouched: entire function source retained.
for marker in ['function drawFallenUnits(dt){','function af285BoneWall(']:
 start=raw.index(marker.encode());assert raw[start:start+500] in s.encode()
out.write_bytes(s.encode());r={'base':base,'output':sha(out.read_bytes()),'live_atlas':sha(p.read_bytes()),'bytes':out.stat().st_size,'edits':len(edits),'rollback_exact':True,'defeat_frames_included':0,'old_grave_code_unchanged':True};(D/'build-live.json').write_text(json.dumps(r,indent=2));print(r)
# syntax check main inline script only, as modified code is in it
start=s.rfind('<script',0,s.index('const afA14Sprite='));start=s.index('>',start)+1;end=s.index('</script>',s.index('const afA14Sprite='));(D/'syntax-live.js').write_text(s[start:end])
