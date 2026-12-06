const afM53Kind='afn_kiragi_dokuyucusu';
let afM53Lines=new WeakMap(),afM53Knots=new WeakMap();
function afM53Ribbon(A,B,C,D,c,d){
 ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(...A);ctx.lineTo(...B);ctx.lineTo(...C);ctx.closePath();ctx.fill();
 ctx.fillStyle=d;ctx.beginPath();ctx.moveTo(...A);ctx.lineTo(...C);ctx.lineTo(...D);ctx.closePath();ctx.fill();
}
function afM53Begin(u,c,dur){
 afM53Lines.set(u,{uid:u.uid,team:u.team,lane:u.lane,x0:u.x,x1:c.x,t0:elapsed,life:dur});
}
function afM53Flight(f,p){
 const A=af285At(f.lane,f.x0),B=af285At(f.lane,f.x1),s=Math.min(A.px,49),d=f.team==='ally'?1:-1;
 const i=Math.min(57,Math.floor(p*58)),q=p*58-i,a=M53_PULL[i],b=M53_PULL[i+1];
 const wx=a[0]+(b[0]-a[0])*q,wy=a[1]+(b[1]-a[1])*q;
 const n=af285Lite()?8:13,end=Math.min(.985,.065+p*.94),start=Math.max(0,end-.43);
 const X=(t,turn,z)=>{
  const depth=Math.cos(turn)*s*.045*z;
  return [A.x+(B.x-A.x)*t+d*wx*s*.17*(1-t)+.26*depth,A.y+(B.y-A.y)*t-s*(.46+wy*.35*(1-t)+Math.sin(t*Math.PI)*.24)+Math.sin(turn)*s*.055*z+.51*depth];
 };
 ctx.globalAlpha=.54+.30*Math.sin(Math.PI*p);
 for(let j=0;j<n;j++){
  const r=start+(end-start)*j/n,t=start+(end-start)*(j+1)/n;
  const v=r*19+p*3,k=t*19+p*3;
  const c=Math.cos((v+k)*.5);
  afM53Ribbon(X(r,v,-1),X(r,v,1),X(t,k,1),X(t,k,-1),c>0?'#d7fbff':'#67a7d4',c<-.2?'#715eab':'#7ecfea');
 }
 return ['thread',f.uid,f.t0,i];
}
function afM53Knot(v){
 afM53Knots.set(v,{t:elapsed,end:v._af264RootUntil});
}
function afM53Draw(){
 const rows=[];
 for(const v of units){
  if(!v||v.hp<=0||v._afBattleGhost||v._afp177CaptiveBy)continue;
  const f=afM53Lines.get(v);
  const p=f?(elapsed-f.t0)/f.life:-1;
  if(f&&p>=0&&p<1){ctx.save();try{rows.push(afM53Flight(f,p));}finally{ctx.restore();}}
  const e=afM53Knots.get(v);
  if(!e||v._af264RootUntil!==e.end||elapsed>=e.end)continue;
  const pos=af285Pos(v),s=pos.px,age=elapsed-e.t,n=af285Lite()?7:12;
  const X=(theta,j)=>{
   const r=s*(j?.43:.29),z=Math.sin(theta);
   return [pos.x+Math.cos(theta)*r,pos.y+.12*r*z+2+s*.036*j];
  };
  ctx.save();try{
   ctx.globalAlpha=Math.min(.93,(e.end-elapsed)*6.2);
   for(let j=0;j<n;j++){
    const a=age*.6+j*6.283/n,b=age*.6+(j+.63)*6.283/n;
    const t=Math.sin(a);
    afM53Ribbon(X(a,0),X(a,1),X(b,1),X(b,0),t>0?'#d8faff':'#8bc0e4',t>.4?'#9a98e6':'#555b9d');
   }
  }finally{ctx.restore();}
  rows.push(['knot',v.uid,e.t,e.end]);
 }
 return rows;
}
