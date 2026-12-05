const afM23Kind='afn_kehribar_sovalye',afM23Marks=new WeakMap(),afM23Hit=new WeakMap(),afM23Sheet=new WeakSet();
function afM23Pose(u,now){
  if(u.heroType!==afM23Kind||!(u.hp>0)||u._afBattleGhost||u.stunUntil>now||af285Lite())return;
  const t=afM23Hit.get(u),age=t?now-t.at:99;
  if(age>=0&&age<.31)return {k:t.cut?'Sword_Attack':'Melee_Block_Hit',q:(t.cut?7:3)+(t.cut?25:29)*age/.31,cut:t.cut&&age>=.078&&age<.21};
  const P=af285PoseOf(u);
  if(P&&u._af285C){const q=P.s===AF285_WIND?13*P.p:P.s===AF285_CAST?13+8*P.p:21+11*P.p;return {k:'Dodge_Forward',q:Math.min(32,q)};}
}
window.__afM23Pose=afM23Pose;
function afM23Amber(f,p){
 const m=afM23Marks.get(f);
 if(!m||af285Lite())return false;
 const u=m.u,t=m.t;
 if(!u||!t||!units.includes(u))return true;
 const v=af285At(f.lane,f.x0),s=Math.min(v.px,65),d=f.team==='ally'?1:-1;
 const env=Math.min(1,.58+8*p)*(1-p),x=v.x+d*s*(m.open?.34:.43),y=v.y-s*.42;
 const z=(m.open?.65:1.15)-1.20*p;
 const w=s*(m.open?.30:.37),h=s*(m.open?.46:.52),c=Math.cos(z),n=Math.sin(z);
 const poly=[[-.45,-.45],[0,-.56],[.45,-.45],[.38,.15],[0,.52],[-.38,.15]];
 const verts=[];
 for(const z0 of [-.13,.13])for(const [a,b] of poly){
  const zz=z0*c-a*n,xx=a*c+z0*n,k=1/(1-zz*.35);
  verts.push([x+d*xx*w*k,y+(b+.22*zz)*h*k,zz]);
 }
 const faces=[];
 const add=(idx,col)=>{const v=idx.map(j=>verts[j]);faces.push([v.reduce((a,b)=>a+b[2],0)/v.length,v,col]);};
 add([0,1,2,3,4,5],'#75421f');
 add([6,7,8,9,10,11],'#b7772b');
 for(let i=0;i<6;i++){const j=(i+1)%6;add([i,j,6+j,6+i],['#eeb454','#ffd796','#9b5724','#75401b','#a8662c','#dc9844'][i]);}
 const top=verts.slice(6);
 const mid=[x+d*w*.072,y-h*.02,0];
 for(let i=0;i<6;i++){const v=[top[i],top[(i+1)%6],mid];faces.push([.19+top[i][2]*.10,v,['#fff0a1','#f6c977','#b96b22','#8a501d','#a76529','#e7a742'][i]]);}
 const trace=(list,ink)=>{ctx.beginPath();ctx.moveTo(...list[0].slice(0,2));for(let i=1;i<list.length;i++)ctx.lineTo(...list[i].slice(0,2));ctx.closePath();ctx.fillStyle=ink;ctx.fill();};
 ctx.save();try{
  ctx.globalAlpha*=env*(m.open?.72:.89);
  for(const [,face,ink] of faces.sort((a,b)=>a[0]-b[0]))trace(face,ink);
  if(m.cut&&p<.76){
   const target=af285At(f.lane,m.x),sx=x+d*w*.28,ex=target.x+d*s*.04,yy=y+s*.13;
   const k=.25+.75*p,tx=sx+(ex-sx)*k,ty=yy-s*.12*p;
   if(Math.abs(tx-sx)>6){ctx.globalAlpha*=.87;trace([[sx,yy],[tx,ty],[tx-d*s*.14,ty+s*.13],[sx+d*s*.10,yy+s*.05]],'#ffe2ac');}
  }
 }finally{ctx.restore();}
 return true;
}
