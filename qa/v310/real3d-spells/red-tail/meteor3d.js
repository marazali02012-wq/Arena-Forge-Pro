// Kızıl Kuyruk: one cast trajectory, no added damage, burn or persistent area.
const afV310RealMeteorMeshes=new WeakMap();
function afV310RealMeteorMesh(s){
 let m=afV310RealMeteorMeshes.get(s);if(m)return m;
 const rock=[],tail=[],impact=[];
 const sub=(a,b)=>a.map((v,i)=>v-b[i]);
 function face(dst,a,b,c,k){
  const p=sub(b,a),q=sub(c,a),x=[p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]],l=Math.hypot(...x)||1;
  for(const t of [a,b,c])dst.push(...t,...x.map(v=>v/l),k);
 }
 const TAU=Math.PI*2,n=LOW_POWER_DEVICE?9:14,bands=LOW_POWER_DEVICE?5:8;
 const core=[];
 for(let j=0;j<=bands;j++){
  const b=Math.PI*j/bands;
  core.push(Array.from({length:n},(_,i)=>{
   const a=TAU*(i+(j%2)*.38)/n,noise=(j===0||j===bands)?0:Math.sin(i*3.1+j*2.6)*.11+Math.cos(i*.81+j*4.7)*.07;
   const p=(.89+noise+.06*Math.cos(b))*Math.sin(b);
   return [Math.cos(a)*p,Math.sin(a)*p*.83,Math.cos(b)*(.85+noise*.35)];
  }));
 }
 for(let j=0;j<bands;j++)for(let i=0;i<n;i++){
  const k=(i+1)%n,a=core[j][i],b=core[j][k],c=core[j+1][k],d=core[j+1][i],shade=8.12+((i*71+j*13)%13)*.027;
  face(rock,a,c,b,shade);face(rock,a,d,c,shade+.065);
  if((i+3*j)%5<2&&j>0&&j<bands-1){
   const mix=(p,q,f)=>p.map((x,k)=>x+(q[k]-x)*f);
   const top=mix(a,b,.18),bottom=mix(d,c,.14),mid=mix(top,bottom,.56).map((x,k)=>x+(c[k]-d[k])*.10);
   const up=(p,k)=>p.map(x=>x*k);
   const mt=mix(mid,b,.051),bt=mix(bottom,c,.052),tt=mix(top,b,.050);
   face(rock,up(top,1.022),up(mid,1.035),up(mt,1.035),9.24);
   face(rock,up(top,1.022),up(mt,1.035),up(tt,1.024),9.22);
   face(rock,up(mid,1.035),up(bottom,1.023),up(bt,1.021),9.12);
   face(rock,up(mid,1.035),up(bt,1.021),up(mt,1.035),9.17);
  }
 }
 // Open curling fire ribbons around the flight direction; visible even without billboards.
 const r=LOW_POWER_DEVICE?3:6,mx=LOW_POWER_DEVICE?11:17;
 function flame(i,j,f){
  const q=j/mx,a=i*TAU/r+q*2.62,w=(.69+.32*Math.sin(q*Math.PI))*(1-q)*(.82+.15*Math.cos(i*4.3));
  const d=q*(2.92+i%3*.24),inner=((f-.5)*.57);
  return [d*.52+Math.cos(a)*w*(1+inner),Math.sin(a)*w*(1+inner),d+Math.cos(a)*w*.32];
 }
 for(let i=0;i<r;i++)for(let j=0;j<mx;j++)for(let k=0;k<3;k++){
  const a=flame(i,j,k/3),b=flame(i,j+1,k/3),c=flame(i,j+1,(k+1)/3),d=flame(i,j,(k+1)/3);
  const hot=9.62+(k===1?.37:0)+(1-j/mx)*.42;face(tail,a,b,c,hot);face(tail,a,c,d,hot+.04);
 }
 // Solid fragments briefly rise from the actual impact point. No ground hazard is drawn.
 for(let i=0;i<(LOW_POWER_DEVICE?7:13);i++){
  const a=i*2.39996,d=.23+i%5*.17,p=[Math.cos(a)*d,Math.sin(a)*d*.86,.11+i%4*.16];
  const k=.10+i%3*.032,x=[p[0]+k,p[1],p[2]-.03],y=[p[0],p[1]+k,p[2]-.04],z=[p[0]-k,p[1]-.04,p[2]-.08],h=[p[0],p[1],p[2]+k*1.25];
  face(impact,h,x,y,9.52);face(impact,h,y,z,8.48);face(impact,h,z,x,9.13);face(impact,x,z,y,8.37);
 }
 function gpu(xs){const buf=s.gl.createBuffer();s.gl.bindBuffer(s.gl.ARRAY_BUFFER,buf);s.gl.bufferData(s.gl.ARRAY_BUFFER,new Float32Array(xs),s.gl.STATIC_DRAW);return {buf,count:xs.length/7};}
 m={rock:gpu(rock),tail:gpu(tail),impact:gpu(impact)};afV310RealMeteorMeshes.set(s,m);return m;
}
function afV310RealMeteor(f,now,pre){
 const ev=f.ev;
 if(!ev||ev.sp.id!=='ru_lava'||ev.fizzled||!Number.isFinite(ev.x))return false;
 const age=now-ev.t1;if(!pre&&(!ev.done||age<0||age>.28))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310RealMeteorMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const [x,y]=af327EvCenter(f),dir=ev.side.team==='ally'?1:-1;
  function paint(mesh,xx,yy,kx,ky,kz,turn,alpha){
   gl.uniform2f(u.Center,xx,yy);gl.uniform3f(u.Scale,kx,ky,kz);gl.uniform1f(u.Dir,dir);
   gl.uniform2f(u.Turn,Math.cos(turn),Math.sin(turn));gl.uniform1f(u.Opacity,alpha);
   s.bind(mesh.buf);gl.drawArrays(gl.TRIANGLES,0,mesh.count);
  }
  try{
   if(pre){
    const q=Math.max(0,Math.min(1,(now-f.t0)/(ev.t1-f.t0))),ease=q*q;
    const start=Math.max(47,y-Math.min(y-H*.11,H*.38)),fall=(y-start)*(1-ease),xx=x+dir*fall*.27,yy=y-fall-8;
    const size=(LOW_POWER_DEVICE?28:34)*(.69+ease*.31);
    paint(m.tail,xx+dir*size*.20,yy-size*.20,size*.91,size*.88,size*(.96+.28*q),-.26+.15*Math.sin(q*13),.89);
    paint(m.rock,xx,yy,size,size*.93,size*.90,-.70+q*3.1,.99);
   }else{
    const p=age/.28,fade=Math.min(1,(.28-age)/.105);
    paint(m.impact,x,y,23+p*65,21+p*52,24+p*25,-.28+p*.70,fade*.85);
   }
  }finally{s.bind(s.windBuffer);}
  return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
