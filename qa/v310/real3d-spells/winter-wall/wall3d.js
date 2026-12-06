let afV310WallOwned=new WeakMap(),afV310WallSeq=0;
const afV310WallFx=[],afV310WallMeshes=new WeakMap();
function afV310WallAdd(b,phase){
 if(!b||!Number.isFinite(b.x)||!Number.isInteger(b.lane)||b.lane<0||b.lane>2)return;
 if(phase===0)afV310WallOwned.set(b,++afV310WallSeq);
 const key=afV310WallOwned.get(b);
 if(!key)return;
 if(phase!==0){for(let i=afV310WallFx.length-1;i>=0;i--)if(afV310WallFx[i].key===key)afV310WallFx.splice(i,1);}
 afV310WallFx.push({time:elapsed,lane:b.lane,x:b.x,side:b.team,phase,key});
 if(afV310WallFx.length>22)afV310WallFx.shift();
}
function afV310WallMesh(s){
 let m=afV310WallMeshes.get(s);if(m)return m;
 const v=[],low=LOW_POWER_DEVICE,n=low?3:5;
 const put=(a,b,c,k)=>{
  const u=b.map((q,i)=>q-a[i]),w=c.map((q,i)=>q-a[i]),n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]],d=Math.hypot(...n);
  if(d<1e-8)return;
  for(const p of [a,b,c])v.push(...p,...n.map(q=>q/d),k);
 };
 for(let i=0;i<n;i++){
  const x=(i/(n-1)-.5)*1.54,h=.81+.41*Math.cos(i*2.41+.7),y=.055*Math.sin(i*2),d=.72+.14*Math.cos(i*4.71);
  const s=low?6:8,base=[],mid=[],roof=[];
  for(let j=0;j<s;j++){
   const a=j*Math.PI*2/s,rx=(.23+.038*Math.sin(i))*Math.cos(a),ry=d*Math.sin(a);
   base.push([x+rx,y+ry,-.02]);mid.push([x+rx*.98-.028,y+ry*.88,h*.64]);
   roof.push([x+rx*.71+.07*Math.sin(i+1),y+ry*.63+.09,h*(.86+.15*Math.cos(a+i))]);
  }
  const top=[x+.11*Math.sin(i+.3),y+.08,h*1.10],ground=[x,y,-.025];
  for(let j=0;j<s;j++){
   const k=(j+1)%s,c=j%2?-37.22:-37.51,d=j%2?-37.79:-38.17;
   put(base[j],base[k],mid[k],c);put(base[j],mid[k],mid[j],c);
   put(mid[j],mid[k],roof[k],d);put(mid[j],roof[k],roof[j],d);
   put(roof[j],roof[k],top,-38.71);put(base[k],base[j],ground,-37.10);
  }
 }
 for(let i=0;i<(low?7:12);i++){
  const t=i*2.39996,x=Math.cos(t)*(.29+.092*(i%5)),y=Math.sin(t)*.52,z=.28+.71*Math.sin(i*6.07)*Math.sin(i*6.07);
  const r=.035+.039*Math.abs(Math.cos(i*4.71)),q=.10+.12*Math.abs(Math.cos(i*3.41));
  const a=[x+.015,y,z+q],b=[x-.015,y,z-q*.78],e=[[x-r,y,z],[x,y+r*.77,z],[x+r,y,z],[x,y-r*.77,z]];
  for(let j=0;j<4;j++){put(a,e[j],e[(j+1)%4],-39.72);put(b,e[(j+1)%4],e[j],-39.51);}
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No wall mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);
 m={buffer,count:v.length/7};afV310WallMeshes.set(s,m);return m;
}
function afV310WallDraw(now){
 for(let i=afV310WallFx.length-1;i>=0;i--){const a=afV310WallFx[i],t=now-a.time;if(t<0||t>=(a.phase===0?.68:a.phase===1?.51:.56))afV310WallFx.splice(i,1);}
 if(!afV310WallFx.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310WallMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  for(const a of afV310WallFx.slice(LOW_POWER_DEVICE?-6:-10)){
   const t=(now-a.time)/(a.phase===0?.68:a.phase===1?.51:.56),x=laneX(a.x),y=laneY(a.lane,x);
   const dir=a.side==='ally'?1:-1;
   gl.uniform2f(u.Center,x,y-2);gl.uniform1f(u.Dir,dir);gl.uniform2f(u.Turn,1,0);
   gl.uniform3f(u.Scale,23+3*a.lane,10+2*a.lane,36+6*a.lane);
   gl.uniform3f(u.FrozenWall,t,a.phase,dir);
   gl.uniform1f(u.Opacity,Math.min(.94,.5+8*t,(1-t)*4.4));
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
   finally{s.bind(s.windBuffer);}
   if(s.lost())return;
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
