/* M19: distinct two-handed downward point, and actual rooted victim visuals. */
const afM19Kind='af37_buz_muhafizi',afM19RootSource=new WeakMap();
function afM19Phase(u,env,P){
 if(env.stun||u.hp<=0||u._afBattleGhost||af285Lite())return null;
 if(P?.s===AF285_WIND)return {k:'root',q:-1+.73*P.p};
 if(P?.s===AF285_CAST)return {k:'root',q:-.27+.27*P.p};
 if(P?.s===AF285_REC)return {k:'root',q:P.p};
 if(!P){
  const age=elapsed-(u._afHitAt??-10);
  if(age>=0&&age<.26)return {k:'normal',q:age/.26};
  if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
    return {k:'normal',q:Math.min(-.001,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
 }
 return null;
}
function afM19Lock(f,p){
 const tracked=afM19RootSource.get(f),v=tracked?.target;
 if(!v||af285Lite())return false;
 if(!units.includes(v)||v.hp<=0||v.lane!==f.lane||!(v._af264RootUntil>elapsed))return true;
 const at=af285Pos(v),s=Math.min(48,at.px),g=Math.min(1,p*9),fade=Math.max(0,Math.min(1,(v._af264RootUntil-elapsed)*6));
 if(s<8||!(g>0&&fade>0&&Number.isFinite(at.x+at.y+s)))return true;
 const faces=[],T=(x,y,z)=>{const d=1/(1-z*.5);return [at.x+x*s*d,at.y+(y+z*.42)*s*d,z];};
 // Short staggered crystal collars around both feet; leave the target's HP and attack readable.
 for(const [x,z,lean,h,w] of [[-.20,.055,.13,.37,.083],[.19,.085,-.12,.33,.075],[-.028,-.10,.035,.25,.066]]){
  const bottom=[],bevel=[];
  for(let i=0;i<4;i++){
   const a=Math.PI*.5*i+.64,dx=Math.cos(a)*w,dz=Math.sin(a)*w*.80;
   bottom.push(T(x+dx,.018,z+dz));bevel.push(T(x+dx*.66+lean*.67,-h*g*.62,z+dz*.66));
  }
  const A=T(x+lean,-h*g,z+.018),ink=['#c6f8fe','#3d8da8','#1d5074','#74c5da'];
  for(let i=0;i<4;i++){
   const j=(i+1)%4,depth=bottom[i][2]+bottom[j][2];
   faces.push([depth,ink[i],[bottom[i],bottom[j],bevel[j],bevel[i]]],[depth+.002,i===0||i===3?'#e7fbff':ink[i],[bevel[i],bevel[j],A]]);
  }
 }
 ctx.save();
 try{
  ctx.globalAlpha*=.78*fade*Math.min(1,p*13);
  for(const [,ink,v] of faces.sort((a,b)=>a[0]-b[0])){
   ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(v[0][0],v[0][1]);
   for(let i=1;i<v.length;i++)ctx.lineTo(v[i][0],v[i][1]);
   ctx.closePath();ctx.fill();
  }
 }finally{ctx.restore();}
 return true;
}
