const afV310Fractures=[],afV310FractureMeshes=new WeakMap();
function afV310FractureNote(ev){
 if(!Number.isInteger(ev.lane)||ev.lane<0||ev.lane>2||!Number.isFinite(ev.x))return;
 afV310Fractures.push({born:elapsed,x:ev.x,lane:ev.lane,dir:ev.side.team==='ally'?1:-1});
 if(afV310Fractures.length>8)afV310Fractures.shift();
}
function afV310FractureMesh(s){
 let m=afV310FractureMeshes.get(s);if(m)return m;
 const v=[],low=LOW_POWER_DEVICE;
 const f=(a,b,c,k)=>{
  const u=b.map((x,i)=>x-a[i]),w=c.map((x,i)=>x-a[i]),n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]],d=Math.hypot(...n);
  if(d<1e-8)return;for(const p of [a,b,c])v.push(...p,...n.map(x=>x/d),k);
 };
 const crystals=low?5:9;
 for(let c=0;c<crystals;c++){
  const cx=(c/(crystals-1)-.5)*1.73,cy=.23*Math.sin(c*2.72),h=.45+.54*(.5+.5*Math.cos(c*1.77))+.31*(1-Math.abs(cx));
  const n=low?5:6,w=.108+.065*Math.abs(Math.cos(c*3.03)),r=.17+.05*Math.sin(c*3.91),lean=.09+.07*Math.cos(c*3.03);
  const loop=(z,g,slant)=>Array.from({length:n},(_,i)=>{
   const a=2*Math.PI*i/n,p=.9+.12*Math.cos(c+i*2.7);return [cx+w*g*p*Math.cos(a)+lean*slant,cy+r*g*p*Math.sin(a),z*(1+.10*Math.sin(c+i*3.01))];
  });
  const a=loop(-.03,1,0),b=loop(h*.42,.88,.21),d=loop(h*.78,.58,.75),tip=[cx+lean,cy+.018,h],base=[cx,cy,-.03];
  for(let i=0;i<n;i++){
   const j=(i+1)%n,k=-33.22-.31*(i%2),l=-33.65-.21*(i%3);
   f(a[i],a[j],b[j],k);f(a[i],b[j],b[i],k);
   f(b[i],b[j],d[j],l);f(b[i],d[j],d[i],l);
   f(d[i],d[j],tip,-34.64-.10*(i%3));f(a[j],a[i],base,-33.10);
  }
 }
 const cuts=low?12:20;
 for(let i=0;i<cuts;i++){
  const a=i*Math.PI*2/cuts,b=(i+1)*Math.PI*2/cuts,T=[Math.cos(a)*.99,Math.sin(a)*.61,-.03],R=[Math.cos(b)*.99,Math.sin(b)*.61,-.03];
  const t=[Math.cos(a)*.64,Math.sin(a)*.45,.02+.02*Math.sin(i)],r=[Math.cos(b)*.69,Math.sin(b)*.45,.03],z=[0,0,-.03];
  f(T,R,r,-35.71);f(T,r,t,-35.71);f(t,r,z,-35.42);
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No fracture mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);
 m={buffer,count:v.length/7};afV310FractureMeshes.set(s,m);return m;
}
function afV310FractureDraw(now){
 for(let i=afV310Fractures.length-1;i>=0;i--){const q=now-afV310Fractures[i].born;if(q<0||q>=.74)afV310Fractures.splice(i,1);}
 if(!afV310Fractures.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310FractureMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  for(const a of afV310Fractures.slice(LOW_POWER_DEVICE?-3:-5)){
   const t=(now-a.born)/.74,x=laneX(a.x),y=laneY(a.lane,x);
   const rise=Math.min(1,.21+t*6)*Math.pow(1-t,.49);
   gl.uniform2f(u.Center,x,y-3);gl.uniform1f(u.Dir,a.dir);gl.uniform2f(u.Turn,1,0);
   gl.uniform3f(u.Scale,W*.1092,22+2*a.lane,35+3*a.lane);
   gl.uniform3f(u.Fracture,rise,t,a.dir);
   gl.uniform1f(u.Opacity,Math.min(.94,.46+8*t,(1-t)*3.7));
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
   finally{s.bind(s.windBuffer);}
   if(s.lost())return;
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
