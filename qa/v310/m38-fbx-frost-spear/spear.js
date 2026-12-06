const afM38Kind='afn_donuk_mizrakci',afM38Contacts=[];
window.__afM38Pose=function(u,now){
 if(u.heroType!==afM38Kind||u._afBattleGhost||u.hp<=0||u.stunUntil>now||af285Lite())return null;
 const a=u._af285A,b=u._af285B;
 if(!Number.isFinite(now+a+b)||b<=a||now<a||now>=b)return null;
 const p=(now-a)/(b-a),s=u._af285S;
 return s===AF285_WIND?p*17:s===AF285_CAST?17+p*14:s===AF285_REC?31+p*10:null;
};
function afM38Record(u,t,lane){
 afM38Contacts.push({id:t.uid,x:t.x,lane,team:u.team,t:elapsed});
 if(afM38Contacts.length>18)afM38Contacts.shift();
}
function afM38Polygon(color,points){ctx.fillStyle=color;ctx.beginPath();points.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();}
function afM38Draw(){
 if(!afM38Contacts.length)return;
 for(let j=afM38Contacts.length-1;j>=0;j--){
  const f=afM38Contacts[j],age=elapsed-f.t;
  if(age<-.001||age>=.31){afM38Contacts.splice(j,1);continue;}
  const q=Math.max(0,age/.31),z=af285At(f.lane,f.x),s=Math.min(z.px,49),x=z.x,y=z.y-s*.56,d=f.team==='ally'?1:-1,lite=af285Lite();
  const n=lite?3:6,fade=(1-q)*(1-q),flare=ctx.createRadialGradient(x,y,0,x,y,s*.39);
  flare.addColorStop(0,'rgba(231,255,244,.98)');flare.addColorStop(.39,'rgba(100,235,203,.73)');flare.addColorStop(1,'rgba(49,154,166,0)');
  ctx.save();
  try{
   ctx.globalAlpha=fade;ctx.fillStyle=flare;ctx.beginPath();ctx.ellipse(x,y,s*.43,s*.28,d*.06,0,6.2832);ctx.fill();
   for(let i=0;i<n;i++){
    const t=i*2.399+.16,dx=Math.cos(t),dy=Math.sin(t),lift=Math.sin(Math.PI*q),a=x+d*(dx*s*(.042+.24*q)+q*s*.16),b=y+dy*s*(.033+.29*q)-lift*s*.06;
    const w=s*(.043+(i%3)*.019)*Math.sqrt(1-q),front=[a+d*(1.5+dx*.24)*w,b+dy*w],back=[a-d*w,b-dy*w*.28],up=[a+.06*d*w,b-w*.70],down=[a+.02*d*w,b+w*.43];
    ctx.globalAlpha=(1-q)*.91;
    afM38Polygon(i%3?'#ccfff0':'#f0fffa',[front,up,back]);
    afM38Polygon(i%3?'#499798':'#78cabb',[front,down,back]);
   }
  }finally{ctx.restore();}
 }
}
