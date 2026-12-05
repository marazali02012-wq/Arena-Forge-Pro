/* M15: existing 2D body and one rigid original axe. Fx is emitted only
   by existing move/hit events. No multiplayer payload or gameplay change. */
const afM15Kind='af37_ork_savasci',afM15Contact=new WeakMap(),afM15Owner=new WeakMap(),afM15Normals=[];
function afM15Phase(u,env,P){
 if(!(u.hp>0)||env.stun||u._afBattleGhost)return null;
 if(P?.s===AF285_WIND)return {kind:'charge',t:-1+.57*P.p};
 if(P?.s===AF285_CAST)return {kind:'charge',t:-.43+.43*P.p};
 if(P?.s===AF285_REC&&Math.abs((afM15Contact.get(u)??-9)-u._af285A)<.09)
  return {kind:'charge',t:P.p};
 if(!P){
  const n=elapsed-(u._afHitAt??-9);
  if(n>=0&&n<.31)return {kind:'chop',t:n/.31};
  if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
   return {kind:'chop',t:Math.min(-.002,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
 }
 return null;
}
function afM15Geometry(x,y,s,dir,p,mode){
 if(!(p>=0&&p<1&&s>=8&&Number.isFinite(x+y+s)))return;
 const F=[],num=mode===0?5:mode===1?6:3;
 // Irregular tetrahedra in lane space. Project depth and draw back-to-front.
 // Stone/dust on the path, warmer facets at the real shoulder contact.
 for(let i=0;i<num;i++){
  const m=(i*37%13)/12,z0=(m-.5)*.44;
  const z=z0+p*(i%2?.19:-.13),x0=(i-(num-1)*.5)*(mode===0?.16:.078);
  const xx=x0+p*(mode===0?-.34:.18+i*.052),h=mode===0?.026:.044+(i*7%5)*.016;
  const yy=-h-Math.sin(Math.PI*p)*(.07+m*.18);
  const r=(mode===0?.082:mode===1?.089:.059)*(1-.4*p)*(.64+.48*m);
  const v=[[xx-r,yy,z],[xx+r*.42,yy-r*.7,z-r*.65],[xx+r*.85,yy+r*.45,z+r*.55],[xx-r*.25,yy+r*.85,z+r*.7]]
    .map(([a,b,d])=>{const f=1/(1-d*.56);return [x+dir*a*s*f,y+(b+d*.45)*s*f,d]});
  const colors=mode===0?['#b29a79','#887563','#5c4e44']:mode===1?['#fbc288','#c57d52','#774737']:['#ffe5be','#b4a294','#746a60'];
  for(const [i,j,k,c] of [[0,1,2,0],[0,2,3,1],[1,2,3,2]])F.push([v[i],v[j],v[k],colors[c],v[i][2]+v[j][2]+v[k][2]]);
 }
 F.sort((a,b)=>a[4]-b[4]);
 ctx.save();try{
   ctx.globalAlpha*=(1-p)**1.35*(mode===0?.74:.94);
   for(const [a,b,c,col] of F){ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fill();}
 }finally{ctx.restore();}
}
function afM15Effect(f,p){
 const e=afM15Owner.get(f);
 if(!e||af285Lite()||e.u._afBattleGhost||!e.u._af321?.K?.m15Rigid)return false;
 const dir=e.dir,a=af285At(f.lane,f.x0),s=Math.min(a.px,68);
 if(f.k==='shadow_dash'){
  const b=af285At(f.lane,f.x1),x=a.x+(b.x-a.x)*(.7-.36*p);
  afM15Geometry(x,a.y-s*.02,s,dir,p,0);
 }else{
  afM15Geometry(a.x-dir*s*.14,a.y-s*.48,s,dir,p/.69,1);
 }
 return true;
}
function afM15Normal(u,t){
 if(af285Lite()||u._afBattleGhost||t._afBattleGhost||!u._af321?.K?.m15Rigid||u.lane!==t.lane||afM15Normals.length>=3)return false;
 afM15Normals.push({u,t,at:elapsed,lane:u.lane});return true;
}
function afM15DrawNormals(){
 for(let i=afM15Normals.length-1;i>=0;i--){
  const f=afM15Normals[i],p=(elapsed-f.at)/.14;
  if(!(p>=0&&p<1)||!units.includes(f.u)||f.u.lane!==f.lane||f.t.lane!==f.lane){afM15Normals.splice(i,1);continue;}
  if(!f.origin){const t=af285Pos(f.t),s=Math.min(t.px,55),d=af285Dir(f.u);
   f.origin=[t.x-d*s*.20,t.y-s*.50,s,d];}
  afM15Geometry(...f.origin,p,2);
 }
}
