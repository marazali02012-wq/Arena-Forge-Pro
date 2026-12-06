// New geometry for Valen's Gök Yarığı only. Triangles, per-face shading, no random or external asset.
const afV310ChainMeshes=new WeakMap();
function afV310ChainMesh(s){
 let m=afV310ChainMeshes.get(s);if(m)return m;
 const metal=[],trail=[],low=LOW_POWER_DEVICE;
 function tri(dst,a,b,c,mat){
  const x=b.map((v,i)=>v-a[i]),y=c.map((v,i)=>v-a[i]),n=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],l=Math.hypot(...n);
  if(l<=1e-8)throw Error('Degenerate Gok Yarigi mesh');
  for(const p of [a,b,c])dst.push(...p,n[0]/l,n[1]/l,n[2]/l,mat);
 }
 function quad(d,a,b,c,e,k){tri(d,a,b,c,k);tri(d,a,c,e,k);}
 const N=low?6:8;
 function lathe(rows,at,k){
  const ring=([x,r,h,mat],a)=>at(x,r*Math.cos(a),h*Math.sin(a));
  for(let i=1;i<rows.length;i++)for(let j=0;j<N;j++){
   const a=(j+.5)*2*Math.PI/N,b=(j+1.5)*2*Math.PI/N,p=rows[i-1],q=rows[i];
   quad(metal,ring(p,a),ring(p,b),ring(q,b),ring(q,a),p[3]??k);
  }
  for(const [row,d] of [[rows[0],-1],[rows.at(-1),1]])for(let j=0;j<N;j++){
   const a=ring(row,(j+.5)*2*Math.PI/N),b=ring(row,(j+1.5)*2*Math.PI/N),c=at(row[0],0,0);
   if(d===1)tri(metal,c,a,b,row[3]??k);else tri(metal,c,b,a,row[3]??k);
  }
 }
 // The broad twin wedge is a separate casting, distinct from the vertical hammer.
 lathe([[-.59,.14,.098,-2.4],[-.50,.24,.14,-1.34],[-.32,.23,.14,-1.73],
  [-.19,.19,.14,-1.16],[.19,.19,.14,-1.73],[.32,.23,.14,-1.34],[.50,.24,.14,-2.4],[.59,.14,.098,-1.8]],
  (x,y,z)=>[x+.24*z,y,z+.47],-1.3);
 lathe([[-.70,.076,.076,-2.6],[-.61,.093,.093,-1.18],[-.48,.073,.073,-1.17],[-.37,.060,.060,-2.09],
  [-.32,.068,.068,-1.12],[.19,.060,.060,-2.3],[.30,.089,.089,-1.48],[.52,.105,.098,-1.8]],(x,y,z)=>[y,z,x],-1.1);
 lathe([[.52,.133,.12,-3.7],[.65,.158,.139,-3.2],[.76,.043,.047,-3.6]],(x,y,z)=>[y,z,x],-3.2);
 // Broken luminous facets keyed to the transverse head and not to the screen.
 const cut=low?9:14;
 for(let i=0;i<cut;i++){
  const r=.40+(i%3)*.044,a=i*2.39996,y=Math.cos(a)*r*.81,z=.40+Math.sin(a)*r;
  const d=.033+.022*(i%3),x=(i%2===0?-1:1)*(.28+.045*(i%5));
  const A=[x-d,y,z],B=[x,y+d,z],C=[x+d,y,z-d*.34],P=[x-d*.1,y,z+d*1.8];
  tri(metal,A,B,P,-3.84);tri(metal,B,C,P,-3.96);tri(metal,C,A,P,-3.65);tri(metal,A,C,B,-3.64);
 }
 for(let i=0;i<(low?1:2);i++){
  const d=i===0?1:-1, steps=low?12:19;
  function at(t,j){
   const a=3.6*t+d*.73,span=Math.sin(t*Math.PI*.93)*(.26+.13*i),g=.10+Math.sin(Math.PI*(.1+.88*t))*.19;
   return [-t*(2.08-i*.37)-.13,span*Math.sin(a)+(j-1)*g*.56,span*Math.cos(a)+(j-1)*g*.75];
  }
  for(let n=0;n<steps;n++)for(let j=0;j<2;j++){const p=n/steps,q=(n+1)/steps,k=j===0?-4.22-i*.22:-4.80-i*.12;
   quad(trail,at(p,j),at(q,j),at(q,j+1),at(p,j+1),k);}
 }
 for(let i=0;i<(low?6:13);i++){
  const t=(i+.5)/(low?6:13),a=i*2.39996,r=.09+t*.30,x=-.35-2*t,y=Math.cos(a)*r,z=Math.sin(a)*r,d=.033+(i%4)*.012,k=i%3===0?-5.43:-5.12;
  const p=[x-d*2.7,y,z],q=[x+d*1.7,y,z],A=[x,y+d,z],B=[x,y-d*.2,z+d],C=[x,y-d,z-d];
  tri(trail,A,B,p,k);tri(trail,B,C,p,k);tri(trail,C,A,p,k);tri(trail,B,A,q,k);tri(trail,C,B,q,k);tri(trail,A,C,q,k);
 }
 const gl=s.gl;
 function store(a){const buffer=gl.createBuffer();if(!buffer)throw Error('No vfx buffer');gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(a),gl.STATIC_DRAW);return {buffer,count:a.length/7};}
 m={metal:store(metal),trail:store(trail)};afV310ChainMeshes.set(s,m);return m;
}

const afV310ChainReceipts=[];
const afV310ChainPending=new WeakMap();
let afV310ChainCommitted=false;
function afV310ChainRecord(ev,now,end){
 if(ev?.sp?.id!=='va_chain'||!Number.isFinite(now)||!(end>now))return;
 // The return is registered only when the existing resolver schedules its true second pass.
 if(afV310ChainReceipts.length>=16)afV310ChainReceipts.shift();
 afV310ChainReceipts.push({ev,back:true,now,end});
}
function afV310ChainDraw(r,t){
 const a=t-r.now,life=r.end-r.now;
 if(a<0||a>=life||!(life>.05)||r.ev.fizzled)return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310ChainMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const e=r.ev,d=(e.side.team==='ally'?1:-1)*(r.back?-1:1),q=Math.min(1,a/life),p=q*(1.03-.03*q);
  const wx=d===1?.035+.93*p:.965-.93*p,x=laneX(wx),y=laneY(e.lane,x)-af320PxFor('hero',e.lane,1)*.51;
  const theme=r.back?1:0,sz=Math.max(27,Math.min(54,af320PxFor('hero',e.lane,1)*.83)),wob=.80+Math.sin(q*Math.PI)*.32;
  const turn=(r.back?.58:-.41)+q*(Math.PI*3.65),v=(r.back?-.34:.26)+Math.sin(q*4.1)*.27;
  const alpha=Math.min(1,.48+a/.045,(life-a)/.045);
  gl.uniform2f(u.Center,x,y);
  gl.uniform1f(u.Dir,d);
  gl.uniform1f(u.ChainHue,theme);
  try{
   gl.uniform3f(u.Scale,sz*(1.02+q*.26),sz*.62,sz*.77);
   gl.uniform2f(u.Turn,1,0);gl.uniform2f(u.Chain,1,0);
   gl.uniform1f(u.Opacity,alpha*(.76+Math.sin(q*Math.PI)*.23));
   s.bind(m.trail.buffer);gl.drawArrays(gl.TRIANGLES,0,m.trail.count);
   gl.uniform3f(u.Scale,sz*wob,sz*.86,sz*wob);
   gl.uniform2f(u.Turn,Math.cos(v),Math.sin(v));
   gl.uniform2f(u.Chain,Math.cos(turn),Math.sin(turn));
   gl.uniform1f(u.Opacity,alpha);
   s.bind(m.metal.buffer);gl.drawArrays(gl.TRIANGLES,0,m.metal.count);
  } finally{s.bind(s.windBuffer);}
  return !s.lost();
 } catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
function afV310ChainAllowed(){return afV310ChainCount<(LOW_POWER_DEVICE?3:4);}
function afV310ChainOutbound(f,t){
 const e=f.ev;
 if(e?.sp?.id!=='va_chain'||t-e.t0<.04||t>=e.t1||!afV310ChainAllowed())return false;
 if(!afV310ChainDraw({ev:e,back:false,now:e.t0,end:e.t1},t))return false;
 afV310ChainCount++;return true;
}
function afV310ChainLayer(){
 for(let i=afV310ChainReceipts.length-1;i>=0;i--){
  const r=afV310ChainReceipts[i],t=elapsed;
  if(r.now>t||t>=r.end||(r.ev.side!==af327S&&r.ev.side!==af327E)){
   afV310ChainReceipts.splice(i,1);continue;
  }
  if(afV310ChainAllowed()&&afV310ChainDraw(r,t)){
   let o=afV310ChainPending.get(r.ev);
   if(!o||o.at!==t||o.frame!==afV310ChainFrame){o={at:t,frame:afV310ChainFrame,flags:0};afV310ChainPending.set(r.ev,o);}
   o.flags|=r.back?2:1;afV310ChainCount++;
  }
 }
}
let afV310ChainFrame=0,afV310ChainCount=0;
function afV310ChainVisible(ev,back){
 const o=afV310ChainPending.get(ev);return afV310ChainCommitted&&o?.frame===afV310ChainFrame&&!!(o.flags&(back?2:1));
}
