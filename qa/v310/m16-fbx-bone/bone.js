/* M16 original 2D art. Separate left-handed normal cut and single post-death
   bone fragments. All 3D facets are visual, keyed to actual engine events. */
const afM16Kind='af37_iskelet_savasci',afM16Bone=new WeakMap(),afM16Normals=[];
function afM16Phase(u,env,P){
 if(P||env.stun||!(u.hp>0)||u._afBattleGhost)return null;
 const t=elapsed-(u._afHitAt??-9);
 if(t>=0&&t<.28)return t/.28;
 if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
  return Math.min(-.002,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt));
 return null;
}
function afM16Facet(x,y,s,d,p,death){
 if(!(p>=0&&p<1&&s>=9&&Number.isFinite(x+y+s)))return;
 const faces=[],color=death?['#ffedcc','#c2ab81','#70644f','#ded1a5']:['#d9f0d7','#9fc6b5','#52786c','#b6d6c9'];
 const n=death?5:3,ff=p*(2-p);
 for(let i=0;i<n;i++){
  const a=(death?-1.02:-.83)+i*(death?.29:.57),j=(i+1)%3;
  const h=death?.12+.033*j:.075+.02*j;
  const z=(i-(n-1)/2)*.078+ff*(j-1)*.15;
  const bx=(i-(n-1)/2)*.073+ff*(death?.34+i*.045:.23);
  const by=(death?.16:.02)-ff*(death?.35+.04*j:.21)+p*p*.12;
  const l=(death?.13+i%2*.034:.100-.013*j)*(1-.27*p);
  const dx=Math.cos(a)*l,dy=Math.sin(a)*l,w=h*(1-.40*p),
    vx=-Math.sin(a)*w*.50,vy=Math.cos(a)*w*.50;
  const raw=[[bx+dx*1.40,by+dy*1.40,z+.05],[bx-dx*.28+vx,by-dy*.28+vy,z+.06],
    [bx-dx*.35-vx,by-dy*.35-vy,z-.02],[bx-dx*.9,by-dy*.9,z-.11],
    [bx-dx*.20,by-dy*.20,z+h*.62]];
  const v=raw.map(([a,b,c])=>{const q=1/(1-c*.48);return [x+d*a*s*q,y+(b+c*.41)*s*q,c];});
  for(const [a,b,c,k] of [[0,1,4,0],[0,4,2,3],[1,3,4,1],[2,4,3,2],[0,2,1,2]])
   faces.push([v[a],v[b],v[c],color[k],v[a][2]+v[b][2]+v[c][2]]);
 }
 faces.sort((a,b)=>a[4]-b[4]);
 ctx.save();try{
  ctx.globalAlpha*=Math.pow(1-p,1.32)*(death?.96:.91);
  for(const [a,b,c,f] of faces){ctx.fillStyle=f;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fill();}
 }finally{ctx.restore();}
}
function afM16DeathFx(f,p){
 const q=afM16Bone.get(f);
 if(!q||af285Lite()||q.u._afBattleGhost)return false;
 const a=af285At(f.lane,f.x0),b=af285At(f.lane,q.x),s=Math.min(a.px,59);
 const gap=Math.min(s*.42,Math.abs(a.x-b.x)*.60);
 afM16Facet(a.x-q.d*gap,a.y-s*.43,s,q.d,p/.77,true);
 return true;
}
function afM16Normal(u,t){
 if(af285Lite()||u._afBattleGhost||t._afBattleGhost||!u._af321?.K?.m16Rigid||u.lane!==t.lane||afM16Normals.length>=3)return false;
 afM16Normals.push({u,t,lane:t.lane,at:elapsed});return true;
}
function afM16DrawNormals(){
 for(let j=afM16Normals.length-1;j>=0;j--){
  const e=afM16Normals[j],p=(elapsed-e.at)/.17;
  if(!(p>=0&&p<1)||!units.includes(e.u)||e.u.lane!==e.lane||e.t.lane!==e.lane){afM16Normals.splice(j,1);continue;}
  if(!e.pin){
   const u=e.u,v=af285Pos(e.t),s=Math.min(v.px,57),d=Math.sign(e.t.x-u.x)||af285Dir(u),st=u._af321;
   const x=v.x-d*s*.24,y=v.y-s*.49;
   const h=st?.P?.m16Pose&&st.M&&st.V?AF321.bonePoint(st.K,st.M,AF321.BONES.WP[0],71,125,st.V):null;
   const b=h?.every(Number.isFinite)&&Math.hypot(h[0]-x,h[1]-y)<s*.67;
   e.pin=[b?x*.68+h[0]*.32:x,b?y*.68+h[1]*.32:y,s,d];
  }
  afM16Facet(...e.pin,p,false);
 }
}
