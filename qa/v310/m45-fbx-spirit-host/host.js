const afM45Kind='af37_ruh_cagirici';
let afM45Birth=new WeakMap();const afM45FlatRing=new WeakSet();
function afM45Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:13*P.p};
 if(P.s===AF285_CAST)return {q:13+9*P.p};
 if(P.s===AF285_REC)return {q:22+9*P.p};
 return null;
}
function afM45Born(u,t,i){afM45Birth.set(t,{owner:u,at:t.x,lane:t.lane,when:elapsed,i});}
function afM45Facet(pts,c){
 ctx.fillStyle=c;ctx.beginPath();pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();
}
function afM45Draw(){
 const seen=[];
 for(const u of units){
  const m=afM45Birth.get(u);
  if(!m)continue;
  if(!u.isSummon||u.hp<=0||u._afBattleGhost||u._af285SummonBy!==m.owner){afM45Birth.delete(u);continue;}
  const age=elapsed-m.when;if(age<0||age>=.55)continue;
  const q=age/.55,P=af285At(m.lane,m.at),lo=af285Lite(),s=Math.min(42,P.px),x=P.x,y=P.y+1;
  seen.push([m.i,m.lane,m.at,m.owner.uid,u.uid,m.when]);
  ctx.save();
  try{
   const fade=Math.min(1,(1-q)*2.7),r=s*(.24+.12*Math.sin(q*Math.PI)),z=r*.31;
   const halo=ctx.createRadialGradient(x,y,0,x,y,r*1.25);
   halo.addColorStop(0,'rgba(184,238,172,.62)');halo.addColorStop(.68,'rgba(44,100,93,.58)');halo.addColorStop(1,'rgba(19,37,43,0)');
   ctx.globalAlpha=fade;ctx.fillStyle=halo;ctx.beginPath();ctx.ellipse(x,y,r*1.2,z*1.25,0,0,Math.PI*2);ctx.fill();
   const n=lo?4:7;
   for(let j=0;j<n;j++){
    const a=j*Math.PI*2/n+.25+m.i*.46,d=Math.cos(a),b=Math.sin(a),X=x+r*d,Y=y+z*b,h=s*(.12+.21*(1-q))*((j%3+2)/4);
    const w=s*.068*(1-q*.64),tail=X+w*((j%2)*2-1)*.7;
    ctx.globalAlpha=fade*(.66+.23*(b+1)/2);
    afM45Facet([[X-w,Y],[X,Y+h*.1],[X+w,Y],[tail,Y-h]],'#326762');
    afM45Facet([[X-w,Y],[tail,Y-h],[X,Y+h*.1]],'#a6d4ab');
    if(!lo)afM45Facet([[tail,Y-h],[X-w*.1,Y-h*.36],[X+w*.23,Y-h*.17]],'#d7f5b8');
   }
  }finally{ctx.restore();}
 }
 return seen;
}
