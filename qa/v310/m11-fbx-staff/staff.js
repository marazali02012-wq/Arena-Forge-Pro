/* M11: tapered six-faced 3D wooden-staff pressure bursts; no combat state or network payload. */
const afM11Kind='af37_dovus_ustasi',afM11Ripostes=new WeakMap(),afM11Contacts=[];
function afM11Cap(u){
  const st=u?._af321,w=st?.K?.rig?.w?.[0];
  if(!st?.P?.m11Pose||!w?.c||!st.M||!st.V)return null;
  return AF321.bonePoint(st.K,st.M,AF321.BONES.WP[1],w.c[0],w.c[1],st.V);
}
function afM11Center(u,t,fall){
  const v=t?af285Pos(t):fall, s=Math.min(58,v.px),d=af285Dir(u);
  const b=[v.x-d*s*.22,v.y-s*.51],p=afM11Cap(u);
  if(p?.every(Number.isFinite)&&Math.hypot(p[0]-b[0],p[1]-b[1])<s*.9)
    return [b[0]+(p[0]-b[0])*.47,b[1]+(p[1]-b[1])*.47,s,d];
  return [...b,s,d];
}
function afM11Prism(x,y,s,d,q,special){
  if(!(Number.isFinite(x+y+s)&&s>=10&&q>=0&&q<1))return;
  const n=special?5:3,col=special?
    ['#c9fbea','#87d4cc','#eec791','#2c7775','#5c936e','#b2e0be']:
    ['#f4ffe4','#cdecaf','#80b8a0','#4b7e80','#7aac89','#a9cfb7'];
  const view=[];
  for(let j=0;j<n;j++){
    const k=j-(n-1)*.50,h=(1-q)*(.104-j*.009);
    const L=(special?.57:.37)*(.82+.18*Math.cos(k))*(.32+.68*(1-q));
    const xx=d*(.13*q+.10*k*q),yy=(k*.08)+(special?.09:.11)*q,zz=.14*k;
    const a=(special?-.16:-.51)+k*(special?.29:.37)+q*.29;
    const b=.65+j*.41+q*.82,c=Math.cos(a),f=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b);
    const shape=[[0,0,0],[L*.34,-h,0],[L*.37,0,h*.88],[L*.37,h,0],[L*.34,0,-h*.88],[L,0,0]];
    const m=shape.map(([z,w,v])=>{
      const wt=w*cb-v*sb,dep=zz+w*sb+v*cb;
      const ku=1/(1-dep*.42);
      return [x+(d*(c*z-f*wt)+xx)*s*ku,y+(f*z+c*wt+yy-dep*.31)*s*ku,dep];
    });
    const faces=[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]];
    for(let i=0;i<faces.length;i++){const v=faces[i].map(z=>m[z]);view.push([v,col[(i+j)%col.length],v[0][2]+v[1][2]+v[2][2]]);}
  }
  view.sort((a,b)=>a[2]-b[2]);
  ctx.save();
  try{
    ctx.globalAlpha=(1-q)*(special?.91:.78);
    for(const [v,color] of view){
      ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(v[0][0],v[0][1]);ctx.lineTo(v[1][0],v[1][1]);ctx.lineTo(v[2][0],v[2][1]);ctx.closePath();ctx.fill();
    }
  }finally{ctx.restore();}
}
function afM11RiposteDraw(f,p){
  if(f.card!==afM11Kind||f.k!=='counter_strike'||af285Lite())return false;
  const e=afM11Ripostes.get(f);
  if(!e)return false;
  if(!e.origin)e.origin=afM11Center(e.u,e.t,af285At(f.lane,f.x0));
  afM11Prism(...e.origin,p/.70,true);
  return true;
}
function afM11Contact(u,t){
  if(af285Lite()||u._afBattleGhost||t._afBattleGhost||!u._af321?.K?.restArm||u.lane!==t.lane||afM11Contacts.length>=3)return false;
  afM11Contacts.push({u,t,at:elapsed,origin:null});return true;
}
function afM11DrawContacts(){
  for(let j=afM11Contacts.length-1;j>=0;j--){
    const e=afM11Contacts[j],q=(elapsed-e.at)/.17;
    if(!(q>=0&&q<1)||!units.includes(e.u)||e.u.lane!==e.t.lane){afM11Contacts.splice(j,1);continue;}
    if(!e.origin)e.origin=afM11Center(e.u,e.t,af285At(e.t.lane,e.t.x));
    afM11Prism(...e.origin,q,false);
  }
}
