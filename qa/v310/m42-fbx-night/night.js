const afM42Kind='af37_golge_buyucusu';
let afM42Marks=new WeakMap();
function afM42Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:12*P.p};
 if(P.s===AF285_CAST)return {q:12+10*P.p};
 if(P.s===AF285_REC)return {q:22+8*P.p};
 return null;
}
function afM42Note(target,slow,vuln,mul){
 let r=afM42Marks.get(target);
 if(!r){r={slow:0,vuln:0,mul};afM42Marks.set(target,r);}
 if(slow){r.slow=Math.min(target.tslowUntil,elapsed+3);r.mul=mul;}
 if(vuln)r.vuln=Math.min(target.vulnUntil,elapsed+3);
}
function afM42Poly(color,pts){
 ctx.fillStyle=color;ctx.beginPath();pts.forEach(([x,y],j)=>j?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();
}
function afM42Draw(){
 const seen=[];
 for(const u of units){
  const m=afM42Marks.get(u);
  if(!m)continue;
  if(u.hp<=0||u._afBattleGhost){afM42Marks.delete(u);continue;}
  const a=u.tslow===m.mul?Math.min(m.slow,u.tslowUntil||0)-elapsed:0;
  const b=u.vuln===.12?Math.min(m.vuln,u.vulnUntil||0)-elapsed:0;
  if(a<=0&&b<=0){afM42Marks.delete(u);continue;}
  const v=af285Pos(u),x=v.x,y=v.y+1,s=Math.min(v.px,52),lo=af285Lite();
  if(!(Number.isFinite(x+y+s)&&s>0))continue;
  seen.push([u.uid,a>0,b>0,u.lane]);
  ctx.save();
  try{
   if(a>0){
    const f=Math.min(1,a/.28),mote=.82+.18*Math.sin(elapsed*5+u.uid),r=s*.30;
    const g=ctx.createRadialGradient(x,y,0,x,y,r);
    g.addColorStop(0,'rgba(168,121,248,.47)');g.addColorStop(.63,'rgba(71,29,131,.44)');g.addColorStop(1,'rgba(37,11,53,0)');
    ctx.globalAlpha=f;ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(x,y,r,r*.32,0,0,Math.PI*2);ctx.fill();
    for(const side of [-1,1]){
     const X=x+side*r*.54,Y=y+r*.10,U=r*(u.isBoss?.67:.85);
     ctx.globalAlpha=f*mote;
     afM42Poly('#30163f',[[X-side*U*.45,Y+U*.10],[X+side*U*.35,Y+U*.34],[X+side*U*.60,Y+U*.16],[X+side*U*.29,Y-U*.38]]);
     afM42Poly('#ad7bf1',[[X-side*U*.45,Y+U*.10],[X+side*U*.27,Y+U*.01],[X+side*U*.29,Y-U*.38]]);
     if(!lo)afM42Poly('#e5b8f1',[[X-side*U*.12,Y+U*.03],[X+side*U*.28,Y-U*.15],[X+side*U*.27,Y+U*.01]]);
    }
   }
   if(b>0){
    const f=Math.min(1,b/.25),w=s*.13,yy=y-s*.46,dir=u.team==='ally'?1:-1;
    for(let k=0;k<(lo?1:2);k++){
     const X=x+dir*(s*.15+k*w*.45),Y=yy+k*w*.82;
     ctx.globalAlpha=f*(.73-.13*k);
     afM42Poly('#471d56',[[X-w*.86,Y-w*.30],[X+w*.47,Y-w*.65],[X+w*.71,Y],[X+w*.3,Y+w*.66],[X-w*.44,Y+w*.38]]);
     afM42Poly('#edb3fa',[[X-w*.71,Y-w*.23],[X+w*.47,Y-w*.65],[X+w*.2,Y-w*.12],[X-w*.39,Y+w*.29]]);
    }
   }
  }finally{ctx.restore();}
 }
 return seen;
}
