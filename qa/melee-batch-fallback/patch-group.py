from pathlib import Path
import hashlib,json,base64,sys
src,folder,out=map(Path,sys.argv[1:4]);s=src.read_bytes()
assert hashlib.sha256(s).hexdigest()=="27058fd39421dc526d6878cdd2bb93c0bc48efd390fbc090c6c83c5c428478fb"
ids=['af37_alev_muhafizi','af37_altin_muhafiz','af37_kizil_duellocu','af37_kristal_golem']
registry={}
for id in ids:
 f=folder/(id+'.webp');m=json.loads(f.with_suffix('.json').read_text())
 l,t,w,h=m['crop'];assert m['x']==128 and m['y']==170 and m['px']==128 and len(m['frames'])==17
 assert m['style'] in {'smash','slash','punch'}
 registry[id]=[m['style'],w,h,l-128,t-170,'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode()]
assert sum(64*m[1]*m[2] for m in registry.values())<=6_000_000
helper="""/* Original per-character mesh frames, shared by the Canvas melee fallback. */
const afBatch2DData=Object.freeze(__REGISTRY__),afBatch2DCache=new Map();
function afBatchDraw2D(u,K,st,env,V,x,y,alpha,outline){
  const id=u.heroType,rec=Object.prototype.hasOwnProperty.call(afBatch2DData,id)?afBatch2DData[id]:null;
  if(!rec||K.name!==id||K.rig.atk!==rec[0]||u._afBattleGhost||!(u.hp>0))return false;
  let img=afBatch2DCache.get(id);
  if(!img){
    img=new Image();img.decoding='async';afBatch2DCache.set(id,img);img.src=rec[5];
  }
  const tau=st.tau;
  if(env.stun||!Number.isFinite(tau)||!((tau<0&&u._af290WindEnd>env.t)||(tau>=0&&u._afHits>0&&env.t-u._afHitAt<.5))||af285PoseOf(u))return false;
  const [,w,h,left,top]=rec;
  if(!img.complete||img.naturalWidth!==4*w||img.naturalHeight!==4*h)return false;
  const scale=V[3]*K.Hs/128;
  if(!Number.isFinite(scale)||scale<=0)return false;
  const frame=tau<0?Math.max(0,Math.min(6,Math.round((tau+1)*7))):7+Math.min(8,Math.max(0,Math.round(tau*8)));
  ctx.save();
  try{
    ctx.globalAlpha*=alpha;
    ctx.translate(x,y);ctx.scale((V[0]<0?-1:1)*scale,scale);
    ctx.imageSmoothingEnabled=true;
    if(outline){ctx.shadowColor='rgba('+Math.round(outline[0]*255)+','+Math.round(outline[1]*255)+','+Math.round(outline[2]*255)+','+outline[3]+')';ctx.shadowBlur=1.25;}
    ctx.drawImage(img,(frame%4)*w,Math.floor(frame/4)*h,w,h,left,top,w,h);
  }finally{ctx.restore();}
  return true;
}
""".replace('__REGISTRY__',json.dumps(registry,separators=(',',':')))
a=b'function drawHero(u){'
b=b'&&!afTank2DDrawBakedAttack(u,K,st,env,V,x,y,afGhostAlpha,outline))'
assert s.count(a)==s.count(b)==1
s=s.replace(a,helper.encode()+a).replace(b,b[:-1]+b'&&!afBatchDraw2D(u,K,st,env,V,x,y,afGhostAlpha,outline))')
out.write_bytes(s);print(hashlib.sha256(s).hexdigest())
