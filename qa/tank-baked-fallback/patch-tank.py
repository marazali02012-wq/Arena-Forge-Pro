from pathlib import Path
import hashlib,sys,base64,json
src,atlas,out=map(Path,sys.argv[1:4]);s=src.read_bytes()
assert hashlib.sha256(s).hexdigest()=='6b5d524fd37c7b2e68d34e72fc6cd386563a65fa66f5e24276503d9295bbba11'
m=json.loads(atlas.with_suffix('.json').read_text());l,t,w,h=m['crop']
assert m['w']==256 and m['h']==224 and m['x']==128 and m['y']==170 and m['px']==128
template=s[s.index(b'let afM01Baked=null;'):s.index(b'function drawHero(u){')].decode()
import re
template=template.replace('afM01','afTank2D').replace('af37_kilicli_asker','af37_agir_zirhli')
template,n=re.subn(r"afTank2DBaked.src='data:image/webp;base64,[A-Za-z0-9+/=]+';",lambda _: "afTank2DBaked.src='data:image/webp;base64,"+base64.b64encode(atlas.read_bytes()).decode()+"';",template);assert n==1
template,n=re.subn(r'afTank2DBaked.naturalWidth!==\d+\|\|afTank2DBaked.naturalHeight!==\d+',f'afTank2DBaked.naturalWidth!=={4*w}||afTank2DBaked.naturalHeight!=={4*h}',template);assert n==1
template,n=re.subn(r'ctx.drawImage\(afTank2DBaked,.*?\);',f'ctx.drawImage(afTank2DBaked,(frame%4)*{w},Math.floor(frame/4)*{h},{w},{h},{l-128},{t-170},{w},{h});',template);assert n==1
# Start decode on first visible combat draw, not on the first swing.
old=next(row for row in template.splitlines() if "if(u.heroType!==" in row)
guard="  if(u.heroType!=='af37_agir_zirhli'||K.name!=='af37_agir_zirhli'||u._afBattleGhost||!(u.hp>0))return false;"
template=template.replace(old,guard)
replacement="  if(env.stun||!Number.isFinite(tau)||!((tau<0&&u._af290WindEnd>env.t)||(tau>=0&&u._afHits>0&&env.t-u._afHitAt<.5))||af285PoseOf(u))return false;\n  if(!afTank2DBaked.complete"
assert "  if(!afTank2DBaked.complete" in template
template=template.replace("  if(!afTank2DBaked.complete",replacement,1)
a=b'function drawHero(u){'
b=b'else if(!afM01DrawBakedAttack(u,K,st,env,V,x,y,afGhostAlpha,outline))'
assert s.count(a)==s.count(b)==1
s=s.replace(a,template.encode()+a).replace(b,b'else if(!afM01DrawBakedAttack(u,K,st,env,V,x,y,afGhostAlpha,outline)&&!afTank2DDrawBakedAttack(u,K,st,env,V,x,y,afGhostAlpha,outline))')
out.write_bytes(s);print(hashlib.sha256(s).hexdigest())
