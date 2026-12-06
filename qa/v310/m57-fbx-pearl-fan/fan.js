const afM57Kind='afn_sedef_pervane';
let afM57Openings=new WeakMap(),afM57Shards=[];
const afM57Clamp=x=>Math.max(0,Math.min(1,x));
function afM57Open(u){afM57Openings.set(u,elapsed);}
function afM57Record(t,s){
 if(t.heroType!==afM57Kind||!s||s.target!==t||s.lane!==t.lane||!Number.isFinite(s.paintFromX)||!Number.isFinite(s.paintTargetX))return;
 const d=Math.sign(s.paintTargetX-s.paintFromX)||af285Dir(s.u);
 if(afM57Shards.length>=12)afM57Shards.shift();
 afM57Shards.push({uid:t.uid,lane:t.lane,x:t.x,d,kind:s.kind,t:elapsed,life:.36});
}
function afM57Read(p){
 const ix=afM57Clamp(p)*(M57_RELOAD.length-1),i=Math.min(M57_RELOAD.length-2,Math.floor(ix)),q=ix-i;
 return [...M57_RELOAD[i].map((n,j)=>n+q*(M57_RELOAD[i+1][j]-n)),i];
}
function afM57Poly(P,c){
 ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(...P[0]);for(let i=1;i<P.length;i++)ctx.lineTo(...P[i]);ctx.closePath();ctx.fill();
}
function afM57Fan(X,Y,s,dir,q,twist,n){
 const A=(u,v,z)=>[X+dir*s*(u+.23*z),Y+s*(v-.44*z)], O=A(0,0,0), i0=-1.19+.32*twist;
 const w=.55+1.72*Math.sin(q*1.57);
 const at=(p,r,h)=>{const a=i0+p*w;return A(Math.cos(a)*r,-Math.sin(a)*r,h);};
 const col=['#cce9ea','#99c9d6','#e3d4ed','#a7b8db','#fff1d5','#a6cbd7','#ebdbee'];
 for(let i=0;i<n;i++){
  const k=i/n,j=(i+1)/n,a=at(k,.78,.12),b=at(j,.78,.12),c=at((k+j)/2,.98,.17);
  afM57Poly([O,at(k,.73,-.06),at((k+j)/2,.94,-.06),at(j,.73,-.06)],'#425b75');
  afM57Poly([O,a,c,b],col[i]);
  afM57Poly([O,a,c],i%2?'#a98bc0':'#718eac');
 }
 afM57Poly([A(-.081,.03,.01),A(.099,.03,.01),A(.084,-.09,.12),A(-.05,-.11,.12)],'#fbddad');
}
function afM57Shatter(k,p){
 const a=af285At(k.lane,k.x),s=a.px,from=a.x-k.d*s*.44,y=a.y-s*.57;
 const n=af285Lite()?5:8;
 ctx.save();
 try{
  ctx.globalAlpha=.96*(1-p*.80);
  if(p<.48){
   const kf=afM57Clamp(1-p/.48),r=s*(.09+.07*kf),x=from-k.d*s*.04;
   afM57Poly([[x-r,y],[x,y-r*1.15],[x+r,y],[x,y+r*.82]],'#547691');
   afM57Poly([[x-r*.62,y-r*.03],[x,y-r*.91],[x+r*.68,y],[x,y+r*.48]],'#fff6d8');
   afM57Poly([[x-r*.62,y-r*.03],[x,y-r*.91],[x,y+r*.48]],'#b6edff');
  }
  for(let j=0;j<n;j++){
   ctx.globalAlpha=.96*(1-p)*(1-.12*p);
   const phase=j/(n-1),dx=.19+phase*.54,dy=.10+.88*phase;
   const x=from-k.d*s*(.04+(p+.05)*dx),yy=y+s*((p+.06)*(phase%0.28-.12)-dy*p*1.16);
   const r=s*(.08+.026*Math.sin(j*2))*(1-.34*p);
   const spin=j*.83+p*1.68*k.d,c=Math.cos(spin),d=Math.sin(spin);
   const P=(u,v,z)=>[x+r*(u*c-v*d),yy+r*(u*d+v*c)-z*r*.6];
   const L=P(-.89,.24,0),U=P(.12,-1.05,.15),R=P(.81,.42,0),B=P(0,.65,-.33),m=P(.04,0,.64);
   afM57Poly([L,U,m],j%2?'#dec0ff':'#f0fbff');afM57Poly([U,R,m],j%2?'#fbe7d1':'#afdce6');
   afM57Poly([R,B,m],j%2?'#47567c':'#48658b');afM57Poly([B,L,m],'#97b9da');
  }
 }finally{ctx.restore();}
 return ['shard',k.uid,k.t,k.lane,k.x,k.d,k.kind];
}
function afM57Draw(){
 const out=[];if(afM57Shards.length){afM57Shards=afM57Shards.filter(k=>elapsed<k.t+k.life);for(const k of afM57Shards)if(elapsed>=k.t)out.push(afM57Shatter(k,(elapsed-k.t)/k.life));}
 for(const u of units){
  if(out.length>=12)break;
  const t=afM57Openings.get(u);
  if(t===undefined||u.hp<=0||u._afBattleGhost||!(u._af285S===AF285_WIND||u._af285S===AF285_CAST))continue;
  const q=afM57Clamp((elapsed-t)/.48),a=af285Pos(u),dir=af285Dir(u),s=a.px;
  const [f,z,tw,i]=afM57Read(q),x=a.x+dir*s*(.19+f*.28),y=a.y-s*(.57+z*.34);
  ctx.save();try{ctx.globalAlpha=.83*afM57Clamp(q*12);afM57Fan(x,y,s*.48,dir,q,tw,af285Lite()?4:7);}finally{ctx.restore();}
  out.push(['opening',u.uid,u.lane,i,x,y]);
 }
 return out;
}
