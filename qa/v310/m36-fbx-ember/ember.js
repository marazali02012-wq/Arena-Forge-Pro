const afM36Kind='af37_alev_silahcisi',afM36Embers=new WeakMap();
function afM36Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:0,m:Math.min(1,P.p*1.19)};
 if(P.s===AF285_CAST)return {q:32*P.p,m:1};
 if(P.s===AF285_REC)return {q:32,m:1-P.p};
 return null;
}
function afM36Burns(){
 if(!units.length)return;
 const lite=af285Lite(),tau=Math.PI*2;
 for(const u of units){
  const e=afM36Embers.get(u),b=u.dots?.burn;
  if(!e||u.hp<=0||e.b!==b||!(b.until>elapsed)||u._afBattleGhost)continue;
  const a=af285Pos(u),s=Math.min(a.px,47),x=a.x,y=a.y;
  const p=Math.max(0,elapsed-e.t),fade=Math.min(1,p*20+.25,(b.until-elapsed)*4),kick=.80+.20*Math.exp(-p*3);
  ctx.save();
  try{
   const g=ctx.createRadialGradient(x,y,0,x,y,s*.31);
   g.addColorStop(0,'rgba(255,177,75,.78)');g.addColorStop(.47,'rgba(218,65,28,.57)');g.addColorStop(1,'rgba(115,40,28,0)');
   ctx.globalAlpha=fade*kick;ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(x,y,s*.30,s*.10,0,0,tau);ctx.fill();
   // Two or four backed flame ribbons, rising only at the actual burning unit.
   for(let j=0;j<(lite?2:4);j++){
    const v=j-(lite?.5:1.5),t=(p*.86+j*.226+(u.uid%6)*.038)%1,X=x+v*s*(lite?.17:.13),
          Y=y-s*(.018+t*.080),h=s*(.16+.13*Math.sin(Math.PI*t)),w=s*(.034+.017*Math.sin(Math.PI*t)),bend=Math.sin(10*t+j)*w;
    const fire=ctx.createLinearGradient(X,Y,X+bend,Y-h);
    fire.addColorStop(0,'rgba(255,111,36,.28)');fire.addColorStop(.38,'rgba(255,184,68,.83)');fire.addColorStop(.72,'rgba(255,224,142,.94)');fire.addColorStop(1,'rgba(255,229,178,.10)');
    ctx.fillStyle=fire;ctx.globalAlpha=fade*(1-t)*(.80+.19*kick);
    ctx.beginPath();ctx.moveTo(X-w,Y);
    ctx.bezierCurveTo(X+w*.24,Y-h*.30,X-w*.52+bend,Y-h*.57,X+bend,Y-h);
    ctx.bezierCurveTo(X+w*.7+bend,Y-h*.57,X+w*1.29,Y-h*.31,X+w,Y);ctx.closePath();ctx.fill();
    if(!lite){
     ctx.globalAlpha=fade*(1-t)*.63;ctx.fillStyle=j&1?'#ffcf78':'#e67440';
     ctx.beginPath();ctx.ellipse(X+bend*.65,Y-s*(.19+t*.13),.55+.45*(1-t),.74+.26*t,.3*j,0,tau);ctx.fill();
    }
   }
  }finally{ctx.restore();}
 }
}
