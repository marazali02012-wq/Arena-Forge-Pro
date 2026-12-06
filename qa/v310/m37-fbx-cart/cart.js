const afM37Kind='afn_el_arabali_topcu',afM37Impact=new WeakMap();
window.__afM37Pose=function(u,now){
 if(u.heroType!==afM37Kind||u._afBattleGhost||u.hp<=0||u.stunUntil>now||u._af285S!==AF285_CAST||af285Lite())return null;
 const a=u._af285A,b=u._af285B;
 if(!Number.isFinite(now+a+b)||b<=a||now<a||now>=b)return null;
 return Math.min(21,(now-a)/(b-a)*26.6);
};
function afM37Poly(t,p){ctx.fillStyle=t;ctx.beginPath();p.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();}
function afM37Draw(f,p){
 const v=afM37Impact.get(f);if(!v)return false;
 const to=af285At(f.lane,f.x0),a=af285At(f.lane,Math.max(0,f.x0-.093)),b=af285At(f.lane,Math.min(1,f.x0+.093));
 const {x,y}=to,s=Math.min(49,to.px),r=(b.x-a.x)*.5,fade=(1-p)*(1-p),jump=Math.sin(Math.PI*p),lo=af285Lite();
 const G=ctx.createRadialGradient(x,y,0,x,y,Math.max(3,r));
 G.addColorStop(0,'rgba(255,209,124,.94)');G.addColorStop(.32,'rgba(171,111,63,.75)');G.addColorStop(.70,'rgba(107,76,57,.53)');G.addColorStop(1,'rgba(87,61,49,0)');
 ctx.globalAlpha=fade*(v.n?1:.77);ctx.fillStyle=G;ctx.beginPath();ctx.ellipse(x,y,Math.max(3,r*(.40+.60*Math.min(1,p*4.9))),s*(.092+.085*p),0,0,6.2832);ctx.fill();
 const billow=(1-p)*Math.min(1,4.8*p+.36);
 for(let j=0;j<(lo?3:5);j++){
  const side=j-(lo?1:2), progress=(.17+p*.59),xx=x+side*r*progress*.27,yy=y-s*(.10+(j%3)*.046+p*.30),rr=s*(.077+p*.13);
  const dusty=ctx.createRadialGradient(xx-rr*.20,yy-rr*.24,0,xx,yy,rr*1.26);
  dusty.addColorStop(0,j%2?'rgba(255,195,120,.83)':'rgba(197,145,98,.78)');
  dusty.addColorStop(.51,'rgba(149,108,79,.67)');dusty.addColorStop(1,'rgba(116,82,60,0)');
  ctx.globalAlpha=billow*.85;ctx.fillStyle=dusty;ctx.beginPath();ctx.ellipse(xx,yy,rr*1.23,rr*.91,0,0,6.2832);ctx.fill();
 }
 for(let j=0;j<(lo?4:8);j++){
  const z=j*2.399,dx=Math.cos(z),dz=Math.sin(z),k=(j%4+.7)/4;
  const X=x+dx*r*(.08+.67*p)*k,Y=y+dz*s*.11*p-s*jump*(.22+.36*k),p1=s*(.044+.046*k)*(1-p),p2=s*(.07+.06*k)*(1-p);
  ctx.globalAlpha=(1-p)*.94;
  afM37Poly('#554743',[[X-p1,Y+p2*.60],[X,Y-p2],[X+p2,Y+p1],[X+p1*.22,Y+p2*.64]]);
  afM37Poly('#ab8868',[[X,Y-p2],[X+p2,Y+p1],[X+.13*p2,Y+.13*p1]]);
  afM37Poly(j%3===0?'#f1be77':'#77685c',[[X,Y-p2],[X+.13*p2,Y+.13*p1],[X-p1,Y+p2*.60]]);
 }
 return true;
}
