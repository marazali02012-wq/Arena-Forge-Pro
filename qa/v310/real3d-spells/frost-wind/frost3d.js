const afV310FrostWaves=[],afV310FrostMeshes=new WeakMap();
function afV310FrostCast(ev){
 if(!Number.isInteger(ev.lane)||ev.lane<0||ev.lane>2)return;
 afV310FrostWaves.push({time:elapsed,lane:ev.lane,dir:ev.side.team==='ally'?1:-1});
 if(afV310FrostWaves.length>6)afV310FrostWaves.shift();
}
function afV310FrostMesh(s){
 let m=afV310FrostMeshes.get(s);if(m)return m;
 const out=[],low=LOW_POWER_DEVICE,n=low?12:24;
 const emit=(a,b,c,kind)=>{
  const x=b.map((v,i)=>v-a[i]),y=c.map((v,i)=>v-a[i]);
  const q=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],d=Math.hypot(...q);
  if(d<1e-8)return;for(const p of [a,b,c])out.push(...p,...q.map(u=>u/d),kind);
 };
 for(let band=0;band<(low?2:3);band++){
  const sides=low?4:5;
  function p(i,j){
   const t=i/n,tw=t*9.8+band*2.61,k=Math.PI*2*j/sides,r=.13+.56*Math.pow(t,.8);
   const width=.010+(band===0?.081:band===1?.045:.033)*Math.pow(Math.sin(Math.PI*t),.78)*(1+.22*Math.sin(t*18+band));
   return [.53-t,Math.sin(tw)*r+Math.cos(k)*width, .43+Math.cos(tw)*r*.69+Math.sin(k)*width];
  }
  for(let i=0;i<n;i++)for(let j=0;j<sides;j++){
   const k=(j+1)%sides,a=p(i,j),b=p(i,k),c=p(i+1,j),d=p(i+1,k);
   emit(a,c,b,-27.21-band*.19);emit(b,c,d,-27.21-band*.19);
  }
 }
 for(let i=0;i<(low?7:13);i++){
  const x=.48-i*.79/(low?6:12),y=.44*Math.sin(i*2.39),z=.52+.37*Math.cos(i*3.61);
  const r=.071+.036*Math.cos(i*4.55),q=.020+.014*Math.abs(Math.sin(i*4.31)),h=.17+.16*Math.abs(Math.sin(i*7.42));
  const a=[x+.009,y,z+h],b=[x-.022,y,z-h*.42],base=[[x-q,y,z],[x,y+r,z],[x+q,y,z],[x,y-r,z]];
  for(let j=0;j<4;j++){emit(a,base[j],base[(j+1)%4],-28.66);emit(b,base[(j+1)%4],base[j],-28.29);}
 }
 const gl=s.gl,buf=gl.createBuffer();if(!buf)throw Error('No frost mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(out),gl.STATIC_DRAW);
 m={buffer:buf,count:out.length/7};afV310FrostMeshes.set(s,m);return m;
}
function afV310FrostDraw(now){
 for(let i=afV310FrostWaves.length-1;i>=0;i--){const t=now-afV310FrostWaves[i].time;if(t<0||t>=.94)afV310FrostWaves.splice(i,1);}
 if(!afV310FrostWaves.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310FrostMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const count=LOW_POWER_DEVICE?3:4;
  for(const a of afV310FrostWaves.slice(-count)){
   const q=(now-a.time)/.94,at=.11+.78*(a.dir===1?q:1-q),x=laneX(at);
   const angle=a.dir*(q*.96-.38);
   gl.uniform2f(u.Center,x,laneY(a.lane,x)-5);
   gl.uniform1f(u.Dir,a.dir);gl.uniform2f(u.Turn,Math.cos(angle),Math.sin(angle));
   gl.uniform3f(u.Scale,W*(.31+.15*Math.sin(Math.PI*q)),30+3*a.lane,33+6*a.lane);
   gl.uniform1f(u.Opacity,Math.min(.94,.16+q*8,(1-q)*4.9));
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
   finally{s.bind(s.windBuffer);}
   if(s.lost())return;
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
