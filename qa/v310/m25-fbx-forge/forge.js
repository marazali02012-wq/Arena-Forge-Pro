const afM25Kind='afn_ocak_dovucusu',afM25Fx=new WeakMap(),afM25Impacts=new WeakMap();
window.__afM25Pose=function(u,now,age,rec,realWind){
 if(u.heroType!==afM25Kind||!(u.hp>0)||u._afBattleGhost||u.stunUntil>now||af285Lite())return null;
 const p=af285PoseOf(u);
 if(p){
  const hit=afM25Impacts.get(u)===u._af285C;
  if(p.s===AF285_WIND)return {k:'forge',q:21*p.p,f:Math.min(2,Math.floor(3*p.p))};
  if(p.s===AF285_CAST)return !hit?{k:'forge',q:21+4*p.p,f:2}:{k:'forge',q:27+7*p.p,f:3+Math.min(2,Math.floor(3*p.p))};
  return {k:'forge',q:29+75*p.p,f:p.p<.27?5:p.p<.72?6:7};
 }
 if(age>=0&&age<rec)return {k:'jab',q:15+22*Math.min(1,age/rec)};
 if(realWind){const p=(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt);return {k:'jab',q:13*Math.max(0,Math.min(1,p))};}
 return null;
};
function afM25Draw(f,p){
 const m=afM25Fx.get(f);if(!m||af285Lite())return false;
 const dir=f.team==='ally'?1:-1;
 const face=(ink,v)=>{ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(...v[0]);for(let j=1;j<v.length;j++)ctx.lineTo(...v[j]);ctx.closePath();ctx.fill();};
 function cluster(pos,seed,foe){
  const unit=Math.min(62,pos.px),a=(1-p)**1.2;
  const xf=(x,y,z)=>{const d=1+z*.12;return [pos.x+dir*x*unit*d,pos.y+(z*.24-y)*unit*d];};
  const originY=foe?.56:-.22;
  if(!foe){
   const at=xf(0,-.24,.10),rx=unit*.33,ry=unit*.092;const shade=ctx.createRadialGradient(at[0],at[1],0,at[0],at[1],rx);
   shade.addColorStop(0,'rgba(255,96,23,.76)');shade.addColorStop(1,'rgba(70,34,19,0)');
   ctx.save();ctx.translate(at[0],at[1]);ctx.scale(1,ry/rx);ctx.translate(-at[0],-at[1]);ctx.fillStyle=shade;ctx.fillRect(at[0]-rx,at[1]-rx,2*rx,2*rx);ctx.restore();
  }
  for(let i=0;i<(foe?5:3);i++){
   const spin=i*2.39+seed*.9+p*5.8,dist=(foe?.10:.11)+p*(foe?.40:.15),off=(foe?-.10:.03)+Math.cos(spin)*dist;
   const depth=Math.sin(spin)*dist*1.5, h=originY+(1-(1-p)**3)*(foe?.23:.34)-p*p*(foe?.36:.22)+.049*(i%3);
   const S=(foe?.081:.10)*(1-p*.55)*(1-i*.105),turn=spin*.90,c=Math.cos(turn),s=Math.sin(turn);
   const v=(x,y,z)=>xf(off+S*(x*c-z*s),h+S*(y+.20*x),depth+S*(x*s+z*c));
   const B=[v(-1,0,-.62),v(1,0,-.62),v(1,0,.62),v(-1,0,.62)];
   const T=[v(-.74,.73,-.36),v(.74,.73,-.36),v(.74,.73,.36),v(-.74,.73,.36)];
   const order=[0,1,2,3].sort((a,b)=>(B[a][1]+B[(a+1)%4][1])-(B[b][1]+B[(b+1)%4][1]));
   ctx.globalAlpha=Math.min(1,a*1.18);
   for(const j of order.slice(2)){const n=(j+1)%4;face((j%2?foe?'#d83c20':'#bb6127':foe?'#a42b1a':'#92532d'),[T[j],T[n],B[n],B[j]]);}
   const ink=ctx.createLinearGradient(T[0][0],T[0][1],T[2][0],T[2][1]);
   ink.addColorStop(0,foe?'#ff8b37':'#ffbd58');ink.addColorStop(.32,foe?'#ffd39c':'#fff1b4');ink.addColorStop(.66,foe?'#fa6b25':'#f0a13c');ink.addColorStop(1,foe?'#a63121':'#c86b27');
   face(ink,T);
   const tip=v(.42,.78,.08);
   ctx.fillStyle=foe?'#ffc667':'#fff2ad';ctx.fillRect(tip[0]-(foe?.36:.64),tip[1],(foe?.78:1.28),1);
  }
 }
 ctx.save();
 try{
  for(let i=0;i<m.buffs.length;i++){
   const t=m.buffs[i];if(t.hp>0&&t.lane===f.lane&&t._af285ForgeUntil>elapsed)cluster(af285At(t.lane,t.x),i+.5,false);
  }
  if(m.hit&&p<.6)cluster(af285At(f.lane,m.hitX),5,true);
 }finally{ctx.restore();}
 return [m.buffs.map(t=>t.uid),m.hit?m.hit.uid:0];
}
