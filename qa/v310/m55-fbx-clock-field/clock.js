const afM55Kind='afn_kirik_saat_efendisi';
let afM55Winds=new WeakMap(),afM55Marks=new WeakMap();
const afM55Clamp=x=>Math.max(0,Math.min(1,x));
function afM55Begin(u,life){afM55Winds.set(u,{t:elapsed,life,lane:u.lane});}
function afM55Mark(t,span,stun){
 const old=afM55Marks.get(t);
 afM55Marks.set(t,{t:elapsed,until:Math.max(old?.until||0,elapsed+span),stun:stun?elapsed+.52:old?.stun||0});
}
function afM55Poly(ps,fill){
 ctx.fillStyle=fill;ctx.beginPath();ctx.moveTo(...ps[0]);
 for(let i=1;i<ps.length;i++)ctx.lineTo(...ps[i]);ctx.closePath();ctx.fill();
}
// Project a shallow, beveled solid onto the existing clock's ground ellipse.
function afM55Solid(X,Y,yaw,s,tilt,profile,depth,col){
 const c=Math.cos(yaw),d=Math.sin(yaw);
 const P=(a,b,z)=>[X+s*(a*c-b*d),Y+s*((a*d+b*c)*tilt-z)];
 const top=profile.map(([a,b])=>P(a,b,depth));
 const foot=profile.map(([a,b])=>P(a*.91,b*.91,0));
 for(let i=0;i<top.length;i++){const j=(i+1)%top.length;afM55Poly([foot[i],foot[j],top[j],top[i]],i%2?col[1]:col[2]);}
 afM55Poly(top,col[0]);
 const cut=profile.map(([a,b])=>P(a*.70,b*.68,depth+.004));afM55Poly(cut,col[3]);
}
const afM55Tooth=[[-.20,.68],[.20,.68],[.23,.90],[.12,1],[-.12,1],[-.23,.90]];
const afM55Needle=[[-.075,-.23],[.085,-.20],[.071,.26],[0,.73],[-.071,.26]];
const afM55Gem=[[0,-.36],[.23,-.11],[.23,.11],[0,.36],[-.23,.11],[-.23,-.11]];
const afM55Brass=['#f5d78e','#765232','#ab7241','#b67b44'],afM55Ivory=['#fff0c0','#8e673e','#b38c5a','#e3bc77'];
const afM55Blue=['#b8e2eb','#405f72','#648497','#78aebe'];
function afM55Dial(f,p,X,Y,r){
 const live=afM55Clamp(Math.min(p*8,(1-p)*7));
 if(live<=0||r<2)return;
 const lit=1-Math.min(1,((elapsed-f.t0)%.20)*7);
 ctx.save();
 try{
  // Keep the existing clock face visible between the bronzed fragments.
  const n=af285Lite()?4:6,turn=.16*Math.sin(p*8.3);
  for(let i=0;i<n;i++){if(i===2&&n===6)continue;
   ctx.globalAlpha=live*(.78+.16*lit);afM55Solid(X,Y,Math.PI*2*i/n+turn+.22,r*.97,.29,afM55Tooth,.043,afM55Brass);
  }
  ctx.globalAlpha=live*.95;
  afM55Solid(X,Y,-.7+p*6.2,r*.88,.31,afM55Needle,.035,afM55Ivory);
  ctx.globalAlpha=live*.9;
  afM55Solid(X,Y,1.6+p*1.36,r*.46,.31,afM55Needle,.04,afM55Brass);
 }finally{ctx.restore();}
 return [f.id,f.lane,f.x0,p];
}
function afM55Read(p){
 const ix=afM55Clamp(p)*(M55_INTERACT.length-1),i=Math.min(M55_INTERACT.length-2,Math.floor(ix)),q=ix-i;
 return [...M55_INTERACT[i].map((n,j)=>n+q*(M55_INTERACT[i+1][j]-n)),i];
}
function afM55Draw(){
 const out=[];
 for(const u of units){
  if(out.length>=12)break;
  if(u.hp<=0||u._afBattleGhost)continue;
  const mark=afM55Marks.get(u),w=afM55Winds.get(u);
  if(mark&&elapsed<mark.until&&(u.slowUntil||0)>elapsed&&!u.isBarrier&&(u.immuneUntil||0)<=elapsed){
   const a=af285Pos(u),stun=elapsed<mark.stun&&(u.stunUntil||0)>elapsed;
   const s=a.px*(stun?.48:u.isBoss?.37:.32),q=afM55Clamp((mark.until-elapsed)/.14);
   ctx.save();try{
    ctx.globalAlpha=q*(stun?.88:.66);
    for(const d of [-1,1]){
     const x=a.x+d*a.px*.25, y=a.y-a.px*.01;
     afM55Solid(x,y,d*.9,s,.55,afM55Gem,.15,stun?afM55Ivory:afM55Blue);
    }
   }finally{ctx.restore();}
   out.push([stun?'stun':'slow',u.uid,u.lane,u.x,mark.t,mark.until]);
  }
  if(w&&u._af285S===AF285_CAST&&w.lane===u.lane&&elapsed>=w.t&&elapsed<w.t+w.life){
   const p=(elapsed-w.t)/w.life,a=af285Pos(u),dir=af285Dir(u),[dx,dz,tw,fr]=afM55Read(p),s=a.px;
   const x=a.x+dir*s*(.25+dx*.23),y=a.y-s*(.65+dz*.28);
   ctx.save();try{
    ctx.globalAlpha=.90;
    afM55Solid(x,y,dir*(tw*.95+.38),s*.61,.78,afM55Gem,.09,afM55Ivory);
   }finally{ctx.restore();}
   out.push(['wind',u.uid,u.lane,fr,x,y]);
  }
 }
 return out;
}
