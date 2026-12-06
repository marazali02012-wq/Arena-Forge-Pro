const afM43Kind='af37_isik_sifacisi';
let afM43Queue=new WeakMap(),afM43Lights=new WeakMap();
function afM43Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:11*P.p};
 if(P.s===AF285_CAST)return {q:11+10*P.p};
 if(P.s===AF285_REC)return {q:21+29*P.p};
 return null;
}
function afM43Memo(v){
 let m=afM43Lights.get(v);
 if(!m){m={heal:null,clean:null};afM43Lights.set(v,m);}
 return m;
}
function afM43Apply(v,n,u,primary){
 const start=af378Heals.length,h=af327HealUnit(v,n,u);
 if(af378Heals.length>start)afM43Queue.set(af378Heals[af378Heals.length-1],primary);
 else if(h>.5)afM43Memo(v).heal={t:elapsed,u,primary,h};
}
function afM43Commit(q,h){
 if(h>.5&&afM43Queue.has(q))afM43Memo(q[0]).heal={t:elapsed,u:q[2],primary:afM43Queue.get(q),h};
}
function afM43Clean(u,t,dot){afM43Memo(t).clean={t:elapsed,u,dot};}
function afM43ReplaceCommon(h,u){
 const m=afM43Lights.get(u)?.heal;
 return !!m&&m.u===h.by&&m.t===u._afHealAt&&h.t0>=m.t&&h.t0-m.t<.16;
}
function afM43Draw(){
 const seen=[];
 for(const u of units){
  const m=afM43Lights.get(u);if(!m)continue;
  if(u.hp<=0||u._afBattleGhost){afM43Lights.delete(u);continue;}
  const h=m.heal,c=m.clean,a=h?elapsed-h.t:1,b=c?elapsed-c.t:1;
  if(a>=.62&&b>=.48){afM43Lights.delete(u);continue;}
  const p=af285Pos(u),x=p.x,y=p.y,s=Math.min(p.px,52),lo=af285Lite();
  if(!(s>0&&Number.isFinite(x+y+s)))continue;
  ctx.save();
  try{
   if(a>=0&&a<.62){
    const q=a/.62,f=(1-q)*(1-q),n=lo?2:h.primary?5:3;
    seen.push([u.uid,h.primary?'heal':'splash',h.h,h.t]);
    for(let i=0;i<n;i++){
     const t=(i+1)/(n+1),x0=x+(2*t-1)*s*.38,y0=y-q*s*.55+s*.055*Math.sin(i*2);
     const w=s*(h.primary?.065:.048)*(1-q*.52),height=s*(.14+.07*(i%2))*(1-q*.65);
     const g=ctx.createLinearGradient(x0,y0-height,x0,y0+height*.35);
     g.addColorStop(0,'rgba(255,246,196,0)');g.addColorStop(.43,'#fff3c2');g.addColorStop(1,'#ad6530');
     ctx.globalAlpha=f;ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(x0-w,y0+height*.25);
     ctx.quadraticCurveTo(x0-w*.7,y0-height*.35,x0,y0-height);
     ctx.quadraticCurveTo(x0+w,y0-height*.27,x0+w*.32,y0+height*.20);ctx.closePath();ctx.fill();
    }
   }
   if(b>=0&&b<.48){
    seen.push([u.uid,'clean',c.dot,c.t]);
    const q=b/.48,fade=(1-q)*(1-q);
    for(let j=0;j<(lo?3:5);j++){
     const angle=j*2.4,xx=x+Math.cos(angle)*s*(.15+q*.4),yy=y-s*(.35+.4*q)+Math.sin(angle)*s*.13,w=s*(.05+.012*(j%3));
     ctx.globalAlpha=fade*.82;ctx.fillStyle=/burn/.test(c.dot)?'#d88b59':'#71b79b';ctx.beginPath();ctx.ellipse(xx,yy,w,w*.65,angle,0,Math.PI*2);ctx.fill();
     ctx.globalAlpha=fade*.88;ctx.fillStyle='#e5f9de';ctx.beginPath();ctx.ellipse(xx-w*.20,yy-w*.2,w*.42,w*.33,angle,0,Math.PI*2);ctx.fill();
    }
   }
  }finally{ctx.restore();}
 }
 return seen;
}
