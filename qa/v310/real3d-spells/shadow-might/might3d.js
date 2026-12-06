let afV310MightOwn=new WeakMap();
const afV310MightMeshes=new WeakMap();
function afV310MightNote(u,dur){
 if(!u||u.hp<=0||!(dur>0)||!(u.growUntil>elapsed))return;
 afV310MightOwn.set(u,{born:elapsed,end:Math.min(elapsed+dur,u.growUntil)});
}
function afV310MightMesh(s){
 let m=afV310MightMeshes.get(s);if(m)return m;
 const pts=[],lo=LOW_POWER_DEVICE;
 const tri=(a,b,c,k)=>{
  const q=b.map((x,i)=>x-a[i]),r=c.map((x,i)=>x-a[i]),n=[q[1]*r[2]-q[2]*r[1],q[2]*r[0]-q[0]*r[2],q[0]*r[1]-q[1]*r[0]],d=Math.hypot(...n);
  if(d>1e-8)for(const v of [a,b,c])pts.push(...v,...n.map(x=>x/d),k);
 };
 for(const d of [-1,1]){
  const p=(x,y,z)=>[d*x,y,z];
  const path=[[.83,.14,.08],[1.06,.20,.51],[.91,.12,.93],[.59,.03,1.41]];
  const rings=path.map(([x,y,z],i)=>{
   const r=[.10,.19,.135,.02][i],w=r*.72;
   return [p(x-r,y,z),p(x,y-w,z),p(x+r,y,z),p(x,y+w,z)];
  });
  for(let j=0;j<3;j++)for(let i=0;i<4;i++){
   const k=(i+1)%4,A=rings[j],B=rings[j+1],shade=i%2?-50.78:-50.26;
   tri(A[i],A[k],B[k],shade);tri(A[i],B[k],B[i],shade);
  }
  for(let j=1;j<(lo?3:5);j++){
   const z=.18+j*.19,x=.99-Math.max(0,z-.56)*.30;
   tri(p(x-.078,-.042,z),p(x+.056,-.041,z+.08),p(x-.027,-.051,z+.18),-51.45);
  }
  for(let j=0;j<(lo?3:5);j++){
   const a=(j+.1)*2.39+d*.5,z=.25+j*.22,x=.97*Math.cos(a),y=.67*Math.sin(a),w=.046+(j%2)*.022;
   const ring=[[x-w,y,z],[x,y-w,z],[x+w,y,z],[x,y+w,z]];
   for(let i=0;i<4;i++){
    tri([x,y,z+.155],ring[i],ring[(i+1)%4],-52.71);
    tri([x,y,z-.07],ring[(i+1)%4],ring[i],-52.33);
   }
  }
 }
 const n=lo?6:10;
 for(let i=0;i<n;i++){
  const a=(i+.16)*6.2831853/n,b=(i+.65)*6.2831853/n,p=(t,r,z)=>[r*Math.cos(t),r*.72*Math.sin(t),z];
  tri(p(a,1.17,.025),p(b,1.17,.025),p(b,.84,.04),-53.45);
  tri(p(a,1.17,.025),p(b,.84,.04),p(a,.86,.044),-53.45);
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No might mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(pts),gl.STATIC_DRAW);
 m={buffer,count:pts.length/7};afV310MightMeshes.set(s,m);return m;
}
function afV310MightDraw(now){
 const live=[];
 for(const u of units){
  const r=afV310MightOwn.get(u);
  if(!r||u.hp<=0||r.end<=now||!(u.growUntil>now)||!Number.isFinite(u.x)||!Number.isInteger(u.lane)||u.lane<0||u.lane>2)continue;
  live.push([u,r]);if(live.length>=(LOW_POWER_DEVICE?4:7))break;
 }
 if(!live.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310MightMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  for(const [e,r] of live){
   const age=Math.max(0,now-r.born),left=r.end-now,boost=Math.max(0,1-age/.62),x=laneX(e.x),y=laneY(e.lane,x),d=e.team==='ally'?1:-1;
   const angle=d*(.19+.10*Math.sin(age*2.3)),sz=20+e.lane*2.1;
   gl.uniform2f(u.Center,x,y-1);gl.uniform1f(u.Dir,d);gl.uniform2f(u.Turn,Math.cos(angle),Math.sin(angle));
   gl.uniform3f(u.Scale,sz,7+e.lane,22+e.lane*3);
   gl.uniform3f(u.Might,age,boost,d);
   gl.uniform1f(u.Opacity,Math.min(.9,.36+6*age,left*2.8)*(.73+.27*boost));
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
   finally{s.bind(s.windBuffer);}
   if(s.lost())return;
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
