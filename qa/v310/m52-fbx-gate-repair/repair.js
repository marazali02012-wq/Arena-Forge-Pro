const afM52Kind='afn_kapi_ustasi';
let afM52Portals=[null,null],afM52Walls=new WeakMap();
function afM52Reset(){afM52Portals=[null,null];afM52Walls=new WeakMap();}
function afM52PortalRepair(u,c){
 const before=af285Portal(u).hp,r=af285PortalRepair(u,12);
 if(r){const d=af285Portal(u).hp-before;if(d>0)afM52Portals[u.team==='ally'?0:1]={team:u.team,lane:c.lane,x:c.x,at:elapsed,d};}
 return r;
}
function afM52Wall(t,n,d){
 const before=t.absorb||0,prior=t.absorbUntil||0;
 af285BoneWall(t,n,d);
 if(t.absorb>before||t.absorbUntil>prior)afM52Walls.set(t,{until:t.absorbUntil,at:elapsed,from:before,amount:t.absorb});
}
function afM52Tri(A,B,C,c){ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(...A);ctx.lineTo(...B);ctx.lineTo(...C);ctx.closePath();ctx.fill();}
function afM52Rivet(x,y,s,turn,alt){
 const r=s*.61,h=s*.85,k=.36*Math.sin(turn),dx=Math.cos(turn)*s*.34;
 // Five vertices and a visible rear depth facet: hand hammered bronze, not a flat halo.
 const L=[x-r,y],T=[x+dx,y-h],R=[x+r,y],B=[x-dx,y+h*.7],C=[x+k*s,y-h*.17],Z=[R[0]+s*.20,R[1]-s*.34];
 afM52Tri(T,R,Z,alt?'#7c542f':'#335164');afM52Tri(R,B,Z,alt?'#694425':'#274057');
 afM52Tri(L,T,C,alt?'#f7dc94':'#daedab');afM52Tri(T,R,C,alt?'#ce914c':'#98b988');
 afM52Tri(R,B,C,alt?'#a76239':'#627761');afM52Tri(B,L,C,alt?'#deae62':'#a1ce9b');
}
function afM52Lift(u,P){
 if(af285Lite())return null;
 const q=P.s===AF285_WIND?P.p*64:64+P.p*26,i=Math.min(89,Math.floor(q)),k=q-i;
 const a=M52_LOCK[i],b=M52_LOCK[i+1],p=af285Pos(u),d=af285Dir(u);
 const x=p.x+d*p.px*(.26+(a[0]+(b[0]-a[0])*k)*.36),y=p.y-p.px*(.54+(a[1]+(b[1]-a[1])*k)*.37);
 ctx.save();try{ctx.globalAlpha=.44+.4*P.p;afM52Rivet(x,y,p.px*.128,q*.07,true);}finally{ctx.restore();}
 return ['work',u.uid,q];
}
function afM52Draw(){
 const out=[];
 for(const z of afM52Portals){
  if(!z)continue;
  const age=elapsed-z.at;if(age<0||age>=.74)continue;
  const p=af285At(z.lane,z.x),s=p.px,d=z.team==='ally'?1:-1,k=age/.74,lo=af285Lite();
  ctx.save();try{
   ctx.globalAlpha=Math.min(.97,1.12-k*.88);
   const n=lo?3:5;
   for(let i=0;i<n;i++){
    const a=i/(n-1),x=p.x+d*s*(.12+.55*Math.sin(a*Math.PI)*k),y=p.y-s*(a*.75+.19)+Math.sin(k*4+i)*s*.028;
    afM52Rivet(x,y,s*(.108-k*.065),(i-k)*1.5,true);
   }
  }finally{ctx.restore();}
  out.push(['repair',z.team,z.at,z.d,z.lane]);
 }
 for(const u of units){
  if(!u||u.hp<=0||u._afBattleGhost||u._afp177CaptiveBy)continue;
  if(u.heroType===afM52Kind){
   const P=af285Busy(u)?af285PoseOf(u):null;
   if(P&&(P.s===AF285_WIND||P.s===AF285_CAST)){const a=afM52Lift(u,P);if(a)out.push(a);}
  }
  const z=afM52Walls.get(u);
  if(!z||!(u.absorb>0)||u.absorbUntil!==z.until||elapsed>=z.until)continue;
  const p=af285Pos(u),s=Math.min(47,p.px),fade=Math.min(.92,(z.until-elapsed)*4.7),d=af285Dir(u),n=af285Lite()?3:5;
  ctx.save();try{
   ctx.globalAlpha=fade;
   for(let j=0;j<n;j++){
    const k=j/(n-1)-.5,x=p.x+d*s*(.20+Math.cos(k*2)*.23),y=p.y+k*s*.58-s*.29;
    afM52Rivet(x+d*k*s*.08,y,s*.113,k*2.7,false);
   }
  }finally{ctx.restore();}
  out.push(['ward',u.uid,z.until,z.from,z.amount]);
 }
 return out;
}
