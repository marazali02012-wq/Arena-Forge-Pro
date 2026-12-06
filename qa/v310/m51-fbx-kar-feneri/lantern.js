const afM51Kind='afn_kar_fenercisi';
let afM51Glow=new WeakMap();
const afM51Queue=new WeakMap();
function afM51Commit(q,h){
 const e=afM51Queue.get(q);
 if(e){if(h>0)afM51Glow.set(q[0],{...e,h,at:elapsed});afM51Queue.delete(q);}
}
function afM51Heal(v,n,u,main){
 const k=af378Heals.length,h=af327HealUnit(v,n,u);
 if(af378Heals.length>k)afM51Queue.set(af378Heals[af378Heals.length-1],{main});
 else if(h>0)afM51Glow.set(v,{main,h,at:elapsed});
 return h;
}
function afM51Facet(A,B,C,color){
 ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(...A);ctx.lineTo(...B);ctx.lineTo(...C);ctx.closePath();ctx.fill();
}
function afM51Star(x,y,r,h,rot,gold){
 // Crystal crown, 12 triangles around the raised centre and lower ridge.
 const t=[x,y-h*.48],b=[x,y+h*.18];
 const ring=Array.from({length:6},(_,j)=>{const a=rot+j*Math.PI/3;return [x+Math.cos(a)*r,y+Math.sin(a)*h*.40];});
 for(let j=0;j<6;j++){
  const z=(j+1)%6;
  afM51Facet(ring[j],ring[z],b,j<3?'#2d657e':'#396e9d');
  afM51Facet(ring[j],ring[z],t,gold?(j%2?'#ffeeb0':'#f6d379'):(j%2?'#d9f5ff':'#8cd5f2'));
 }
}
function afM51Recall(u,p,s){
 if(af285Lite()||u._afBattleGhost)return null;
 const v=af285Pos(u),d=af285Dir(u);
 const q=s===AF285_WIND?p*47:47+16*p;
 const j=Math.min(62,Math.floor(q)),a=M51_LIFT[j],b=M51_LIFT[j+1],t=q-j;
 const x=v.x+d*v.px*(.44+(a[0]+(b[0]-a[0])*t)*.30);
 const y=v.y-v.px*(.34+(a[1]+(b[1]-a[1])*t)*.42);
 ctx.save();try{
  const m=s===AF285_WIND?.38+p*.36:.72-p*.38;
  ctx.globalAlpha=m;
  afM51Star(x,y,v.px*.10,v.px*.20,q*.065,false);
 }finally{ctx.restore();}
 return ['lantern',u.uid,q];
}
function afM51Draw(){
 const out=[];
 for(const v of units){
  if(!v||v.hp<=0||v._afBattleGhost)continue;
  if(v.heroType===afM51Kind){
   const P=af285Busy(v)?af285PoseOf(v):null;
   if(P&&(P.s===AF285_WIND||P.s===AF285_CAST)){
    const k=afM51Recall(v,P.p,P.s);if(k)out.push(k);
   }
  }
  const z=afM51Glow.get(v);if(!z)continue;
  const age=elapsed-z.at;
  if(age<.08||age>=.78)continue;
  const p=af285Pos(v),s=Math.min(48,p.px),q=age/.78,low=af285Lite(),n=low?2:(z.main?5:3);
  ctx.save();try{
   ctx.globalAlpha=Math.min(.94,(age-.08)*7)*Math.min(1,(1-q)*2.8);
   for(let j=0;j<n;j++){
    const a=j*6.283/n+age*.65,t=(Math.cos(a)+1)/2;
    const x=p.x+s*Math.cos(a)*(.31+q*.08),y=p.y+2+s*.08*Math.sin(a)-s*(q*.15+t*.03);
    afM51Star(x,y,s*(z.main?.106:.079),s*(z.main?.132:.105),a*.37,z.main&&j%2===0);
   }
  }finally{ctx.restore();}
  out.push(['heal',v.uid,z.at,z.h,z.main]);
 }
 return out;
}
