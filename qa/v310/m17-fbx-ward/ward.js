/* M17: actual guard raise and distinct overhead melee. Old shared dome, absorb,
   event payload, action state, character textures and lower-power path remain. */
const afM17Kind='af37_iskelet_kalkanli',afM17Walls=new WeakMap(),afM17Normals=[];
function afM17Phase(u,env,P){
 if(env.stun||!(u.hp>0)||u._afBattleGhost)return null;
 if(P?.s===AF285_WIND)return {k:'ward',q:-1+.70*P.p};
 if(P?.s===AF285_CAST)return {k:'ward',q:-.30+.30*P.p};
 if(P?.s===AF285_REC&&u._af285Dome>0&&Math.abs(u._af285Dome-u._af285A)<.10)return {k:'ward',q:P.p};
 if(!P){
  const a=elapsed-(u._afHitAt??-9);
  if(a>=0&&a<.28)return {k:'normal',q:a/.28};
  if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
   return {k:'normal',q:Math.min(-.002,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
 }
 return null;
}
function afM17Near(u,spec,i,pt){
 const st=u?._af321;
 if(!st?.K?.m17Rigid||!st.M||!st.V)return null;
 const h=AF321.bonePoint(st.K,st.M,AF321.BONES.WP[i],pt[0],pt[1],st.V);
 return h?.every(Number.isFinite)&&Math.hypot(h[0]-spec[0],h[1]-spec[1])<spec[2]*.75?h:null;
}
function afM17Mesh(x,y,s,d,p,wall){
 if(!(p>=0&&p<1&&s>=10&&Number.isFinite(x+y+s)))return;
 const faces=[],ink=wall?['#e9d8ac','#cdb98c','#8a775c','#5b5145','#f5e7c5']:['#e9e8d9','#b3c3b8','#738c86','#424d48','#f0f3e8'];
 const add=(a,b,c,col)=>faces.push([a,b,c,col,a[2]+b[2]+c[2]]);
 if(wall){
   const grown=.75+.25*(1-(1-Math.min(1,p*3))**2);
   // Split faulds with an oval section. Depth slopes narrow toward the front,
   // so it looks like a curved set of ribs rather than translucent stripes.
   for(let j=0;j<3;j++){
    const dz=(j-1)*.135,xx=(j-1)*.115,h=(.30-.06*Math.abs(j-1))*grown,levels=[];
    for(let k=0;k<5;k++){
      const t=k/4,w=(.024+.031*Math.sin(t*Math.PI)**.63)*(j===1?1.10:1);
      const ox=xx+.12*Math.sin(Math.PI*t)+p*.08,oy=(.5-t)*h*2,oz=dz+.11*Math.sin(t*Math.PI);
      levels.push(Array.from({length:4},(_,i)=>{
        const a=i*Math.PI*.5+.66,z=oz+Math.sin(a)*w;
        const g=1/(1-z*.55);
        return [x+d*(ox+Math.cos(a)*w)*s*g,y+(oy+z*.40)*s*g,z];
      }));
    }
    for(let k=1;k<levels.length;k++)for(let q=0;q<4;q++){
      const c=levels[k-1],n=levels[k],v=(q+1)%4;
      add(c[q],n[q],n[v],ink[q]);add(c[q],n[v],c[v],ink[q]);
    }
    for(const row of [levels[0],levels[4]]){add(row[0],row[1],row[2],ink[4]);add(row[0],row[2],row[3],ink[1]);}
   }
 }else{
  // Two small beveled slivers from the short sword, not a radial blast.
  for(let i=0;i<2;i++){
   const ne=(u,v,z)=>{const g=1/(1-z*.55);return [x+d*u*s*g,y+(v+z*.38)*s*g,z];};
   const b=.11+i*.09+p*.21,h=-.10+i*.13-p*.20,z=.045+i*.10;
   const L=(.16-i*.034)*(1-.30*p);
   const A=ne(b+L,h-.16,z+.02),B=ne(b-L*.3,h+.08,z+.08),C=ne(b-L*.74,h+.15,z-.02),D=ne(b+L*.10,h+.11,z-.07);
   add(A,B,C,ink[0]);add(A,C,D,ink[2]);add(A,D,B,ink[1]);
  }
 }
 faces.sort((a,b)=>a[4]-b[4]);
 ctx.save();try{
  ctx.globalAlpha*=(1-p)**1.50*(wall?.89:.93);
  for(const [a,b,c,col] of faces){ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fill();}
 }finally{ctx.restore();}
}
function afM17Wall(f,p){
 const u=afM17Walls.get(f);
 if(!u||af285Lite()||u._afBattleGhost||!u._af321?.K?.m17Rigid)return false;
 if(!(u.hp>0&&u.absorb>0&&u.absorbUntil>elapsed))return true;
 const v=af285Pos(u),s=Math.min(v.px,53),d=af285Dir(u),x=v.x+d*s*.71,y=v.y-s*.49;
 const real=afM17Near(u,[x,y,s],1,[164,170]);
 afM17Mesh(real?x*.70+real[0]*.30:x,real?y*.63+real[1]*.37:y,s,d,p/.74,true);
 return true;
}
function afM17Normal(u,t){
 if(af285Lite()||u._afBattleGhost||t._afBattleGhost||!u._af321?.K?.m17Rigid||u.lane!==t.lane||afM17Normals.length>=3)return false;
 afM17Normals.push({u,t,lane:t.lane,at:elapsed});return true;
}
function afM17DrawNormals(){
 for(let i=afM17Normals.length-1;i>=0;i--){
  const e=afM17Normals[i],p=(elapsed-e.at)/.16;
  if(!(p>=0&&p<1)||!units.includes(e.u)||e.u.lane!==e.lane||e.t.lane!==e.lane){afM17Normals.splice(i,1);continue;}
  if(!e.pin){
   const v=af285Pos(e.t),s=Math.min(v.px,49),d=Math.sign(e.t.x-e.u.x)||af285Dir(e.u);
   const x=v.x-d*s*.24,y=v.y-s*.44,h=afM17Near(e.u,[x,y,s],0,[138,203]);
   e.pin=[h?x*.71+h[0]*.29:x,h?y*.71+h[1]*.29:y,s,d];
  }
  afM17Mesh(...e.pin,p,false);
 }
}
