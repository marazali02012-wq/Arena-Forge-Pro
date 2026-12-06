// Gök Zırhı: a visual receipt from the real shared max-absorb slot.
const afV310ArmorReceipts=new WeakMap(),afV310ArmorMeshes=new WeakMap();
let afV310ArmorDraws=0;
function afV310ArmorReceipt(u,a,dur,spell,before,until){
 const changed=before!==u.absorb||until!==u.absorbUntil;
 if(!spell){if(changed)afV310ArmorReceipts.delete(u);return;}
 // A weaker cast may extend a stronger, differently sourced shield: do not claim it.
 const own=afV310ArmorReceipts.get(u);
 if(a>0&&(a>before||own&&a===before)){
  afV310ArmorReceipts.set(u,{start:elapsed,end:Math.min(u.absorbUntil,elapsed+dur),until:u.absorbUntil,limit:a});
 }else if(changed)afV310ArmorReceipts.delete(u);
}
function afV310ArmorLive(u,t){
 const r=afV310ArmorReceipts.get(u);
 if(!r)return null;
 if(t<r.start||t>=r.end||u.hp<=0||!(u.absorb>0)||u.absorb>r.limit||u.absorbUntil!==r.until){
  afV310ArmorReceipts.delete(u);return null;
 }
 return r;
}
function afV310ArmorMesh(s){
 let m=afV310ArmorMeshes.get(s);if(m)return m;
 const a=[],low=LOW_POWER_DEVICE;
 function tri(p,q,r,k){
  const v=q.map((x,i)=>x-p[i]),w=r.map((x,i)=>x-p[i]);
  const n=[v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]],l=Math.hypot(...n);
  if(l>1e-9)for(const x of [p,q,r])a.push(...x,...n.map(z=>z/l),k);
 }
 function plate(side,angle,spread,root,tip,thick){
  const n=low?2:4, rows=[];
  for(let j=0;j<=n;j++){
   const t=j/n,b=angle+(t-.5)*spread,o=Math.sin(Math.PI*t);
   const make=(rad,h)=>[side*Math.cos(b)*rad,Math.sin(b)*rad,h];
   const floor=tip-.26-.22*o,roof=tip+.27*o;
   rows.push([make(root-.10,floor+.045),make(root,floor),make(root+.18,roof*.60+floor*.40),
    make(root+.11,roof),make(root-.014,roof+.038),make(root-.10-thick,floor+.10)]);
  }
  for(let j=1;j<rows.length;j++)for(let k=0;k<6;k++){
   const p=rows[j-1],q=rows[j],k1=(k+1)%6,m=[-7.05,-7.27,-7.62,-8.32,-7.42,-8.82][k];
   tri(p[k],q[k],q[k1],m);tri(p[k],q[k1],p[k1],m);
  }
  for(const r of [rows[0],rows[n]])for(let j=1;j<5;j++)tri(r[0],r[j],r[j+1],-8.42);
 }
 // Wing-like segmented crystal shields: two opposing claws, a small crown, open center.
 for(const side of [-1,1]){
  plate(side,.27,.76,.65,.89,.06);plate(side,-.46,.57,.76,.56,.06);plate(side,.73,.56,.55,.28,.06);
 }
 const gems=low?6:11;
 for(let i=0;i<gems;i++){
  const b=i*2.39996,cx=Math.cos(b)*(.89+i%3*.087),y=Math.sin(b)*.77,z=.20+(i%5)*.20,q=i%3*.012+.040;
  const p=[cx,y,z+q*2],r=[cx,y,z-q*1.8],v=[[cx+q,y,z],[cx,y+q,z],[cx-q,y,z],[cx,y-q,z]];
  for(let j=0;j<4;j++){tri(p,v[j],v[(j+1)%4],-8.67);tri(r,v[(j+1)%4],v[j],-7.66);}
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No armor buffer');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(a),gl.STATIC_DRAW);
 m={buffer,count:a.length/7};afV310ArmorMeshes.set(s,m);return m;
}
function afV310ArmorDraw(u0,v,t){
 const r=afV310ArmorLive(u0,t);
 if(!r||afV310ArmorDraws>=(LOW_POWER_DEVICE?3:6))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310ArmorMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const age=t-r.start,strength=Math.min(1,u0.absorb/r.limit);
  const pulse=Math.sin(Math.min(1.56,age*10))*Math.exp(-age*3.3),spin=.19*Math.sin(age*2.5+u0.x*3.6);
  const size=Math.max(14,Math.min(53,v.px*.70));
  gl.uniform2f(u.Center,v.x,Math.max(v.y+1,13+v.top*1.08));
  gl.uniform1f(u.Dir,u0.team==='ally'?1:-1);
  gl.uniform2f(u.Turn,1,0);
  gl.uniform2f(u.Chain,Math.cos(spin),Math.sin(spin));
  gl.uniform3f(u.Scale,size*(1.02+.31*pulse),size*.73,Math.max(21,Math.min(75,v.top*(1.03+.18*pulse))));
  gl.uniform1f(u.Opacity,Math.min(1,.45+age*9)*(.64+.30*strength+.24*pulse));
  try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
  finally{s.bind(s.windBuffer);}
  if(s.lost())return false;
  afV310ArmorDraws++;return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
