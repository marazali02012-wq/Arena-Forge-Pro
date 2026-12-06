const afM58Kind='afn_gece_yirticisi';
let afM58Bites=[],afM58Captive=new WeakMap();
const afM58Clamp=x=>Math.max(0,Math.min(1,x));
function afM58Read(p){
 const x=afM58Clamp(p)*(M58_HOOK.length-1),i=Math.min(M58_HOOK.length-2,Math.floor(x)),q=x-i;
 return [...M58_HOOK[i].map((n,j)=>n+q*(M58_HOOK[i+1][j]-n)),i];
}
function afM58Poly(P,c){
 ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(...P[0]);for(let i=1;i<P.length;i++)ctx.lineTo(...P[i]);ctx.closePath();ctx.fill();
}
function afM58Jaw(x,y,s,dir,op,roll,q,lite){
 const c=Math.cos(roll),d=Math.sin(roll);
 const P=(a,b,z)=>[x+dir*s*(a*c-b*d),y+s*(a*d+b*c-z*.54)];
 for(const sign of [-1,1]){
  const rim=[[-.58,.08,0],[-.24,.43,.12],[.25,.49,.20],[.71,.35,.24],[.93,.14,.11],[.42,.16,.20],[-.19,.13,.12]];
  const at=(v,z=0)=>P(v[0],sign*(v[1]+op*(v[0]+.58)*.46),v[2]+z);
  const front=rim.map(v=>at(v)),back=rim.map(v=>at(v,-.25));
  for(let i=0;i<front.length;i++){const j=(i+1)%front.length;afM58Poly([back[i],back[j],front[j],front[i]],i%2?'#382644':'#513965');}
  afM58Poly(front,sign===-1?'#aa79ca':'#765996');
  afM58Poly([front[0],front[1],front[2],front[3],front[4],at([.30,.35,.25])],sign===-1?'#e4b7f1':'#c38dd7');
  const n=lite?3:5;
  for(let i=0;i<n;i++){
   const t=-.10+1.0*i/n,delta=.11+(i%2)*.05,root=.14+op*(t+.58)*.46;
   const A=P(t,sign*root,.18),B=P(t+delta,sign*root,.22),C=P(t+delta*.47,sign*(root-.19),.10),D=P(t+delta*.46,sign*(root-.028),.31);
   afM58Poly([A,B,C],'#6f497f');afM58Poly([A,D,C],'#eee1ed');afM58Poly([D,B,C],'#c69cdb');
  }
 }
}
function afM58Hit(u,t,damaged,absorbed){
 if(u.heroType!==afM58Kind||!(damaged||absorbed))return;
 if(afM58Bites.length>=10)afM58Bites.shift();
 afM58Bites.push({uid:t.uid,source:u.uid,lane:t.lane,x:t.x,dir:t.x>=u.x?1:-1,at:elapsed,absorbed});
}
function afM58Hold(u,t){afM58Captive.set(t,{u,until:t._afp177CaptiveUntil});}
function afM58Draw(){
 const rows=[],lite=af285Lite();
 for(const k of AF285_PULLS){
  const {u,t,fx}=k;
  if(u.heroType!==afM58Kind||u.hp<=0||t.hp<=0||u.lane!==fx.lane||t.lane!==fx.lane||t._af285DragEnd!==k.end)continue;
  const p=afM58Clamp((elapsed-k.start)/(k.end-k.start)),a=af285Pos(t),d=t.x>=u.x?1:-1;
  const [hk,v,z,i]=afM58Read(p);
  ctx.save();try{
   ctx.globalAlpha=.87;
   afM58Jaw(a.x-d*a.px*(.17-hk*.065),a.y-a.px*(.48+z*.14),a.px*.38,d,.39-p*.22+v*.14,(1-p)*d*.11+hk*.16,p,lite);
  }finally{ctx.restore();}
  rows.push(['pull',t.uid,fx.lane,t.x,k.start,k.end,i]);
 }
 if(afM58Bites.length)afM58Bites=afM58Bites.filter(b=>elapsed<b.at+.29);
 for(const b of afM58Bites){
  const p=afM58Clamp((elapsed-b.at)/.29),a=af285At(b.lane,b.x);
  ctx.save();try{
    ctx.globalAlpha=.86*(1-p);afM58Jaw(a.x-b.dir*a.px*.17,a.y-a.px*.53,a.px*(.40+p*.12),b.dir,.14+p*.33,-b.dir*.15,p,lite);
    for(let i=0;i<(lite?3:5);i++){
     const sign=i%2===0?1:-1,r=a.px*(.048+.012*i),x=a.x+b.dir*a.px*(.05+p*(.20+i*.12)),y=a.y-a.px*.53+sign*a.px*p*(.23+.11*i);
     afM58Poly([[x-r,y],[x,y-r*1.75],[x+r,y],[x,y+r*.36]],b.absorbed?'#b2e5f1':'#f6c5f5');
    }
  }finally{ctx.restore();}
  rows.push(['bite',b.uid,b.lane,b.x,b.at,b.absorbed]);
 }
 for(const v of units){
  if(rows.length>=12)break;
  const h=afM58Captive.get(v);
  if(!h||afM58Bites.some(b=>b.uid===v.uid)||elapsed>=h.until||v.hp<=0||h.u.hp<=0||v._afp177CaptiveBy!==h.u||h.u._afp177Held!==v||v.lane!==h.u.lane)continue;
  const a=af285Pos(v),b=af285Pos(h.u),x=(a.x+b.x)*.5,y=a.y-a.px*.13,q=afM58Clamp((h.until-elapsed)/.18);
  ctx.save();try{ctx.globalAlpha=q*.73;afM58Jaw(x-b.px*.13,y,b.px*.27,af285Dir(h.u),.17,.11,0,lite);}finally{ctx.restore();}
  rows.push(['hold',v.uid,v.lane,v.x,h.until]);
 }
 return rows;
}
