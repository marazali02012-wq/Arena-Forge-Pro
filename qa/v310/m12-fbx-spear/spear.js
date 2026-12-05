/* M12 canvas projection of tapered solid bronze/cyan spear-impact fins. */
const afM12Kind='af37_dovus_ustasi_ii',afM12Moves=new WeakMap(),afM12Effects=new WeakMap();
function afM12Pose(u,env,P){
  if(u.heroType!==afM12Kind||!(u.hp>0)||env.stun||u._afBattleGhost)return null;
  const r=afM12Moves.get(u);
  if(P?.s===AF285_WIND)return {kind:'first',t:-1+P.p*.77};
  if(P?.s===AF285_CAST)return {kind:'first',t:Math.min(-.001,-.23+P.p*.23)};
  if(r&&Math.abs(r.first-u._af285A)<.09){
    const age=elapsed-r.first;
    if(age>=0&&age<.155&&!r.second){
      if(age<.08)return {kind:'first',t:age/.08};
      const able=af285Free(u)&&(af285ValidTarget(u,r.target,r.reach)||af285Front(u,r.reach).length>0);
      return able?{kind:'second',t:(age-.08)/.08*.68}:{kind:'cancel',t:(age-.08)/.21};
    }
    if(r.second&&elapsed-r.second<.235)return {kind:'second',t:1+(elapsed-r.second)/.235};
    if(!r.second&&age>=.155&&age<.29)return {kind:'cancel',t:(age-.08)/.21};
  }
  if(!P){
    const age=elapsed-(u._afHitAt??-9);
    if(age>=0&&age<.27)return {kind:'normal',t:age/.27};
    if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
      return {kind:'normal',t:Math.min(-.003,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
  }
  return null;
}
function afM12Faces(x,y,s,d,q,second,jab=false){
  if(!(Number.isFinite(x+y+s)&&s>=10&&q>=0&&q<1))return;
  const N=jab?2:second?5:3,faces=[],taper=1-.55*q;
  const pal=jab?['#f4f1db','#d2c7a5','#8b846e','#616976','#c9c7ba','#73757e']:second?['#ebfff3','#b7eccc','#73afac','#377785','#d0f2df','#538e99']:['#fff6ce','#ecb777','#9f663b','#664b4d','#f8dba2','#8c5742'];
  for(let i=0;i<N;i++){
    const j=i-(N-1)/2,len=(jab?.285:second?.48:.37)*(1-.075*Math.abs(j))*taper,
      width=(jab?.050:second?.10:.075)*taper,r=second?j*.27-.07:j*.16+.07,ph=i*.56+q*.72;
    const a=Math.cos(r),b=Math.sin(r),c=Math.cos(ph),e=Math.sin(ph);
    const pts=[[0,0,0],[len*.31,-width,0],[len*.42,0,width*.91],[len*.31,width,0],[len*.40,0,-width*.91],[len,0,0]].map(([u,v,w])=>{
      const yy=v*c-w*e,zz=v*e+w*c+j*.070+q*.035;
      const pr=1/(1-zz*.46),F=a*u-b*yy, U=b*u+a*yy;
      return [x+d*(F+.14*q)*s*pr,y+(U+j*(second?.058:.035)-zz*.36+q*.09)*s*pr,zz];
    });
    const mesh=[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]];
    for(let k=0;k<mesh.length;k++){const p=mesh[k].map(v=>pts[v]);faces.push([p,p[0][2]+p[1][2]+p[2][2],pal[(k+i*2)%pal.length]]);}
  }
  faces.sort((a,b)=>a[1]-b[1]);
  const alpha=(1-q)*(jab?.80:second?.93:.86);
  ctx.save();try{
    ctx.globalAlpha*=alpha;
    for(const [[a,b,c],,shade] of faces){
      ctx.fillStyle=shade;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fill();
    }
  }finally{ctx.restore();}
}
function afM12Draw(f,p){
  const e=afM12Effects.get(f),st=e?.u?._af321;
  if(!e||!st?.K?.m12RigidPixels||af285Lite()||e.u._afBattleGhost||e.t._afBattleGhost)return false;
  if(!e.origin){
    const target=af285Pos(e.t),dir=af285Dir(e.u),s=Math.min(60,target.px),
      want=[target.x-dir*s*.23,target.y-s*(e.second?.58:.49)];
    const tip=st.M&&st.V?AF321.tipPoint(st.K,st.M,st.V):null,
      nearby=tip?.every(Number.isFinite)&&Math.hypot(tip[0]-want[0],tip[1]-want[1])<s*.68;
    e.origin=[nearby?want[0]*.60+tip[0]*.40:want[0],nearby?want[1]*.60+tip[1]*.40:want[1],s,dir];
  }
  afM12Faces(...e.origin,p,e.second);
  return true;
}
const afM12Normals=[];
function afM12Normal(u,t){
  if(af285Lite()||u._afBattleGhost||t._afBattleGhost||u.lane!==t.lane||!u._af321?.K?.m12RigidPixels||afM12Normals.length>=3)return false;
  afM12Normals.push({u,t,at:elapsed,lane:u.lane,origin:null});return true;
}
function afM12NormalDraw(){
  for(let i=afM12Normals.length-1;i>=0;i--){
    const e=afM12Normals[i],p=(elapsed-e.at)/.145,st=e.u._af321;
    if(!(p>=0&&p<1)||!units.includes(e.u)||e.u.lane!==e.lane){afM12Normals.splice(i,1);continue;}
    if(!e.origin){
      const v=af285Pos(e.t),s=Math.min(51,v.px),d=af285Dir(e.u),tip=st?.P?.m12Pose&&AF321.tipPoint(st.K,st.M,st.V);
      const x=v.x-d*s*.19,y=v.y-s*.5,near=tip&&Math.hypot(tip[0]-x,tip[1]-y)<s*.64;
      e.origin=[near?x*.65+tip[0]*.35:x,near?y*.65+tip[1]*.35:y,s,d];
    }
    afM12Faces(...e.origin,p,false,true);
  }
}
