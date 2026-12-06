const afV310SealShapes=[],afV310SealMeshes=new WeakMap();
function afV310SealAdd(u,ev,prior){
 const end=u.frozenUntil||0;if(!(end>prior&&end>elapsed))return;
 const i=afV310SealShapes.findIndex(a=>a.u===u);
 const r={u,t:elapsed,end,team:ev.side.team,phase:0,x:u.x,lane:u.lane};
 if(i<0)afV310SealShapes.push(r);else afV310SealShapes[i]=r;
 if(afV310SealShapes.length>24)afV310SealShapes.shift();
}
function afV310SealMesh(s){
 let m=afV310SealMeshes.get(s);if(m)return m;
 const v=[],low=LOW_POWER_DEVICE,n=low?8:12;
 const tri=(a,b,c,k)=>{
  const u=b.map((p,i)=>p-a[i]),w=c.map((p,i)=>p-a[i]),q=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]],d=Math.hypot(...q);
  if(d<1e-8)return;for(const p of [a,b,c])v.push(...p,...q.map(a=>a/d),k);
 };
 for(let i=0;i<n;i++){
  const a=i*Math.PI*2/n,b=(i+1)*Math.PI*2/n,cr=.88+.18*Math.cos(i*2.34);
  const arc=(t,r,z)=>[Math.cos(t)*r,Math.sin(t)*r*.70,z];
  const D=arc(a,1.,.08),E=arc(b,1.,.08),F=arc(a,.81,.22),G=arc(b,.81,.22);
  tri(D,E,G,-42.69);tri(D,G,F,-42.69);
  if(Math.abs(Math.sin(a))>.50&&Math.abs(Math.cos(a))<.6)continue;
  const r=.075+.05*Math.sin(i*4.21),h=.62+.41*Math.abs(Math.cos(i*2.09)),x=Math.cos(a)*cr,y=Math.sin(a)*cr*.7;
  const b0=[x-r*1.2,y-r,.12],b1=[x+r*1.2,y-r,.12],b2=[x+r*1.2,y+r,.12],b3=[x-r*1.2,y+r,.12];
  const m0=[x-r,y-r*.66,h*.63],m1=[x+r,y-r*.66,h*.63],m2=[x+r,y+r*.66,h*.63],m3=[x-r,y+r*.66,h*.63],p=[x*.83,y*.83,h];
  const base=[b0,b1,b2,b3],mid=[m0,m1,m2,m3];
  for(let j=0;j<4;j++){
   const k=(j+1)%4;
   tri(base[j],base[k],mid[k],-41.18-(j%2)*.23);tri(base[j],mid[k],mid[j],-41.18-(j%2)*.23);
   tri(mid[j],mid[k],p,-42.22);tri(base[k],base[j],[x,y,.12],-41.12);
  }
 }
 const count=low?8:14;
 for(let i=0;i<count;i++){
  const q=i*2.39996,r0=.84+.15*Math.cos(i*4.1),x=Math.cos(q)*r0,y=Math.sin(q)*r0*.75,z=.18+.72*Math.abs(Math.sin(i*4.31));
  const r=.045+.030*Math.abs(Math.sin(i*7.9)),a=[x,y,z+.12],b=[x-r*.2,y,z-.09],e=[[x-r,y,z],[x,y+r,z],[x+r,y,z],[x,y-r,z]];
  for(let j=0;j<4;j++){tri(a,e[j],e[(j+1)%4],-43.7);tri(b,e[(j+1)%4],e[j],-43.48);}
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No seal mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);
 m={buffer,count:v.length/7};afV310SealMeshes.set(s,m);return m;
}
function afV310SealDraw(now){
 for(let i=afV310SealShapes.length-1;i>=0;i--){
  const a=afV310SealShapes[i],u=a.u;
  if(a.phase===0){
   if(u.hp<=0||!units.includes(u)){afV310SealShapes.splice(i,1);continue;}
   if(now<Math.min(a.end,u.frozenUntil||0)){a.x=u.x;a.lane=u.lane;}
   else if((u.frozenUntil||0)>now){afV310SealShapes.splice(i,1);continue;}
   else{a.phase=1;a.t=now;a.x=u.x;a.lane=u.lane;}
  }else if(now-a.t>=.39)afV310SealShapes.splice(i,1);
 }
 if(!afV310SealShapes.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310SealMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  for(const a of afV310SealShapes.slice(LOW_POWER_DEVICE?-8:-13)){
   const t=a.phase?(now-a.t)/.39:now-a.t,x=laneX(a.x),y=laneY(a.lane,x),size=a.u._vis?.px||af320PxFor('hero',a.lane,1);
   const dir=a.team==='ally'?1:-1;
   gl.uniform2f(u.Center,x,y-1);gl.uniform1f(u.Dir,dir);gl.uniform2f(u.Turn,1,0);
   gl.uniform3f(u.Scale,Math.min(36,size*.54),Math.min(14,size*.22),Math.min(57,size*.84));
   gl.uniform3f(u.EternalSeal,t,a.phase,dir);
   gl.uniform1f(u.Opacity,a.phase?Math.max(0,(1-t)*.80):.69+.22*Math.exp(-t*2.0));
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
   finally{s.bind(s.windBuffer);}
   if(s.lost())return;
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
