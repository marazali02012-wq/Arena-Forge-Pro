const afM39Kind='mage',afM39Seals=new WeakMap(),afM39Hit=new WeakSet();
function afM39Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:8*P.p};
 if(P.s===AF285_CAST)return {q:8+8*P.p};
 if(P.s===AF285_REC)return {q:16+4*P.p};
 return null;
}
function afM39Poly(color,ps){ctx.fillStyle=color;ctx.beginPath();ps.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();}
function afM39Marks(){
 for(const u of units){
  const v=afM39Seals.get(u);
  if(!v||u.hp<=0||u.vuln!==v.n||u.vulnUntil!==v.until||v.until<=elapsed||u._afBattleGhost)continue;
  const t=elapsed-v.at;
  if(t<.60)continue; // The existing #29 opening is the only large seal.
  const a=af285Pos(u),s=Math.min(44,a.px),x=a.x,y=a.y+s*.022,fade=Math.min(1,(t-.60)*7,(v.until-elapsed)*5);
  ctx.save();
  try{
   const light=ctx.createRadialGradient(x,y,0,x,y,s*.30);
   light.addColorStop(0,'rgba(181,121,247,.67)');light.addColorStop(.47,'rgba(108,56,193,.41)');light.addColorStop(1,'rgba(91,47,160,0)');
   ctx.globalAlpha=fade*.85;ctx.fillStyle=light;ctx.beginPath();ctx.ellipse(x,y,s*.26,s*.087,0,0,6.2832);ctx.fill();
   const spin=elapsed*2.7;
   for(let j=0;j<4;j++){
    const r=spin+j*Math.PI*.5,a=x+Math.cos(r)*s*.22,b=y+Math.sin(r)*s*.065,w=s*.047;
    ctx.globalAlpha=fade*(j%2?.80:.93);
    afM39Poly('#7855b0',[[a-w,b],[a,b+.58*w],[a+w,b],[a,b-1.32*w]]);
    afM39Poly('#e4c8ff',[[a,b-1.32*w],[a+w,b],[a+.1*w,b+.47*w]]);
   }
  }finally{ctx.restore();}
 }
}
function afM39Draw(f,p){
 if(!afM39Hit.has(f))return false;
 const a=af285At(f.lane,f.x0),s=Math.min(49,a.px),x=a.x,y=a.y-s*.53,fade=(1-p)*(1-p),lo=af285Lite();
 const g=ctx.createRadialGradient(x,y,0,x,y,s*.48);
 g.addColorStop(0,'rgba(255,225,250,.99)');g.addColorStop(.35,'rgba(222,132,234,.72)');g.addColorStop(1,'rgba(129,52,211,0)');
 ctx.globalAlpha=fade;ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(x,y,s*.36,s*.43,0,0,6.2832);ctx.fill();
 for(let j=0;j<(lo?3:7);j++){
  const t=j*2.399+elapsed*.3,c=Math.cos(t),k=Math.sin(t),r=s*(.065+.32*Math.sqrt(p)),px=x+c*r*.68,py=y+k*r*1.2;
  const m=s*(.043+(j%3)*.023)*(1-p),d=j%2?1:-1;
  ctx.globalAlpha=(1-p)*.93;
  afM39Poly('#edb6ff',[[px,py-m*1.55],[px+m*d,py-m*.12],[px,py+.64*m]]);
  afM39Poly('#9655bd',[[px,py-m*1.55],[px-m*d,py+m*.18],[px,py+.64*m]]);
 }
 return true;
}
