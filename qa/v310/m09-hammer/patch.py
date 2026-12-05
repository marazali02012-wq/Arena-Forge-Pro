"""Replace only the active M09 impact atlas at render time. Keep charge, stun stars, and the old atlas fallback."""
from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();patches=[]
assert hashlib.sha256(raw).hexdigest()=='35b4c85aa8b716dbe06a21ac2818f5050ed7217b8334d3ea9e31f3061b629f33'
a=Path(__file__).with_name('forge.webp').read_bytes()
assert a.startswith(b'RIFF') and a[8:12]==b'WEBP' and len(a)<22000
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);patches.append((x,y))
edit("  vis:{wind:'hammer_raise',cast:null,rec:null}","  onWind(){af310M09ForgeImage();},\n  vis:{wind:'hammer_raise',cast:null,rec:null}")
edit("AF285_VFX.sheetfx = function (f, p) {","""let af310M09ForgeAtlas;
function af310M09ForgeImage(){
  if(!af310M09ForgeAtlas){
    af310M09ForgeAtlas=new Image();af310M09ForgeAtlas.decoding='async';
    af310M09ForgeAtlas.src='data:image/webp;base64,"""+base64.b64encode(a).decode()+"""';
  }
  return af310M09ForgeAtlas;
}
function af310M09DrawForge(f,p){
  const a=af310M09ForgeImage();
  if(!a.complete||a.naturalWidth!==800||a.naturalHeight!==76)return false;
  const age=p*f.life;
  if(age>=.50)return true;
  const c=af285At(f.lane,f.x0),k=Math.min(9,Math.floor(Math.max(0,age)*20)),w=c.px*1.30,h=c.px*1.22;
  ctx.save();
  try{
    ctx.translate(c.x,c.y+1);
    if(f.team==='enemy')ctx.scale(-1,1);
    ctx.drawImage(a,k*80,0,80,76,-w*.5,-h*.73,w,h);
  }finally{ctx.restore();}
  return true;
}
AF285_VFX.sheetfx = function (f, p) {
  if(f.card==='af37_cuce_savasci'&&(f.b|0)===0&&f.a===8&&af310M09DrawForge(f,p))return;""")
t=s
for x,y in reversed(patches):t=t.replace(y,x,1)
assert t.encode()==raw
with q.open('xb') as h:h.write(s.encode())
print(hashlib.sha256(s.encode()).hexdigest())
