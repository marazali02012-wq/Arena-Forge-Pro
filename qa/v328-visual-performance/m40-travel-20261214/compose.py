"""Private M40 travel-art pilot: reuse existing orb; preserve combat and packet schema."""
from pathlib import Path
import hashlib,re,subprocess,os,sys,json
sha=lambda x:hashlib.sha256(x).hexdigest()
BASE='4ca74fced840c49d96077627ee0d41ec8e40224af8396222debe464548305337'
a=b'AF285_DEFS.af37_mavi_buyucu={'
b=b'''const afM40BoltOwners=new WeakMap();
function afM40BoltLive(f){
  const r=afM40BoltOwners.get(f);
  return !r||r.cast.done||(r.caster.hp>0&&units.includes(r.caster)&&r.caster._af285C===r.cast);
}
function afM40BoltDraw(f,p){
  if(f.card!=='af37_mavi_buyucu'||!afM40BoltLive(f)||!Number.isFinite(p)||p<0||p>=1||!Number.isFinite(f.x0)||!Number.isFinite(f.x1))return;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1);
  const x=a.x+(b.x-a.x)*p,y=a.y+(b.y-a.y)*p-a.px*(.53+Math.sin(Math.PI*p)*f.b);
  ctx.save();try{
    ctx.translate(x,y);ctx.rotate(Math.atan2(b.y-a.y,b.x-a.x));
    AFX.shot({u:{heroType:f.card,_vis:{px:a.px}},kind:'magic',t0:f.t0});
  }finally{ctx.restore();}
}
'''+a
c=b'    af285Bolt(u,c,this.cast*this.hit,2);\n    if(second)af285Bolt(u,{x:second.x},this.cast*this.hit+.12,0,.18);'
d=b'''    afM40BoltOwners.set(af285Bolt(u,c,this.cast*this.hit,2),{caster:u,cast:c});
    if(second)afM40BoltOwners.set(af285Bolt(u,{x:second.x},this.cast*this.hit+.12,0,.18),{caster:u,cast:c});'''
e=b'}).slice(-24).map(f=>({k:f.k,card:f.card,team:f.team,lane:f.lane,'
f=b'}).slice(-24).filter(afM40BoltLive).map(f=>({k:f.k,card:f.card,team:f.team,lane:f.lane,'
g=b':k==="bolt_hit"?function(f,p)'
h=b':k==="ability_bolt"?afM40BoltDraw:k==="bolt_hit"?function(f,p)'
edits=[(a,b),(c,d),(e,f),(g,h)]
def apply(x,edits):
 for a,b in edits:
  assert x.count(a)==1,(a[:100],x.count(a));x=x.replace(a,b,1)
 return x
if __name__=='__main__':
 src=Path(sys.argv[1]).read_bytes();assert sha(src)==BASE
 out=apply(src,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==src
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [src,out]];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[33]
 subprocess.run(['node','--check'],input=b[33][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
 print(json.dumps({'base':BASE,'candidate':sha(out),'bytes':len(out),'changed':changed,'reverse':True}))
