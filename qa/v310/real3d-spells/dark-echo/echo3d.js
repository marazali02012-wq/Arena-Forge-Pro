const afV310EchoTokens=new WeakMap(),afV310EchoVfx=[],afV310EchoMeshes=new WeakMap();
function afV310EchoReady(side,ev,token){
 if(ev.sp?.id!=='al_death'||!token)return;
 const ref={team:side.team,side,token};afV310EchoTokens.set(token,ref);
 afV310EchoVfx.push({ref,lane:ev.lane,x:side.team==='ally'?.095:.905,t:elapsed,mode:0,u:null});
 if(afV310EchoVfx.length>24)afV310EchoVfx.shift();
}
function afV310EchoBirth(side,token,u){
 const ref=afV310EchoTokens.get(token);
 if(!ref||ref.side!==side||!u||!u.isEcho||u.team!==ref.team||!Number.isFinite(u.x)||!Number.isInteger(u.lane))return;
 afV310EchoVfx.push({ref,lane:u.lane,x:u.x,t:elapsed,mode:1,u});
 if(afV310EchoVfx.length>24)afV310EchoVfx.shift();
}
function afV310EchoMesh(s){
 let m=afV310EchoMeshes.get(s);if(m)return m;
 const pts=[],lo=LOW_POWER_DEVICE,sections=[];
 function tri(a,b,c,k){
  const q=b.map((v,i)=>v-a[i]),r=c.map((v,i)=>v-a[i]),n=[q[1]*r[2]-q[2]*r[1],q[2]*r[0]-q[0]*r[2],q[0]*r[1]-q[1]*r[0]],d=Math.hypot(...n);
  if(d>1e-8)for(const p of [a,b,c])pts.push(...p,...n.map(x=>x/d),k);
 }
 function quad(a,b,c,d,k){tri(a,b,c,k);tri(a,c,d,k);}
 function range(a){sections.push([a,pts.length/7-a]);}
 let a=pts.length/7,n=lo?8:13;
 const seal=(q,r,z)=>[r*Math.cos(q),r*.67*Math.sin(q),z];
 for(let i=0;i<n;i++){
  const t=i*Math.PI*2/n,d=t+.44*Math.PI*2/n;
  const b=seal(t,1,.05),c=seal(d,1,.05),e=seal(d,.75,.11),f=seal(t,.76,.11);
  quad(b,c,e,f,-63.45);quad(c,b,seal(t,1,-.035),seal(d,1,-.035),-63.72);
  tri(seal(t,.49,.09),seal(d,.52,.10),seal((d+t)*.5,.69,.20),-64.60);
 }
 for(let i=0;i<4;i++){
  const u=i*1.57,r=.31,x=Math.cos(u)*r,y=Math.sin(u)*r;
  tri([x-.10,y,.07],[x+.10,y,.07],[x,y+.15,.46],-64.76);
 }
 range(a);a=pts.length/7;n=lo?7:12;
 for(const side of [-1,1])for(let i=0;i<n;i++){
  const p=i/n,q=(i+1)/n;
  const ar=(t,r,z)=>[side*(.17+r*Math.cos(t*Math.PI*.5)),.13*Math.sin(t*5.1)*side+(r-.9)*.30,z+1.50*Math.sin(t*Math.PI*.5)];
  const A=ar(p,1,.10),B=ar(q,1,.10),C=ar(q,.79,.05),D=ar(p,.79,.05);
  const behind=p=>[p[0]-.04*side,p[1]-.19,p[2]-.06];
  quad(A,B,C,D,-65.30-i%3*.13);quad(B,A,behind(A),behind(B),-65.81);
  quad(D,C,behind(C),behind(D),-66.50);
  if(i%2===0)tri(ar(p,1.12,.08),ar((p+q)*.5,1.26,.10),ar(q,.88,.15),-66.75);
 }
 const cl=lo?6:10;
 for(let i=0;i<cl;i++){
  const t=i*2.39996,r=.42+(i%4)*.091,x=Math.cos(t)*r,y=Math.sin(t)*r*.8,z=.16+(i%5)*.18,W=.064+(i%3)*.023;
  const A=[x-W,y,z],B=[x,y-W,z],C=[x+W,y,z],D=[x,y+W,z],N=[x-.06,y,z-.17],T=[x+.04,y,z+.30];
  for(const [u,v] of [[A,B],[B,C],[C,D],[D,A]]){tri(u,v,T,-67.45);tri(v,u,N,-67.81);}
 }
 range(a);
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('Echo mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(pts),gl.STATIC_DRAW);
 m={buffer,sections};afV310EchoMeshes.set(s,m);return m;
}
function afV310EchoDraw(now){
 for(let i=afV310EchoVfx.length-1;i>=0;i--){
  const r=afV310EchoVfx[i];
  if(now-r.t>=(r.mode?.92:.59)||(!r.mode&&r.ref.side.echo!==r.ref.token))afV310EchoVfx.splice(i,1);
 }
 if(!afV310EchoVfx.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310EchoMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  for(const e of afV310EchoVfx.slice(LOW_POWER_DEVICE?-4:-7)){
   const d=e.ref.team==='ally'?1:-1,x=laneX(e.x),y=laneY(e.lane,x),k=(now-e.t)/(e.mode?.92:.59);
   const tilt=d*(e.mode?.12+.20*Math.sin(k*4):.33);
   gl.uniform2f(u.Center,x,y-3);gl.uniform1f(u.Dir,d);gl.uniform2f(u.Turn,Math.cos(tilt),Math.sin(tilt));
   gl.uniform3f(u.Scale,(e.mode?28:25)+e.lane*2,13+e.lane*2,(e.mode?28:23)+e.lane*2);
   gl.uniform3f(u.EchoGate,k,e.mode,d);
   gl.uniform1f(u.Opacity,Math.min(.96,.45+6*k,(1-k)*4.5));
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,...m.sections[e.mode]);}finally{s.bind(s.windBuffer);}
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
