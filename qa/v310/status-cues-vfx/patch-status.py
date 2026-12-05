from pathlib import Path
import hashlib,base64,sys
p,q=map(Path,sys.argv[1:]);old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='b784cef46b47e72a2119ff82230613ed7b0bb3e79d6b5e9ac79e4a65f1d3968a'
s=old.decode();ops=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);ops.append((b,a))
images=['immune','buff','grow']
js=""
for k in images:
 data=Path(__file__).with_name(k+'-cue.webp').read_bytes()
 assert data[:4]==b'RIFF' and data[8:12]==b'WEBP' and len(data)<7000
 js+=f"afStatusCueImages.{k}=new Image(); afStatusCueImages.{k}.src='data:image/webp;base64,{base64.b64encode(data).decode()}';\n"
edit('function af327DrawFx(){',"const afStatusCueImages={};\n"+js+"""function afStatusPaint(kind,u,v,now,end){
  const im=afStatusCueImages[kind];
  if(!im.complete||!im.naturalWidth||!(end>now))return false;
  const dir=u.team==='ally'?1:-1;
  const spec=kind==='immune'?[.21,-.44,.77]:kind==='buff'?[.24,.40,.57]:[.27,.31,.04];
  const h=Math.max(8,Math.min(21,v.px*spec[0])),w=h*im.naturalWidth/im.naturalHeight;
  const x=v.x+dir*v.px*spec[1],y=v.y-v.top*spec[2];
  ctx.save();
  try{
    ctx.globalAlpha=Math.min(1,(end-now)/.21)*(.87+.07*Math.sin(now*5));
    ctx.drawImage(im,x-w*.5,y-h*.77,w,h);
  }finally{ctx.restore();}
  return true;
}
function af327DrawFx(){""")
for a,r in [
("if((u.immuneUntil||0)>now){ctx.save();ctx.globalAlpha=.32;", "if((u.immuneUntil||0)>now&&!afStatusPaint('immune',u,v,now,u.immuneUntil)){ctx.save();ctx.globalAlpha=.32;"),
("if((u._af327BuffUntil||0)>now)af327Ring(", "if((u._af327BuffUntil||0)>now&&!afStatusPaint('buff',u,v,now,u._af327BuffUntil))af327Ring("),
("if((u.growUntil||0)>now)af327Ring(", "if((u.growUntil||0)>now&&!afStatusPaint('grow',u,v,now,u.growUntil))af327Ring(")]:
 edit(a,r)
r=s
for b,a in reversed(ops):assert r.count(b)==1;r=r.replace(b,a,1)
assert r.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
