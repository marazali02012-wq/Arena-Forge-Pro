/* M14 Samuray: actual single counter event produces a short two-sided steel cut.
   Visual state is independent from damage and match state. */
const afM14Kind='af37_samuray',afM14At=new WeakMap(),afM14Hits=new WeakMap(),afM14Normals=[];
function afM14Read(u,env,P){
 if(u.heroType!==afM14Kind||!(u.hp>0)||env.stun||u._afBattleGhost)return null;
 const age=elapsed-(afM14At.get(u)??-9);
 if(age>=0&&age<.29)return {kind:'counter',t:age/.29};
 if(u._af285CounterUntil>elapsed)return {kind:'guard',t:0};
 if(P?.s===AF285_WIND)return {kind:'guard',t:-1+P.p*.65};
 if(P?.s===AF285_CAST)return {kind:'guard',t:-.35+P.p*.35};
 if(!P){
  const n=elapsed-(u._afHitAt??-9);
  if(n>=0&&n<.31)return {kind:'normal',t:n/.31};
  if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
   return {kind:'normal',t:Math.min(-.003,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
 }
 return null;
}
function afM14Steel(x,y,s,dir,p,special){
 if(!(Number.isFinite(x+y+s)&&s>=10&&p>=0&&p<1))return;
 const world=[],face=[],depth=p*.19,amt=special?8:5,opacity=(1-p)**1.5;
 for(let i=0;i<=amt;i++){
  const k=i/amt,a=-.61+k*1.28+p*.37,wide=(special?.42:.30)*(1-.40*p);
  const t=(.22+k*.67)*wide, d=(Math.sin(k*Math.PI)*(.16+(special?.07:0))+depth);
  world.push([[-.042,-.032,.04],[.019,0,.009],[.055,.04,-.025]].map(([u,v,w])=>{
   const z=d+w,pr=(1-z*.48)**-1;
   return [x+dir*(Math.cos(a)*t+u+p*.07)*s*pr,y+(Math.sin(a)*t*.72+v-z*.44)*s*pr,z];
  }));
 }
 for(let i=1;i<=amt;i++){
  const a=world[i-1],b=world[i],mark=i%3===0?'#e8f1ff':'#b9d7ef',blue=i%2===0?'#7299b6':'#55778f';
  for(const [x,y,z,c] of [[a[0],b[0],b[1],'#455871'],[a[0],b[1],a[1],mark],[a[1],b[1],b[2],blue],[a[1],b[2],a[2],'#8ba3bb']])face.push([x,y,z,c,x[2]+y[2]+z[2]]);
 }
 face.sort((a,b)=>a[4]-b[4]);
 ctx.save();try{
  ctx.globalAlpha*=opacity*(special?.84:.72);
  for(const [a,b,c,col] of face){ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fill();}
 }finally{ctx.restore();}
}
function afM14Where(u,t,p,high){
 const v=t?af285Pos(t):p,dir=af285Dir(u),s=Math.min(v.px,57),st=u._af321;
 const x=v.x-dir*s*.23,y=v.y-s*(high?.57:.48);
 const h=st?.P?.m14Pose&&st.M&&st.V?AF321.bonePoint(st.K,st.M,AF321.BONES.WP[0],168,220,st.V):null;
 const n=h?.every(Number.isFinite)&&Math.hypot(h[0]-x,h[1]-y)<s*.60;
 return [n?x*.72+h[0]*.28:x,n?y*.72+h[1]*.28:y,s,dir];
}
function afM14CounterFX(f,p,c){
 const e=afM14Hits.get(f);
 if(!e||af285Lite()||e.u._afBattleGhost||!e.u._af321?.K?.m14Rigid)return false;
 e.origin||=afM14Where(e.u,e.t,c,true);
 // A short blade glint, followed by the unchanged original ice impact atlas.
 afM14Steel(...e.origin,p/.36,true);
 return true;
}
function afM14Admit(u,t){
 if(af285Lite()||t._afBattleGhost||u._afBattleGhost||!u._af321?.K?.m14Rigid||afM14Normals.length>=3||u.lane!==t.lane)return false;
 afM14Normals.push({u,t,at:elapsed,lane:t.lane});return true;
}
function afM14NormalDraw(){
 for(let i=afM14Normals.length-1;i>=0;i--){
  const e=afM14Normals[i],q=(elapsed-e.at)/.15;
  if(!(q>=0&&q<1)||!units.includes(e.u)||e.u.lane!==e.lane||e.t.lane!==e.lane){afM14Normals.splice(i,1);continue;}
  e.origin||=afM14Where(e.u,e.t,null,false);
  afM14Steel(...e.origin,q,false);
 }
}
