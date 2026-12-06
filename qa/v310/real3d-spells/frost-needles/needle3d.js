const afV310Needles=[],afV310NeedleMeshes=new WeakMap();
function afV310NeedleContact(ev,unit,portal){
 if(!Number.isInteger(ev.lane)||ev.lane<0||ev.lane>2)return;
 const dir=ev.side.team==='ally'?1:-1,x=unit?.x??(dir===1?.98:.02);
 if(!Number.isFinite(x))return;
 afV310Needles.push({born:elapsed,x,lane:ev.lane,dir,portal:!!portal});
 if(afV310Needles.length>16)afV310Needles.shift();
}
function afV310NeedleMesh(s){
 let m=afV310NeedleMeshes.get(s);if(m)return m;
 const out=[],low=LOW_POWER_DEVICE;
 const tri=(a,b,c,k)=>{
  const x=b.map((v,i)=>v-a[i]),y=c.map((v,i)=>v-a[i]),n=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],d=Math.hypot(...n);
  if(d<1e-8)return;for(const p of [a,b,c])out.push(...p,...n.map(v=>v/d),k);
 };
 const rings=[[-.94,.042],[-.65,.108],[-.24,.072],[-.02,.143],[.35,.22],[.58,.132]];
 const n=low?4:6,base=rings.map(([x,w])=>Array.from({length:n},(_,i)=>{
  const t=i*Math.PI*2/n;return [x,Math.cos(t)*w,Math.sin(t)*w*1.5];
 }));
 for(let j=0;j<n;j++){
  const k=(j+1)%n;
  tri([-.99,0,0],base[0][k],base[0][j],-29.31);
  for(let i=0;i<base.length-1;i++){
   const q=-29.33-.32*(j%2)-(.14*i);tri(base[i][j],base[i][k],base[i+1][k],q);
   tri(base[i][j],base[i+1][k],base[i+1][j],q);
  }
  tri(base.at(-1)[j],base.at(-1)[k],[.91,0,.02],-30.22-(j%2)*.25);
 }
 const count=low?6:11;
 for(let i=0;i<count;i++){
  const t=i*2.39996,x=.20+.25*Math.cos(t),y=.32*Math.sin(t),z=.42+.27*Math.cos(i*7.17);
  const r=.039+.019*Math.cos(i*.82),q=.038+.019*Math.sin(i*3.6);
  const a=[x+r*.8,y,z+.12],b=[x-r*.7,y,z-.08],e=[[x-r,y,z],[x,y+q,z],[x+r,y,z],[x,y-q,z]];
  for(let k=0;k<4;k++){tri(a,e[k],e[(k+1)%4],-31.61);tri(b,e[(k+1)%4],e[k],-31.39);}
 }
 const gl=s.gl,buf=gl.createBuffer();if(!buf)throw Error('No needle mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(out),gl.STATIC_DRAW);
 m={buffer:buf,count:out.length/7};afV310NeedleMeshes.set(s,m);return m;
}
function afV310NeedleDraw(now){
 for(let i=afV310Needles.length-1;i>=0;i--){const t=now-afV310Needles[i].born;if(t<0||t>=.36)afV310Needles.splice(i,1);}
 if(!afV310Needles.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310NeedleMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  for(const a of afV310Needles.slice(LOW_POWER_DEVICE?-5:-8)){
   const q=(now-a.born)/.36,x=laneX(a.x),y=laneY(a.lane,x);
   const pitch=a.dir*(.25+q*1.9),p=a.portal?1.17:1;
   gl.uniform2f(u.Center,x,y-(a.portal?11:16));
   gl.uniform1f(u.Dir,a.dir);gl.uniform2f(u.Turn,Math.cos(pitch),Math.sin(pitch));
   gl.uniform3f(u.Scale,(65+7*a.lane)*p,31+2*a.lane,26+3*a.lane);
   gl.uniform3f(u.Needle,q,a.dir,a.portal?1:0);
   gl.uniform1f(u.Opacity,Math.min(1,(1-q)*4.1));
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
   finally{s.bind(s.windBuffer);}
   if(s.lost())return;
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
