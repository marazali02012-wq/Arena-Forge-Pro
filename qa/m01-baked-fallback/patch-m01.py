from pathlib import Path
import hashlib,sys,base64,json
src,atlas,out=map(Path,sys.argv[1:4]);s=src.read_bytes()
assert hashlib.sha256(s).hexdigest()=='e8b71c26100a17cbce2b25da6a85c840dcd5ffc2e36f37846040f327269bd84c'
m=json.loads(atlas.with_suffix('.json').read_text());l,t,w,h=m['crop']
assert m['w']==256 and m['h']==224 and m['x']==128 and m['y']==170 and m['px']==128
js="""// Local rendering only: original M01 mesh sampled offline for non-WebGL attacks.
let afM01Baked=null;
function afM01DrawBakedAttack(u,K,st,env,V,x,y,alpha,outline){
  const tau=st.tau;
  if(u.heroType!=='af37_kilicli_asker'||K.name!=='af37_kilicli_asker'||u._afBattleGhost||env.stun||!(u.hp>0)||!Number.isFinite(tau)||!((tau<0&&u._af290WindEnd>env.t)||(tau>=0&&u._afHits>0&&env.t-u._afHitAt<.5))||af285PoseOf(u))return false;
  if(!afM01Baked){
    afM01Baked=new Image();afM01Baked.decoding='async';
    afM01Baked.src='data:image/webp;base64,__DATA__';
  }
  if(!afM01Baked.complete||afM01Baked.naturalWidth!==__SW__||afM01Baked.naturalHeight!==__SH__)return false;
  const frame=tau<0?Math.max(0,Math.min(6,Math.round((tau+1)*7))):7+Math.min(8,Math.max(0,Math.round(tau*8)));
  const scale=V[3]*K.Hs/128;
  if(!Number.isFinite(scale)||scale<=0)return false;
  ctx.save();
  try{
    ctx.globalAlpha*=alpha;
    ctx.translate(x,y);
    ctx.scale((V[0]<0?-1:1)*scale,scale);
    ctx.imageSmoothingEnabled=true;
    if(outline){ctx.shadowColor='rgba('+Math.round(outline[0]*255)+','+Math.round(outline[1]*255)+','+Math.round(outline[2]*255)+','+outline[3]+')';ctx.shadowBlur=1.25;}
    ctx.drawImage(afM01Baked,(frame%4)*__W__,Math.floor(frame/4)*__H__,__W__,__H__,__L__,__T__,__W__,__H__);
  }finally{ctx.restore();}
  return true;
}
"""
for k,v in {'DATA':base64.b64encode(atlas.read_bytes()).decode(),'SW':4*w,'SH':4*h,'W':w,'H':h,'L':l-128,'T':t-170}.items():js=js.replace(f'__{k}__',str(v))
a=b'function drawHero(u){'
b=b'  else AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline);'
assert s.count(a)==s.count(b)==1
s=s.replace(a,js.encode()+a).replace(b,b'  else if(!afM01DrawBakedAttack(u,K,st,env,V,x,y,afGhostAlpha,outline))AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline);')
out.write_bytes(s);print(hashlib.sha256(s).hexdigest())
