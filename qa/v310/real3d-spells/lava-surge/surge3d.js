// Alev Geri Tepmesi. The native event owns the delay, lane, range and all hits.
const afV310SurgeMeshes=new WeakMap();
function afV310SurgeMesh(s){
 let cached=afV310SurgeMeshes.get(s);if(cached)return cached;
 const lava=[],edge=[],grit=[],cols=LOW_POWER_DEVICE?9:15,rows=LOW_POWER_DEVICE?5:9;
 function face(b,a,c,d,t){
  const u=c.map((v,i)=>v-a[i]),v=d.map((x,i)=>x-a[i]);
  const n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],l=Math.hypot(...n);
  if(l<1e-7)return;
  for(const p of [a,c,d])b.push(...p,...n.map(x=>x/l),t);
 }
 // A bowed, overturning roll: broad floor wake runs into a steep crest, then folds over.
 function surf(i,j,shift=0){
  const t=i/cols*2-1,q=j/rows,envelope=Math.pow(Math.max(.04,1-t*t),.58);
  const ripple=Math.sin(i*.97+j*.71)*.025+Math.cos(i*1.75-j*.41)*.018;
  const x=-.87+q*1.28-q*q*.58-.16*t*t+ripple+shift;
  const y=t*(.67+.13*Math.sin(q*3.14));
  const z=(.042+.76*Math.pow(q,1.5))*envelope*(.94+.13*Math.cos(i*1.13))+.018*Math.sin(i*4.1+j*.42);
  return [x,y,z];
 }
 for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){
  const a=surf(i,j),b=surf(i+1,j),c=surf(i+1,j+1),d=surf(i,j+1);
  const k=13.05+.57*Math.pow(j/rows,.84)+.11*(1+Math.sin(i*4.1+j*.81));
  face(lava,a,b,c,k);face(lava,a,c,d,k+.043);
 }
 // The bright lip folds across the roll instead of outlining the screen or the portal.
 for(let i=0;i<cols;i++){
  const a=surf(i,rows-.35),b=surf(i+1,rows-.35);
  const c=surf(i+1,rows-.95,-.15),d=surf(i,rows-.95,-.15);
  const k=14.23+Math.sin(i*2.07)*.07;
  face(edge,a,b,c,k);face(edge,a,c,d,k+.06);
 }
 const fins=LOW_POWER_DEVICE?5:8;
 for(let i=0;i<fins;i++){
  const at=(i+.5)*cols/fins,sign=i%2===0?1:-1,b=surf(at,rows,-.018);
  const q=surf(at-.62,rows-1,-.008),r=surf(at+.68,rows-1,-.035);
  const a=[b[0]-.10,b[1]+sign*.055,b[2]+.18],tip=[b[0]-.24,b[1]+sign*.14,b[2]+.42+.16*Math.cos(i*7.13)];
  face(edge,q,a,b,14.20);face(edge,b,a,r,14.33);face(edge,q,r,b,14.11);
  face(edge,a,tip,r,14.20);face(edge,q,tip,a,14.08);
 }
 for(let i=0;i<(LOW_POWER_DEVICE?9:18);i++){
  const k=surf((.13+((i*13)%29)/38)*cols,rows-(i%3)*.45,-.20-((i*13)%17)*.021);
  const x=k[0],y=k[1],z=k[2]+.25+((i*83)%19)*.026,d=.025+i%4*.011;
  const a=[x-d,y,z-.035],b=[x+d,y-d,z],c=[x,y+d,z],t=[x-d*.35,y+d*.19,z+d*2.6];
  face(grit,a,b,t,14.22);face(grit,b,c,t,14.37);face(grit,c,a,t,14.11);face(grit,a,c,b,13.28);
 }
 function buf(a){const gl=s.gl,b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(a),gl.STATIC_DRAW);return {b,count:a.length/7};}
 cached={lava:buf(lava),edge:buf(edge),grit:buf(grit)};afV310SurgeMeshes.set(s,cached);return cached;
}
function afV310SurgeDraw(f,now){
 const e=f.ev;if(e?.sp?.id!=='ru_wave'||e.fizzled||e.sp.aim!=='portal')return false;
 const pre=now<e.t1,age=now-e.t1,near=e.x,r=e.sp.r;
 if(!Number.isFinite(near)||!(r>0)||(pre&&now<f.t0)||(!pre&&(!e.done||age>=.52)))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310SurgeMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const dir=e.side.team==='ally'?1:-1;
  const q=pre?Math.max(0,Math.min(1,(now-f.t0)/(e.t1-f.t0))):Math.min(1,age/.408);
  const progress=pre?.024*q:Math.max(.025,1-(1-q)**1.4);
  // Compare with the native portal selection: own world x to own x ± radius in this lane.
  const surf=near+dir*r*progress,x=laneX(surf),y=laneY(e.lane,x);
  const w=pre?13+q*9:23+27*Math.sin(q*Math.PI),across=(pre?22+q*8:46+14*Math.sin(q*3.14));
  const h=pre?10+q*17:31+23*Math.sin(Math.PI*Math.min(1,q*.94)),a=pre?.40+q*.49:.94*Math.min(1,(.52-age)/.17);
  gl.uniform2f(u.Center,x,y);gl.uniform2f(u.Turn,1,0);gl.uniform1f(u.Dir,dir);
  function paint(o,dx,dy,dz,alpha){
   gl.uniform3f(u.Scale,dx,dy,dz);gl.uniform1f(u.Opacity,alpha);
   s.bind(o.b);gl.drawArrays(gl.TRIANGLES,0,o.count);
  }
  try{
   paint(m.lava,w,across,h,a);
   paint(m.edge,w,across,h,a*.85);
   if(!pre||q>.45)paint(m.grit,w*1.08,across,h*.94,a*(LOW_POWER_DEVICE?.54:.74));
  }finally{s.bind(s.windBuffer);}
  return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
