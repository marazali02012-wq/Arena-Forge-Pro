/* M10: real XYZ geometry projected into the existing 2D field. No WebGL dependency;
   no new gameplay state and no new network payload. */
const afM10SealKey='af37_kizil_duellocu';
const afM10SheetSource=new WeakMap();
const afM10Facets=[[0,2,3],[0,3,4],[0,4,5],[0,5,2],[1,3,2],[1,4,3],[1,5,4],[1,2,5]];
function afM10Facet(x,y,size,theta,opacity,kind){
  const c=Math.cos(theta),s=Math.sin(theta),w=kind?.61:.88,depth=kind?.28:.50;
  const rgb=kind?['#ffe5cc','#e98d83','#ffbaa2','#a65069','#612749','#b52d57','#571836','#ba5471']:
    ['#ffe7d8','#e88897','#ffb7b0','#d94f77','#9c2550','#f06488','#601637','#ad294d'];
  // Separate lit tips, four girdle vertices and eight depth-sorted volumes.
  const v=[[0,-1,0],[0,1,0],[-w,.05,0],[0,-.07,depth],[w,.05,0],[0,-.05,-depth]]
    .map(([a,b,d])=>{const e=a*c+d*s,z=d*c-a*s,k=1/(1-z*.25);return [x+e*size*k,y+(b-z*.24)*size*k,z]});
  const sorted=afM10Facets.map((f,i)=>[f,i,f.reduce((n,j)=>n+v[j][2],0)]).sort((a,b)=>a[2]-b[2]);
  ctx.globalAlpha=opacity;
  for(const [f,i] of sorted){
    ctx.fillStyle=rgb[i];ctx.beginPath();ctx.moveTo(v[f[0]][0],v[f[0]][1]);ctx.lineTo(v[f[1]][0],v[f[1]][1]);
    ctx.lineTo(v[f[2]][0],v[f[2]][1]);ctx.closePath();ctx.fill();
  }
}
function afM10HitSeal(f,p){
  if(f.card!==afM10SealKey||f.a!==7||f.b!==0)return false;
  const owner=afM10SheetSource.get(f),t=owner?owner.target:null;
  if(!owner)return false; // Old/remote sheet remains untouched.
  if(!t||t.hp<=0||t.lane!==f.lane||!units.includes(t))return true;
  if(af285Lite())return false;
  const q=p*f.life/.40;
  if(q>=1)return true;
  const v=af285Pos(t),a=Math.min(v.px,60),dir=f.team==='ally'?1:-1;
  if(!(Number.isFinite(v.x+v.y+a)&&a>=10))return false;
  const life=1-q,core=Math.min(1,life*2.1),x=v.x+dir*a*.14,y=v.y-a*.41;
  ctx.save();
  try{
    // Side planes expand away from the point of actual contact, never into the HP strip.
    const glow=ctx.createRadialGradient(x,y,0,x,y,a*(.19+.23*q));
    glow.addColorStop(0,'rgba(255,180,147,.43)');glow.addColorStop(.42,'rgba(211,63,107,.28)');glow.addColorStop(1,'rgba(161,30,74,0)');
    ctx.globalAlpha=core;ctx.fillStyle=glow;ctx.fillRect(x-a*.5,y-a*.5,a,a);
    afM10Facet(x,y,a*(.16+.09*q),dir*(.39+q*2.8),core,true);
    for(let j=0;j<5;j++){
      const side=j%2?1:-1,k=.13+.039*j;
      afM10Facet(x+dir*side*a*(.09+k*q*1.8),y+a*((.045*j-.08)*q+q*q*.08),
        a*(.068-j*.005)*(1-q*.48),j*1.2+dir*q*3.7,life*.90,false);
    }
  }finally{ctx.restore();}
  return true;
}
function afM10ActiveSeals(){
  const lite=af285Lite(),seen=new Set();
  for(const u of units){
    if(u?.heroType!==afM10SealKey||!(u.hp>0)||!(u._af285DuelUntil>elapsed))continue;
    const t=u._af285DuelTarget;
    if(!t||!(t.hp>0)||t._afBattleGhost||af264Hidden(t)||!units.includes(t)||seen.has(t)||t.team===u.team)continue;
    const p=af285Pos(t),a=Math.min(p.px,60),dir=t.team==='ally'?-1:1,q=u._af285DuelUntil-elapsed;
    if(!(Number.isFinite(p.x+p.y+a)&&a>=10))continue;
    seen.add(t);ctx.save();
    try{
      const x=p.x+dir*a*.31,y=p.y-a*.13;
      if(!lite){
      const glow=ctx.createRadialGradient(x,y,0,x,y,a*.16);
      glow.addColorStop(0,'rgba(231,107,117,.5)');glow.addColorStop(1,'rgba(112,21,53,0)');
      ctx.globalAlpha=Math.min(1,q*6);ctx.fillStyle=glow;ctx.fillRect(x-a*.18,y-a*.18,a*.36,a*.36);
      }
      afM10Facet(x,y,a*.104,lite?.7:1.0+q*2.3,Math.min(.9,q*5),true);
    }finally{ctx.restore();}
    if(seen.size===3)break;
  }
}
const afM10Cuts=[];
function afM10NormalAdmit(u,t){
  if(af285Lite()||u._afBattleGhost||t._afBattleGhost||!u._af321?.K?.restArm
    ||afM10Cuts.length>=4||t.lane!==u.lane)return false;
  afM10Cuts.push({u,t,at:elapsed,lane:t.lane,origin:null});return true;
}
function afM10NormalCuts(){
  for(let j=afM10Cuts.length-1;j>=0;j--){
    const e=afM10Cuts[j],age=elapsed-e.at;
    if(!(age>=0&&age<.22)||!units.includes(e.u)||!units.includes(e.t)||e.t.lane!==e.lane){afM10Cuts.splice(j,1);continue;}
    const v=af285Pos(e.t),a=Math.min(v.px,60),d=e.u.x<=e.t.x?1:-1,q=age/.22;
    if(!e.origin){
      const xx=v.x-d*a*.16,yy=v.y-a*.48,st=e.u._af321;
      const tip=st?.P?.m10Pose&&st.M&&st.V?AF321.tipPoint(st.K,st.M,st.V):null;
      const bound=a*.27;
      e.origin=tip?.every(Number.isFinite)&&Math.hypot(tip[0]-xx,tip[1]-yy)<=a*.85?
        [xx+Math.max(-bound,Math.min(bound,(tip[0]-xx)*.55)),yy+Math.max(-bound,Math.min(bound,(tip[1]-yy)*.55))]:[xx,yy];
    }
    const [x,y]=e.origin;
    if(!Number.isFinite(x+y+a))continue;
    // Four tapered sections with XYZ cross-sections form a thin, convex cutting edge.
    const rings=[];
    for(let i=0;i<6;i++){
      const k=i/5,ang=-1.02+k*1.91;
      const b=Math.sin(Math.PI*k),w=.019+.059*b,z=.049*b;
      const cx=d*(.47*Math.sin(ang)+q*.18),cy=.115*(1-Math.cos(ang))+.078*q,cz=.28*Math.cos(ang)-.08;
      rings.push([[0,-w,0],[0,0,z],[0,w*.64,0],[0,0,-z]].map(([xx,yy,zz])=>{
        const dep=cz+zz,k2=1/(1-dep*.6);
        return [x+(cx+xx)*a*k2,y+(cy+yy-dep*.24)*a*k2,dep];
      }));
    }
    const faces=[];
    for(let i=0;i<5;i++)for(let k=0;k<4;k++){
      const n=(k+1)%4,p=[rings[i][k],rings[i+1][k],rings[i+1][n],rings[i][n]];
      faces.push([p,k,p.reduce((n,v)=>n+v[2],0)]);
    }
    faces.sort((p,r)=>p[2]-r[2]);ctx.save();
    try{
      ctx.globalAlpha=(1-q)*.94;
      const ink=['#ffd4bf','#d84d64','#792644','#ffecda'];
      for(const [p,k] of faces){
        ctx.fillStyle=ink[k];ctx.beginPath();ctx.moveTo(p[0][0],p[0][1]);
        for(const [xx,yy] of p.slice(1))ctx.lineTo(xx,yy);
        ctx.closePath();ctx.fill();
      }
    }finally{ctx.restore();}
  }
}
