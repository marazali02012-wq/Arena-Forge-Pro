const afM59Kind='afn_zincir_kiran';
let afM59Chips=[];
const afM59Clamp=x=>Math.max(0,Math.min(1,x));
function afM59Read(q){
 const tick=afM59Clamp(q)*(M59_THRUST.length-1),i=Math.min(M59_THRUST.length-2,Math.floor(tick)),p=tick-i;
 return [...M59_THRUST[i].map((v,j)=>v+(M59_THRUST[i+1][j]-v)*p),i];
}
const afM59Ring=[[-1,-.31],[-.62,-.66],[.61,-.66],[1,-.31],[1,.31],[.61,.66],[-.62,.66],[-1,.31]];
const afM59Metal=['#dae4ef','#949fab','#6f7282','#a8bed2','#d5c09a','#748b9f','#b7c8d4','#e5e0cb'];
function afM59Poly(P,c){
 ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(...P[0]);for(let i=1;i<P.length;i++)ctx.lineTo(...P[i]);ctx.closePath();ctx.fill();
}
function afM59Link(x,y,c,s,l,w,tw,index){
 const untwist=Math.cos(tw),z=Math.sin(tw);
 const P=(u,v,h)=>[x+c*l*u-s*(w*v*untwist)+h*l*.17,y+s*l*u+c*(w*v*untwist)+w*v*z*.28-h*w*.46];
 const out=afM59Ring.map(([u,v])=>P(u,v,.36));
 const inside=afM59Ring.map(([u,v])=>P(u*.60,v*.51,.38));
 const back=afM59Ring.map(([u,v])=>P(u,v,-.29));
 for(let i=0;i<8;i++){const j=(i+1)%8;afM59Poly([back[i],back[j],out[j],out[i]],i%2?'#333747':'#545460');}
 for(let i=0;i<8;i++){const j=(i+1)%8;afM59Poly([out[i],out[j],inside[j],inside[i]],afM59Metal[(i+index)%8]);}
}
function afM59Links(A,B,s,p,tw,lo,flight){
 const dx=B[0]-A[0],dy=B[1]-A[1],len=Math.hypot(dx,dy);
 if(len<5)return 0;
 const n=Math.min(lo?9:14,Math.max(2,Math.floor(len/(s*.25)))),span=Math.min(10,s*.16)*Math.min(1,len/(s*1.6));
 const g=(u)=>[A[0]+dx*u,A[1]+dy*u+Math.sin(u*Math.PI)*span*(flight?1-p*.46:.40)];
 for(let j=0;j<n;j++){
  const q=(j+.5)/n,a=g(q-.024),b=g(q+.024),C=g(q);
  const angle=Math.atan2(b[1]-a[1],b[0]-a[0]),l=len/n*.63;
  afM59Link(...C,Math.cos(angle),Math.sin(angle),l,s*.102+(lo?0:.33),(j%2?.93:.24)+tw*.57,p>.58?j+2:j);
 }
 return n;
}
function afM59Strike(u,t,hit,absorbed){
 if(u.heroType!==afM59Kind||!(hit||absorbed))return;
 if(afM59Chips.length>=7)afM59Chips.shift();
 afM59Chips.push({t:elapsed,uid:t.uid,x:t.x,lane:t.lane,d:af285Dir(u),absorbed});
}
function afM59Draw(){
 const out=[],lite=af285Lite();
 for(const u of units){
  if(out.length>=8)break;
  const c=u._af285C,k=c?.data?.hook;
  if(u.heroType!==afM59Kind||!k||c.done||u.lane!==c.lane||u._af285S!==AF285_CAST||!af285Free(u)||k.visual.b===1||elapsed>=k.end)continue;
  const a=af285Pos(u),b=af285At(c.lane,k.x),d=af285Dir(u),p=afM59Clamp((elapsed-k.at)/(k.end-k.at)),x=a.px;
  const [dx,dy,tw,i]=afM59Read(p);
  const A=[a.x+d*x*(.18+.24*dx),a.y-x*(.58+.24*dy)],B=[b.x,b.y-b.px*.43];
  ctx.save();let n;try{ctx.globalAlpha=.94;n=afM59Links(A,B,x,p,tw,lite,true);}finally{ctx.restore();}
  if(n)out.push(['flight',u.uid,c.lane,k.x,i,n,k.at,k.end]);
 }
 for(const k of AF285_PULLS){
  const {u,t,fx}=k;
  if(u.heroType!==afM59Kind||u.lane!==fx.lane||t.lane!==fx.lane||t.hp<=0||!af285Free(u)||t._af285DragEnd!==k.end)continue;
  const a=af285Pos(u),b=af285Pos(t),d=af285Dir(u),s=a.px,p=afM59Clamp((elapsed-k.start)/(k.end-k.start)),[dx,dy,tw,i]=afM59Read(1-p*.67);
  const A=[a.x+d*s*(.16+dx*.24),a.y-s*(.47+dy*.18)],B=[b.x,b.y-b.px*.48];
  ctx.save();let n;try{ctx.globalAlpha=.88;n=afM59Links(A,B,s,p,tw,lite,false);}finally{ctx.restore();}
  if(n)out.push(['reel',t.uid,fx.lane,t.x,i,n,k.start,k.end]);
 }
 if(afM59Chips.length)afM59Chips=afM59Chips.filter(b=>elapsed<b.t+.23);
 for(const c of afM59Chips){
  const p=afM59Clamp((elapsed-c.t)/.23),a=af285At(c.lane,c.x);
  ctx.save();try{ctx.globalAlpha=.95*(1-p);
   for(let i=0;i<(lite?3:5);i++){
    const q=(i-2)*.13,x=a.x+c.d*a.px*(.01+p*(.22+i*.07)),y=a.y-a.px*.40+a.px*(p+.20)*q,s=a.px*(.041+i*.008);
    afM59Poly([[x-s,y],[x,y-s*1.15],[x+s,y],[x,y+s*.77]],c.absorbed?'#b9ecff':'#ffe3ac');
    afM59Poly([[x-s,y],[x,y-s*1.15],[x,y+s*.77]],'#ac835f');
   }
  }finally{ctx.restore();}
  out.push(['strike',c.uid,c.lane,c.x,c.t,c.absorbed]);
 }
 return out;
}
