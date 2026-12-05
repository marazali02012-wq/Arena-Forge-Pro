from pathlib import Path
import hashlib,base64,sys
p,q=map(Path,sys.argv[1:]); raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='48b11bd43b2f278c7b6b7c86577c76ec2f42939797c705ae77a6919b1b6a0112'
a=Path(__file__).with_name('frost-flight.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<8000
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit('function af285Draw(){',"""// M03 only: its real Donduran Ok cast already emits scout_arrow. The shared
// disabled renderer stays disabled for all other cards. Contact atlas untouched.
const afM03FrostFlight=new Image();
afM03FrostFlight.src='data:image/webp;base64,"""+base64.b64encode(a).decode()+"""';
function afM03FrostDraw(f,p){
  if(f.card!=='af37_orman_okcu'||f.k!=='scout_arrow'||!Number.isFinite(f.x1))return false;
  const im=afM03FrostFlight;
  if(!im.complete||im.naturalWidth!==84||im.naturalHeight!==84)return false;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),dx=b.x-a.x,dy=b.y-a.y;
  const k=Math.min(46,Math.max(25,a.px*.86)),q=Math.max(0,Math.min(1,p));
  const align=Math.hypot(dx,dy)>.1?Math.atan2(dy,dx):(f.team==='enemy'?Math.PI:0);
  ctx.translate(a.x+dx*q,a.y+dy*q-a.px*.55);
  ctx.rotate(align);
  ctx.globalAlpha*=.80+.18*Math.sin(Math.PI*q);
  ctx.drawImage(im,-k*.823,-k*.50,k,k);
  return true;
}
function af285Draw(){""")
edit("      if((f.k!=='bone_wall'||f.card!=='af37_kilicli_asker'||!afM01ThreeDraw(f))&&(f.k!=='ability_burst'||!af310CloudBurst(f,p)))fn(f,p);",
"      if(!afM03FrostDraw(f,p)&&(f.k!=='bone_wall'||f.card!=='af37_kilicli_asker'||!afM01ThreeDraw(f))&&(f.k!=='ability_burst'||!af310CloudBurst(f,p)))fn(f,p);")
r=s
for x,y in reversed(edits):r=r.replace(y,x,1)
assert r.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
