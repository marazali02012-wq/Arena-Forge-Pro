const afV310Horns=[],afV310HornMaps=new WeakMap(),afV310HornMeshCache=new WeakMap(),afV310HornPushTags=new WeakMap();
function afV310HornLaunch(ev){
 if(ev.sp?.id!=='al_drain')return;
 const a={ev,hits:new Map()};afV310HornMaps.set(ev,a);afV310Horns.push(a);
 if(afV310Horns.length>12)afV310Horns.shift();
}
function afV310HornRecord(ev,e,bit,from){
 const a=afV310HornMaps.get(ev);if(!a||!e||!Number.isFinite(from)||!Number.isFinite(e.x))return;
 let r=a.hits.get(e);
 if(!r){r={t:elapsed,x:from,to:from,flags:0,e};a.hits.set(e,r);}
 r.flags|=bit;if(bit===4){r.from=from;r.to=e.x;}
}
function afV310HornTag(ev,e,from,priorLen){
 if(af378Pushes.length>priorLen){const q=af378Pushes.at(-1);if(q?.[0]===e)afV310HornPushTags.set(q,ev);}
 else if(e.x!==from)afV310HornRecord(ev,e,4,from);
}
function afV310HornApply(q,from){
 const ev=afV310HornPushTags.get(q),e=q[0];
 if(ev&&e?.x!==from)afV310HornRecord(ev,e,4,from);
}
function afV310HornMesh(s){
 let m=afV310HornMeshCache.get(s);if(m)return m;
 const pts=[],lo=LOW_POWER_DEVICE,sections=[];
 function tri(a,b,c,k){
  const q=b.map((v,i)=>v-a[i]),r=c.map((v,i)=>v-a[i]),n=[q[1]*r[2]-q[2]*r[1],q[2]*r[0]-q[0]*r[2],q[0]*r[1]-q[1]*r[0]],d=Math.hypot(...n);
  if(d>1e-8)for(const p of [a,b,c])pts.push(...p,...n.map(x=>x/d),k);
 }
 function ring(x,y,z,w,h,n){
  return Array.from({length:n},(_,i)=>{const a=i*2*Math.PI/n;return [x,y+w*Math.cos(a),z+h*Math.sin(a)];});
 }
 function connect(a,b,k){for(let i=0;i<a.length;i++){const j=(i+1)%a.length;tri(a[i],a[j],b[i],k);tri(b[i],a[j],b[j],k);}}
 function cap(a,p,k,flip=false){for(let i=0;i<a.length;i++){const j=(i+1)%a.length;tri(p,a[flip?j:i],a[flip?i:j],k);}}
 function bulk(levels,k,n){const rings=levels.map(x=>ring(...x,n));for(let i=1;i<rings.length;i++)connect(rings[i-1],rings[i],k-.15*(i%2));
  const i=levels.at(-1),j=levels[0];cap(rings[0],[j[0],j[1],j[2]],k,true);cap(rings.at(-1),[i[0],i[1],i[2]],k);}
 function start(){return pts.length/7;} function end(a){sections.push([a,pts.length/7-a]);}
 let a=start();const n=lo?6:8;
 bulk([[-.96,0,.54,.33,.31],[-.60,0,.61,.49,.47],[.12,0,.69,.49,.42],[.56,0,.65,.39,.40],[.79,0,.56,.28,.31]],-58.35,n);
 bulk([[.43,0,.65,.33,.31],[.84,0,.56,.29,.28],[1.03,0,.46,.18,.16],[1.17,0,.46,.13,.14]],-59.02,lo?4:6);
 for(const d of [-1,1])for(const x of [-.59,.47]){
  const y=d*.34,r=[[-.14,-.11],[.12,-.11],[.12,.10],[-.14,.10]];
  const top=r.map(([a,b])=>[x+a,y+b,.56]),mid=r.map(([a,b])=>[x+a*.89-.12,y+b,.27]),foot=r.map(([a,b])=>[x+a*.86+.05,y+b*.85,.055]);
  let kind=x<0?-58.72:-58.92;if(d>0)kind-=.07;
  connect(top,mid,kind);connect(mid,foot,kind);cap(foot,[x+.05,y,.055],kind);
 }
 for(const d of [-1,1]){
  const b=ring(.61,d*.24,.78,.13,.11,4);cap(b,[.55,d*.39,1.10],-59.11);
  bulk([[.77,d*.205,.61,.041,.049],[.94,d*.202,.57,.034,.035]],-60.73,4);
 }
 for(const [x,r,z,tip] of [[.98,.125,.60,[1.26,0,1.18]],[.79,.081,.69,[.89,0,1.045]]]){
  const b=ring(x,0,z,r,r,lo?5:7);
  cap(b,tip,-60.29);cap(b,[x,0,z],-60.34,true);
 }
 for(let i=0;i<(lo?2:4);i++){
  const x=-.72+i*.33,k=-59.66;
  tri([x,-.32,.89],[x+.19,0,1.15],[x,.32,.89],k);
  tri([x,.32,.89],[x+.19,0,1.15],[x+.22,-.27,.89],k-.10);
 }
 end(a);a=start();
 for(let i=0;i<(lo?6:10);i++){
  const u=6.2831853*i/(lo?6:10),p=(r,z)=>[r*Math.cos(u),r*.79*Math.sin(u),z];
  const b=p(.39,.04),c=p(.73,.26),d=p(.94,.75+.19*Math.sin(i*3.17));
  const q=[c[0]-.10,c[1]+.13,c[2]];
  tri(b,c,d,-61.44);tri(b,d,q,-61.65);tri(q,d,c,-61.16);tri(b,q,c,-61.44);
 }
 end(a);a=start();
 for(let i=0;i<(lo?4:7);i++){
  const p=i/(lo?4:7),x=p-.49,z=.07+(i%3)*.035,y=(i%2?.23:-.23);
  tri([x-.34,y,z],[x+.20,y+.14,z],[x+.34,y,z+.36],-62.35);
  tri([x-.34,y,z],[x+.34,y,z+.36],[x+.19,y-.11,z],-62.65);
 }
 end(a);
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('Horn mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(pts),gl.STATIC_DRAW);
 m={buffer,sections};afV310HornMeshCache.set(s,m);return m;
}
function afV310HornDraw(now){
 for(let i=afV310Horns.length-1;i>=0;i--)if(now>=afV310Horns[i].ev.t1+.76)afV310Horns.splice(i,1);
 if(!afV310Horns.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310HornMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const put=(mode,ev,wx,t,alpha,span,flags)=>{
   if(alpha<=0)return;
   const d=ev.side.team==='ally'?1:-1,x=laneX(wx),y=laneY(ev.lane,x);
   const wave=mode===0?.07*Math.sin(t*25):0;
   gl.uniform2f(u.Center,x,y-4);gl.uniform1f(u.Dir,d);gl.uniform2f(u.Turn,Math.cos(wave),Math.sin(wave));
   gl.uniform3f(u.Scale,mode===0?40+ev.lane*2:mode===2?Math.max(8,span*W*.84):29,mode===0?16:15,mode===0?31+ev.lane*2:29);
   gl.uniform4f(u.Horn,t,mode,d,flags);gl.uniform1f(u.Opacity,alpha);
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,...m.sections[mode]);}finally{s.bind(s.windBuffer);}
  };
  for(const {ev,hits} of afV310Horns.slice(LOW_POWER_DEVICE?-2:-4)){
   const d=ev.side.team==='ally'?1:-1;
   if(!ev.done&&now<=ev.t1){
    const t=Math.max(0,Math.min(1,(now-ev.t0)/(ev.t1-ev.t0))),x=ev.sx+(d>0?.95-ev.sx:.05-ev.sx)*t;
    put(0,ev,x,t,Math.min(.95,.42+t*5,(1-t)*7+.22),0,0);
   }
   for(const r of Array.from(hits.values()).slice(0,LOW_POWER_DEVICE?3:5)){
    const age=now-r.t;if(age<0||age>=.68)continue;
    const t=age/.68;
    if(r.flags&3)put(1,ev,r.x,t,Math.min(.95,.64+t*4,(1-t)*3.2),0,r.flags);
    if((r.flags&4)&&Math.abs(r.to-r.from)>1e-8)put(2,ev,(r.from+r.to)/2,t,Math.min(.84,(1-t)*1.9),Math.abs(r.to-r.from),r.flags);
   }
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
