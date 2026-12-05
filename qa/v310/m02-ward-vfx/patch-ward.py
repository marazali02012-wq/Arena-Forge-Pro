"""Draw an original sprite for the active M02-origin absorb cue. No rule change."""
from pathlib import Path
import base64, hashlib, sys
src,dst=map(Path,sys.argv[1:]); old=src.read_bytes()
assert hashlib.sha256(old).hexdigest()=='5b855909d9dc058582a42d6f2bf6acf45244f41d9e77a488b4a5b8ec1b270894'
asset=Path(__file__).with_name('m02-ward.webp').read_bytes()
assert asset[:4]==b'RIFF' and asset[8:12]==b'WEBP' and len(asset)<15000
assert hashlib.sha256(asset).hexdigest()=='e56dcf3d88c761b6ea9ce99fb7d573e68cf75f1f127605660ec0151c706d4b2a'
s=old.decode(); replacements=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1); replacements.append((b,a))
edit('const afM02Slams=new WeakMap(),afM02Reacts=new WeakMap();','''const afM02Slams=new WeakMap(),afM02Reacts=new WeakMap(),afM02AbsorbCue=new WeakMap();
const afM02WardSprite=new Image();
afM02WardSprite.src='data:image/webp;base64,'''+base64.b64encode(asset).decode()+"""';
function afM02GrantShield(u,amount,dir){
  const wasActive=u.absorbUntil>elapsed&&(u.absorb||0)>0;
  const previous=wasActive?u.absorb:0,priorUntil=wasActive?u.absorbUntil:0;
  af327Shield(u,amount,4);
  // If an unrelated shield already won the max-value or duration rule, keep its common cue.
  if(previous>amount||priorUntil>elapsed+4+.001){afM02AbsorbCue.delete(u);return;}
  afM02AbsorbCue.set(u,{at:elapsed,until:elapsed+4,max:amount,dir});
}
function afM02DrawWard(u,v,now){
  const g=afM02AbsorbCue.get(u);
  if(!g||now<g.at||now>=g.until||u.absorb>g.max||u.absorbUntil>g.until+.001||
     !afM02WardSprite.complete||afM02WardSprite.naturalWidth<=0)return false;
  const left=g.until-now,age=now-g.at;
  const a=Math.min(1,left/.28)*(.66+.24*Math.min(1,age/.14));
  const h=v.top*.87*(.97+.03*Math.min(1,age/.15)),w=h*afM02WardSprite.naturalWidth/afM02WardSprite.naturalHeight;
  // Off-centre on the formation's front; leaves the head, health bar and feet readable.
  ctx.save();
  ctx.globalAlpha=a;
  ctx.translate(v.x+g.dir*v.px*.49,v.y-v.top*.57);
  ctx.scale(g.dir,1);
  ctx.drawImage(afM02WardSprite,-w*.5,-h*.45,w,h);
  ctx.restore();
  return true;
}""")
edit("    af327Shield(u,Math.max(1,Math.round(u.maxHp*.12)),4);","    afM02GrantShield(u,Math.max(1,Math.round(u.maxHp*.12)),dir);")
edit("      af327Shield(a,Math.max(1,Math.round(a.maxHp*.08)),4);","      afM02GrantShield(a,Math.max(1,Math.round(a.maxHp*.08)),dir);")
edit("  if((u.absorb||0)>0&&(u.absorbUntil||0)>now)af327Ring(cx,mid,v.px*.42,v.top*.62,'#8fe3ff',.55+.2*Math.sin(now*5+u.x*9),2);","""  if((u.absorb||0)>0&&(u.absorbUntil||0)>now&&!afM02DrawWard(u,v,now))
    af327Ring(cx,mid,v.px*.42,v.top*.62,'#8fe3ff',.55+.2*Math.sin(now*5+u.x*9),2);""")
rev=s
for b,a in reversed(replacements):
 assert rev.count(b)==1,b
 rev=rev.replace(b,a,1)
assert rev.encode()==old
dst.write_bytes(s.encode())
print('asset',len(asset),'sha256',hashlib.sha256(asset).hexdigest())
print('candidate',hashlib.sha256(dst.read_bytes()).hexdigest())
