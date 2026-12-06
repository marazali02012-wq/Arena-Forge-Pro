let afV310ObeliskIds=new WeakMap(),afV310ObeliskSeq=0;
const afV310ObeliskMarks=[],afV310ObeliskMeshes=new WeakMap();
function afV310ObeliskNote(u,breaks){
 if(!u||!Number.isFinite(u.x)||!Number.isInteger(u.lane)||u.lane<0||u.lane>2)return;
 let r=afV310ObeliskIds.get(u);
 if(!breaks){r={key:++afV310ObeliskSeq,done:false};afV310ObeliskIds.set(u,r);}
 else if(!r||r.done||u.hp>0||u._expired)return;
 if(breaks){r.done=true;for(let i=afV310ObeliskMarks.length-1;i>=0;i--)if(afV310ObeliskMarks[i].key===r.key)afV310ObeliskMarks.splice(i,1);}
 afV310ObeliskMarks.push({x:u.x,lane:u.lane,team:u.team,t:elapsed,key:r.key,phase:breaks?1:0});
 if(afV310ObeliskMarks.length>16)afV310ObeliskMarks.shift();
}
function afV310ObeliskMesh(s){
 let m=afV310ObeliskMeshes.get(s);if(m)return m;
 const pts=[],low=LOW_POWER_DEVICE;
 const tri=(a,b,c,k)=>{
  const q=b.map((v,i)=>v-a[i]),r=c.map((v,i)=>v-a[i]),n=[q[1]*r[2]-q[2]*r[1],q[2]*r[0]-q[0]*r[2],q[0]*r[1]-q[1]*r[0]],d=Math.hypot(...n);
  if(d<1e-8)return;for(const u of [a,b,c])pts.push(...u,...n.map(x=>x/d),k);
 };
 const n=low?4:6;
 const levels=[[-.035,.56,.00],[.13,.57,.02],[.30,.38,.01],[.77,.28,.06],[1.09,.20,.10]];
 const rings=levels.map(([z,r,x],j)=>Array.from({length:n},(_,i)=>{
  const a=Math.PI/6+i*Math.PI*2/n,spread=1+.035*Math.cos(i*7.31);return [x+r*Math.cos(a)*spread,.78*r*Math.sin(a)*spread,z+Math.sin(i*4.37)*.021*j];
 }));
 for(let i=0;i<n;i++){
  const j=(i+1)%n;
  for(let h=0;h<rings.length-1;h++){
   const a=rings[h],b=rings[h+1],k=h<=1?-45.23:-45.69-.13*(i%3);
   tri(a[i],a[j],b[j],k);tri(a[i],b[j],b[i],k);
  }
  const a=rings[0],b=rings.at(-1);
  tri(a[j],a[i],[0,0,-.036],-45.12);tri(b[i],b[j],[.13,.02,1.33],-46.64);
 }
 const glyph=low?8:15;
 for(let i=0;i<glyph;i++){
  const a=i*Math.PI*2/glyph,b=(i+.48)*Math.PI*2/glyph;
  const p=(u,r)=>[Math.cos(u)*r,Math.sin(u)*r*.66,.09];
  const d=p(a,1.),e=p(b,1.),f=p(b,.87),g=p(a,.87);
  tri(d,e,f,-47.51);tri(d,f,g,-47.51);
 }
 const debris=low?8:13;
 for(let i=0;i<debris;i++){
  const t=i*2.39996,r=.31+.038*(i%7),x=Math.cos(t)*r,y=Math.sin(t)*r*.8,z=.23+.8*Math.abs(Math.sin(i*4.46));
  const w=.08+.055*Math.cos(i*3.35),h=.15+.11*Math.abs(Math.sin(i*3.8)),xy=[[x-w,y,z],[x,y+w,z],[x+w,y,z],[x,y-w,z]];
  for(let j=0;j<4;j++){tri([x-.04,y,z+h],xy[j],xy[(j+1)%4],-48.41);tri([x+.03,y,z-h*.74],xy[(j+1)%4],xy[j],-48.12);}
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No stone mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(pts),gl.STATIC_DRAW);
 m={buffer,count:pts.length/7};afV310ObeliskMeshes.set(s,m);return m;
}
function afV310ObeliskDraw(now){
 for(let i=afV310ObeliskMarks.length-1;i>=0;i--){const a=afV310ObeliskMarks[i],t=now-a.t;if(t<0||t>=(a.phase?.56:.71))afV310ObeliskMarks.splice(i,1);}
 if(!afV310ObeliskMarks.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310ObeliskMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  for(const a of afV310ObeliskMarks.slice(LOW_POWER_DEVICE?-4:-7)){
   const x=laneX(a.x),y=laneY(a.lane,x),q=(now-a.t)/(a.phase?.56:.71),d=a.team==='ally'?1:-1,tilt=d*(a.phase?.5*q:.24*(1-q));
   gl.uniform2f(u.Center,x,y-2);gl.uniform1f(u.Dir,d);gl.uniform2f(u.Turn,Math.cos(tilt),Math.sin(tilt));
   gl.uniform3f(u.Scale,27+2*a.lane,13+2*a.lane,37+4*a.lane);
   gl.uniform3f(u.Obelisk,q,a.phase,d);
   gl.uniform1f(u.Opacity,Math.min(.96,.42+7*q,(1-q)*4.8));
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
   finally{s.bind(s.windBuffer);}
   if(s.lost())return;
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
