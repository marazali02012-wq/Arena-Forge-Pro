// Each arc has the two real endpoints of the existing AF334 pass; no target search here.
const afV310ThornEdges=new WeakMap(),afV310ThornOrder=new WeakMap(),afV310ThornMeshes=new WeakMap();
let afV310ThornCount=0;
function afV310ThornRecord(f,from,to){
 const e=f.ev,order=afV310ThornOrder.get(e)||0;
 afV310ThornOrder.set(e,order+1);
 afV310ThornEdges.set(f,{order,source:from.uid,target:to.uid,lo:from._vis?.top,hi:to._vis?.top});
}
function afV310ThornMesh(s){
 let m=afV310ThornMeshes.get(s);if(m)return m;
 const v=[],low=LOW_POWER_DEVICE,n=low?8:12,nSpokes=low?4:6;
 function tri(a,b,c,k){
  const d=b.map((q,i)=>q-a[i]),e=c.map((q,i)=>q-a[i]);
  const n=[d[1]*e[2]-d[2]*e[1],d[2]*e[0]-d[0]*e[2],d[0]*e[1]-d[1]*e[0]],l=Math.hypot(...n);
  if(l>1e-8)for(const p of [a,b,c])v.push(...p,...n.map(x=>x/l),k);
 }
 function tube(points,radius,k,spokes=nSpokes){
  const rows=points.map(([x,y,z],i)=>Array.from({length:spokes},(_,j)=>{
   const a=(j+.5)*Math.PI*2/spokes,r=radius*(.69+.31*Math.sin(Math.PI*i/(points.length-1)));
   return [x,y+Math.cos(a)*r,z+Math.sin(a)*r];
  }));
  for(let i=1;i<rows.length;i++)for(let j=0;j<spokes;j++){
   const m=(j+1)%spokes,p=rows[i-1],q=rows[i];
   tri(p[j],q[j],q[m],k);tri(p[j],q[m],p[m],k);
  }
 }
 const main=Array.from({length:n+1},(_,i)=>{
  const q=i/n,s=Math.sin(Math.PI*q),y=Math.sin(i*13.611)*s*.32,z=(.34+Math.cos(i*21.73)*.57)*s;
  return [q-.5,y,z];
 });
 tube(main,.106,-15.54);tube(main,.28,-14.26);
 for(let j=0;j<(low?2:4);j++){
  const idx=Math.round(n*(.24+j*.16)),p=main[idx],dir=j%2?-1:1;
  tube([p,[p[0]+.058,p[1]+.41*dir,p[2]+.16],[p[0]+.109,p[1]+.83*dir,p[2]-.28],
    [p[0]+.141,p[1]+1.1*dir,p[2]-.07]],.10,-14.83,4);
 }
 for(const x of [-.5,.5]){
  const p=[x,0,.52],q=[x,0,-.44],a=[[x+.008,.45,0],[x-.018,0,.106],[x-.008,-.45,0],[x+.018,0,-.106]];
  for(let i=0;i<4;i++){tri(p,a[i],a[(i+1)%4],-15.95);tri(q,a[(i+1)%4],a[i],-15.08);}
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No thorn arc buffer');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);
 m={buffer,count:v.length/7};afV310ThornMeshes.set(s,m);return m;
}
function afV310ThornDraw(f,age,px,x0,y0,x1,y1){
 const r=afV310ThornEdges.get(f);if(!r||afV310ThornCount>=(LOW_POWER_DEVICE?8:12))return false;
 const t=age-r.order*.015;if(t<.021||!(age<f.life))return false;
 const dx=x1-x0;
 if(Math.abs(dx)<3)return false; // stock effect still draws almost co-located targets
 const a0=Number.isFinite(r.lo)?y0+px*.55-r.lo*.53:y0,a1=Number.isFinite(r.hi)?y1+px*.55-r.hi*.53:y1;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310ThornMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  gl.uniform2f(u.Center,(x0+x1)*.5,(a0+a1)*.5);
  gl.uniform3f(u.ThornArc,dx,a1-a0,t/.25+r.order*.09);
  gl.uniform3f(u.Scale,Math.abs(dx),Math.max(9,Math.min(21,Math.abs(dx)*.20)),Math.max(5,Math.min(16,Math.abs(dx)*.14)));
  gl.uniform2f(u.Turn,1,0);gl.uniform1f(u.Dir,1);
  gl.uniform1f(u.Opacity,Math.min(1,.31+t*22,(f.life-age)/.065));
  try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
  finally{s.bind(s.windBuffer);}
  if(s.lost())return false;
  afV310ThornCount++;return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
