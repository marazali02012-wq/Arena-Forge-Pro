// A consumed card discount makes one effect at the original deployment point.
const afV310BondOrigins=new WeakMap(),afV310BondReceipts=new WeakMap(),afV310BondMeshes=new WeakMap();
let afV310BondCount=0;
function afV310BondGrant(s,sp,previous,amount){
 if(sp?.id==='te_bond'&&previous<=amount)afV310BondOrigins.set(s,{discount:s.discount});
 else if(s.discount!==previous)afV310BondOrigins.delete(s);
}
function afV310BondSpend(s,type){
 const r=afV310BondOrigins.get(s);
 if(!r)return 0;
 afV310BondOrigins.delete(s);
 if(r.discount!==s.discount||s.nextMinionLevelCap!==AF334_RHII_LEVEL_CAP)return 0;
 const original=energyCost(type);
 return Math.max(0,original-Math.max(1,original-s.discount));
}
function afV310BondRecord(s,u,paid){
 if(u.hp>0&&u.team===s.team&&u.isRoster&&!u.isEcho&&!u.isBarrier)afV310BondReceipts.set(u,{s,lane:u.lane,x:u.x,paid,born:elapsed});
}
function afV310BondMesh(s){
 let m=afV310BondMeshes.get(s);if(m)return m;
 const a=[],low=LOW_POWER_DEVICE,n=low?5:8;
 function tri(p,q,r,k){
  const d=q.map((v,j)=>v-p[j]),e=r.map((v,j)=>v-p[j]);
  const n=[d[1]*e[2]-d[2]*e[1],d[2]*e[0]-d[0]*e[2],d[0]*e[1]-d[1]*e[0]],l=Math.hypot(...n);
  if(l>1e-8)for(const x of [p,q,r])a.push(...x,...n.map(v=>v/l),k);
 }
 function stem(path,k,light,spokes){
  const rows=path.map(([x,y,z,r],i)=>{
   const p=path[Math.max(0,i-1)],q=path[Math.min(path.length-1,i+1)];
   const ang=Math.atan2(q[1]-p[1],q[0]-p[0]);
   return Array.from({length:spokes},(_,j)=>{
    const b=(j+.5)*Math.PI*2/spokes,c=Math.cos(b)*r;
    return [x-Math.sin(ang)*c,y+Math.cos(ang)*c,z+Math.sin(b)*r*.83];
   });
  });
  for(let i=1;i<rows.length;i++)for(let j=0;j<spokes;j++){
   const a=rows[i-1],b=rows[i],m=(j+1)%spokes,c=j%4===0?light:k;
   tri(a[j],b[j],b[m],c);tri(a[j],b[m],a[m],c);
  }
 }
 for(let k=0;k<n;k++){
  const a=k*2*Math.PI/n+.08,p=(r,b,z,w)=>[r*Math.cos(a+b),r*Math.sin(a+b),z,w];
  stem([p(.30,-.35,.05,.085),p(.48,-.21,.34,.102),p(.71,.05,.41,.093),p(.95,.28,.30,.072),p(1.20,.47,.07,.021)],-17.11,-18.28,low?4:6);
  if(!low||k%2===0)stem([p(.70,.05,.41,.042),p(.91,-.13,.25,.031),p(1.01,-.30,.07,.018)],-17.26,-18.11,4);
  const x=p(.83,.23,.63,.00),y=p(.83,.23,.23,.00),b=[p(.72,.19,.44,0),p(.83,.35,.45,0),p(.95,.23,.43,0),p(.83,.11,.46,0)];
  for(let j=0;j<4;j++){tri(x.slice(0,3),b[j].slice(0,3),b[(j+1)%4].slice(0,3),-18.83);tri(y.slice(0,3),b[(j+1)%4].slice(0,3),b[j].slice(0,3),-17.64);}
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No roots buffer');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(a),gl.STATIC_DRAW);
 m={buffer,count:a.length/7};afV310BondMeshes.set(s,m);return m;
}
function afV310BondDraw(u0,t){
 const r=afV310BondReceipts.get(u0);if(!r)return false;
 const age=t-r.born;
 if(age<0||age>=.88||u0.hp<=0||(r.s!==af327S&&r.s!==af327E)){afV310BondReceipts.delete(u0);return false;}
 if(afV310BondCount>=(LOW_POWER_DEVICE?3:5))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310BondMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const x=laneX(r.x),y=laneY(r.lane,x),a=Math.min(1,age/.35),g=1-(1-a)*(1-a),fade=Math.min(1,(.88-age)/.29);
  const sz=Math.max(24,Math.min(43,af320PxFor('hero',r.lane,1)*.77));
  const spin=.31+age*.64+r.x*2;
  gl.uniform2f(u.Center,x,y-2);gl.uniform1f(u.Dir,u0.team==='ally'?1:-1);
  gl.uniform2f(u.Turn,1,0);gl.uniform2f(u.Chain,Math.cos(spin),Math.sin(spin));
  gl.uniform3f(u.Scale,sz*(.49+.60*g),sz*(.45+.30*g),sz*(.36+.55*g));
  gl.uniform1f(u.Opacity,fade*Math.min(1,.60+age*6)*(.82+.09*Math.min(2,r.paid)));
  try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
  finally{s.bind(s.windBuffer);}
  if(s.lost())return false;
  afV310BondCount++;return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
