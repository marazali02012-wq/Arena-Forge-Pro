const afV310QuakeQueue=[],afV310QuakeMeshes=new WeakMap();
function afV310QuakePulse(ev){
 if(!Number.isInteger(ev.lane)||ev.lane<0||ev.lane>2)return;
 afV310QuakeQueue.push({born:elapsed,lane:ev.lane,team:ev.side.team,wave:ev.hits});
 if(afV310QuakeQueue.length>12)afV310QuakeQueue.shift();
}
function afV310QuakeMesh(s){
 let m=afV310QuakeMeshes.get(s);if(m)return m;
 const f=[],low=LOW_POWER_DEVICE,n=low?4:6;
 const tri=(a,b,c,k)=>{
  const x=b.map((v,i)=>v-a[i]),y=c.map((v,i)=>v-a[i]);
  const N=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],d=Math.hypot(...N);if(d<1e-8)return;
  for(const p of [a,b,c])f.push(...p,...N.map(v=>v/d),k);
 };
 const chamber=(x,y,r,w,h,v)=>{
  const b=[],e=[],sides=low?4:5;
  for(let i=0;i<sides;i++){
   const t=i*Math.PI*2/sides,p=.87+.16*Math.sin(i*4.67+v);
   b.push([x+r*Math.cos(t)*p,y+w*Math.sin(t)*p,-.13]);
   e.push([x+r*Math.cos(t)*p*.67+.075*Math.sin(v*3.9),y+w*Math.sin(t)*p*.74,.21+.15*Math.sin(i*6.31+v)]);
  }
  const roof=[x+.095*Math.sin(v),y+.052*Math.cos(v),h],ground=[x,y,-.13];
  for(let j=0;j<sides;j++){const k=(j+1)%sides;
   tri(b[j],b[k],e[k],-24.1);tri(b[j],e[k],e[j],-24.1);
   tri(e[j],e[k],roof,-24.48-.22*Math.sin(v+j));tri(b[k],b[j],ground,-24.1);
  }
 };
 for(let i=0;i<n;i++){
  const x=(i/(n-1)-.5)*.82,y=Math.sin(i*4.3)*.11;
  chamber(x,y>.0?y+.125:y-.125,.093+.028*Math.sin(i),.13+.055*Math.cos(i),.31+.66*Math.pow(Math.sin(i*7.41+.6),2),i*.873);
 }
 for(let i=0;i<8;i++){
  const a=i/8-.5,b=(i+1)/8-.5,ya=Math.sin(i*2.16)*.11,yb=Math.sin((i+1)*2.16)*.11;
  const v=[a,ya-.048,0],w=[b,yb-.041,.04],u=[a,ya+.042,.10],t=[b,yb+.04,.07],d=[a,ya-.05,-.10],e=[b,yb-.045,-.10];
  tri(v,w,t,-26.31);tri(v,t,u,-26.31);tri(v,d,e,-25.6);tri(v,e,w,-25.6);
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No quake mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(f),gl.STATIC_DRAW);
 m={buffer,count:f.length/7};afV310QuakeMeshes.set(s,m);return m;
}
function afV310QuakeDraw(now){
 for(let i=afV310QuakeQueue.length-1;i>=0;i--){const a=now-afV310QuakeQueue[i].born;if(a<0||a>=.53)afV310QuakeQueue.splice(i,1);}
 if(!afV310QuakeQueue.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310QuakeMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const n=LOW_POWER_DEVICE?3:5,limit=n*2;
  let used=0;
  for(const a of afV310QuakeQueue){
   for(let i=0;i<n;i++){
    if(used>=limit)return;
    const x=(i+.5)/n,t=(now-a.born-Math.abs(x-.5)*.14)/.42;
    if(t<0||t>=1)continue;
    const xx=laneX(x),factor=a.wave===4?1.18:1,rise=Math.pow(Math.sin(Math.PI*Math.pow(t,.65)),1.3);
    gl.uniform2f(u.Center,xx,laneY(a.lane,xx)-3);
    const zig=(i+a.wave+a.lane)%2?1:-1,tilt=zig*(.10+.04*(i%3));gl.uniform1f(u.Dir,zig);gl.uniform2f(u.Turn,Math.cos(tilt),Math.sin(tilt));
    gl.uniform3f(u.Scale,W*.83/n,19+3*a.lane,(39+4*a.lane)*(1+.13*Math.cos(i*2.31+a.wave))*factor);
    gl.uniform3f(u.Quake,Math.max(0,rise),t,a.team==='ally'?1:-1);
    gl.uniform1f(u.Opacity,Math.min(1,.21+8*t,(1-t)*5.5));
    try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
    finally{s.bind(s.windBuffer);}
    if(s.lost())return;used++;
   }
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
