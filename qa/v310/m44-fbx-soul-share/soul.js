const afM44Kind='af37_nekromanci';
const afM44Flights=new WeakMap();let afM44After=new WeakMap();
function afM44Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:12*P.p};
 if(P.s===AF285_CAST)return {q:12+8*P.p};
 if(P.s===AF285_REC)return {q:20+10*P.p};
 return null;
}
function afM44Petal(x,y,w,h,fade,side){
 ctx.globalAlpha=fade;ctx.fillStyle=side?'#70bfa8':'#b698e0';ctx.beginPath();
 ctx.moveTo(x,y-h);ctx.bezierCurveTo(x-w,y-h*.23,x-w*.65,y+h*.42,x,y+h);
 ctx.bezierCurveTo(x+w*.58,y+h*.52,x+w,y-h*.21,x,y-h);ctx.fill();
 ctx.globalAlpha=fade*.87;ctx.fillStyle=side?'#e1ffd0':'#e8d5ff';ctx.beginPath();
 ctx.moveTo(x,y-h*.87);ctx.quadraticCurveTo(x+w*.41,y,x,y+h*.69);ctx.quadraticCurveTo(x-w*.32,y,x,y-h*.87);ctx.fill();
}
function afM44Flight(f,p){
 const v=afM44Flights.get(f);if(!v)return false;
 if(v.u.hp<=0||v.u._afBattleGhost||v.u.lane!==f.lane||v.s.lane!==f.lane||v.s.claimed||v.s.until<=elapsed||Math.abs(v.s.x-v.u.x)>.24)return true;
 const A=af285At(f.lane,f.x0),B=af285At(f.lane,v.u.x),S=Math.min(B.px,48);
 let a=[A.x,A.y-S*.10],b=[B.x,B.y-S*.52],st=v.u._af321,orb=st?.K?.rig?.w?.[1]?.c;
 if(orb&&st?.M&&st?.V){
  const hand=AF321.bonePoint(st.K,st.M,AF321.BONES.WP[0],orb[0],orb[1],st.V);
  if(hand?.every?.(Number.isFinite)&&Math.hypot(hand[0]-b[0],hand[1]-b[1])<S*.85)b=hand;
 }
 const get=q=>[a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q-S*.47*Math.sin(Math.PI*q)];
 const at=get(p);
 const g=ctx.createRadialGradient(at[0],at[1],0,at[0],at[1],S*.26);
 g.addColorStop(0,'rgba(196,242,182,.48)');g.addColorStop(.45,'rgba(140,97,213,.43)');g.addColorStop(1,'rgba(93,53,152,0)');
 ctx.globalAlpha=.95;ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(at[0],at[1],S*.24,S*.22,0,0,Math.PI*2);ctx.fill();
 for(let j=af285Lite()?2:4;j>=0;j--){
  if(p-j*.115<0&&j)continue;
  const [x,y]=get(Math.max(0,p-j*.115)),s=S*(1-j*.14);
  afM44Petal(x,y,s*.118,s*.154,(1-j*.18),j%2===0);
 }
 return ['flight',f.lane,f.x0,v.u.uid,p];
}
function afM44Store(u,t,k){afM44After.set(t,{k,t:elapsed,owner:u});}
function afM44Draw(){
 const seen=[];
 for(const u of units){
  const m=afM44After.get(u);if(!m)continue;
  const q=(elapsed-m.t)/.47;
  if(q>1||u.hp<=0||u._afBattleGhost){afM44After.delete(u);continue;}
  if(q<0)continue;
  const T=af285Pos(u),s=Math.min(T.px,48),lo=af285Lite(),n=lo?2:m.k==='summon'?5:3;
  seen.push([m.k,u.uid,m.owner.uid,m.t]);
  ctx.save();
  try{
   for(let j=0;j<n;j++){
    const v=j*2.399,l=s*(.115+.22*q),x=T.x+Math.cos(v)*l;
    const y=T.y-s*(m.k==='summon'?.19:.35)-s*q*.36+Math.sin(v)*l*.38;
    afM44Petal(x,y,s*.065*(1-q*.55),s*.14*(1-q*.65),.91*(1-q),m.k==='heal');
   }
  }finally{ctx.restore();}
 }
 return seen;
}
