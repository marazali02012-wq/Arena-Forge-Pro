const afM47Kind='af37_orman_ruhu';
let afM47Hot=new WeakMap(),afM47Green=new WeakMap(),afM47Slow=new WeakMap();
const afM47Queued=new WeakMap();
function afM47Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:34*P.p};
 if(P.s===AF285_CAST)return {q:34+13*P.p};
 if(P.s===AF285_REC)return {q:47+36*P.p};
 return null;
}
function afM47Gain(t,h,first){
 if(!(h>.01))return;
 const f=afM47Green.get(t);
 afM47Green.set(t,{t:elapsed,hit:first?elapsed:f?.hit??-99});
}
function afM47Heal(t,n,by,first){
 const start=af378Heals.length,h=af327HealUnit(t,n,by);
 if(af378Heals.length>start)afM47Queued.set(af378Heals[af378Heals.length-1],first);
 else afM47Gain(t,h,first);
}
function afM47Commit(q,h){if(afM47Queued.has(q)){afM47Gain(q[0],h,afM47Queued.get(q));afM47Queued.delete(q);}}
// Folded leaf in authoring coordinates: x width, y height, z raised central vein.
const afM47LeafMesh=[
 [0,0,0],[-.73,-.28,.05],[0,-.29,.53],[.69,-.28,.02],
 [-.95,-.50,-.08],[0,-.51,.73],[.94,-.49,.03],
 [-.64,-.72,-.13],[0,-.72,.56],[.71,-.73,-.09],
 [-.25,-.88,.02],[0,-.89,.34],[.28,-.87,-.10],[0,-1,.10]
];
const afM47Faces=[[0,1,2],[0,2,3],[1,4,2],[4,5,2],[2,5,6],[2,6,3],
 [4,7,5],[7,8,5],[5,8,9],[5,9,6],[7,10,8],[10,11,8],[8,11,12],[8,12,9],[10,13,11],[11,13,12]];
const afM47LeafCache=new Map();
function afM47Texture(turn,ochre){
 const k=turn+(ochre?8:0);
 if(afM47LeafCache.has(k))return afM47LeafCache.get(k);
 const canvas=document.createElement('canvas');canvas.width=64;canvas.height=64;
 const g=canvas.getContext('2d'),yaw=(turn-3.5)*.22,co=Math.cos(yaw),si=Math.sin(yaw);
 const Q=afM47LeafMesh.map(([x,y,z])=>[x*co+z*si,y,z*co-x*si]);
 const draw=([x,y,z])=>[32+x*22,59+y*46-z*4];
 for(const T of afM47Faces.slice().sort((a,b)=>a.reduce((s,i)=>s+Q[i][2],0)-b.reduce((s,i)=>s+Q[i][2],0))){
  const [a,b,c]=T.map(i=>Q[i]),v=b.map((n,i)=>n-a[i]),w=c.map((n,i)=>n-a[i]);
  const x=v[1]*w[2]-v[2]*w[1],y=v[2]*w[0]-v[0]*w[2],z=v[0]*w[1]-v[1]*w[0];
  const dot=(x*-.50+y*-.33+z*.81)/(Math.hypot(x,y,z)||1),t=.65+Math.max(-.2,Math.min(.35,dot*.55));
  const C=ochre?[172,133,45]:[144,213,69];
  const pt=T.map(i=>draw(Q[i]));g.fillStyle=g.strokeStyle='rgb('+C.map(n=>Math.round(n*t)).join(',')+')';g.lineWidth=.46;
  g.beginPath();g.moveTo(...pt[0]);g.lineTo(...pt[1]);g.lineTo(...pt[2]);g.closePath();g.fill();g.stroke();
 }
 g.strokeStyle=ochre?'#eacc78':'#e8ff95';g.lineWidth=1.15;g.beginPath();
 [0,2,5,8,11,13].forEach((n,i)=>i?g.lineTo(...draw(Q[n])):g.moveTo(...draw(Q[n])));g.stroke();
 afM47LeafCache.set(k,canvas);return canvas;
}
function afM47Leaf(x,y,a,L,W,shade){
 const turn=Math.min(7,Math.max(0,Math.round(3.5+Math.sin(a)*3.5)));
 ctx.save();ctx.translate(x,y);ctx.rotate(a);
 ctx.drawImage(afM47Texture(turn,shade),-W*64/44,-L*59/46,W*64/22,L*64/46);
 ctx.restore();
}
function afM47Draw(){
 const rows=[];
 for(const v of units){
  if(!v||v.hp<=0||v._afBattleGhost||v._afp177CaptiveBy||afp179IsBuried(v))continue;
  const f=afM47Green.get(v),r=afM47Slow.get(v);
  const heal=f&&elapsed-f.t<.27,slow=r&&r.until>elapsed&&v.slowUntil>elapsed;
  if(!heal&&!slow)continue;
  const p=af285Pos(v),s=Math.min(48,p.px),lo=af285Lite(),n=lo?3:6;
  ctx.save();try{
   if(heal){
    const big=elapsed-f.hit<.36, w=1-Math.max(0,elapsed-f.t)/.27;
    for(let j=0;j<n;j++){
     const a=j*Math.PI*2/n, phase=elapsed*3+j*.27,k=(Math.sin(phase)+1)/2;
     const x=p.x+Math.cos(a+phase*.26)*s*(big?.33:.24),y=p.y+s*.05*Math.sin(a)-s*(big?.23:.12)*k;
     ctx.globalAlpha=w*(.66+k*.27);
     afM47Leaf(x,y,Math.cos(a)*.77,s*(big?.27:.18)*(1+.23*k),s*(big?.105:.067),Math.sin(a)<0);
    }
    rows.push(['heal',v.uid,f.t,f.hit]);
   }
   if(slow){
    const q=1-Math.max(0,r.until-elapsed)/r.dur;
    ctx.globalAlpha=Math.min(.95,(1-q)*3+.03,.62+q*3);
    for(let j=0;j<n-1;j++){
     const t=j/(n-2),x=p.x+(t-.5)*s*.73,y=p.y+2+s*.057*Math.sin(t*Math.PI),sign=t>.5?1:-1;
     const L=s*(.19+.08*Math.sin(j*2.07)),W=L*.30;
     ctx.strokeStyle='#564225';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(x,y);ctx.quadraticCurveTo(x+sign*W,y-L*.2,x+sign*W*1.5,y-L*.58);ctx.stroke();
     afM47Leaf(x+sign*W*1.5,y-L*.46,sign*(.76+j*.075),L,W,true);
    }
    rows.push(['slow',v.uid,r.until,r.dur]);
   }
  }finally{ctx.restore();}
 }
 return rows;
}
