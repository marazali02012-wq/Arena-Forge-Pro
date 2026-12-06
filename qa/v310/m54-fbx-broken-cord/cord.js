const afM54Kind='afn_kirik_kuklaci';
let afM54Shots=new WeakMap();

function afM54Begin(u,c,life){
 afM54Shots.set(u,{uid:u.uid,team:u.team,lane:u.lane,x0:u.x,x1:c.x,t0:elapsed,life});
}
function afM54Braid(A,B,q,alpha,lo,tension){
 const n=lo?8:16,dx=B[0]-A[0],dy=B[1]-A[1],h=Math.hypot(dx,dy)||1,px=-dy/h,py=dx/h;
 const V=(v,a,r)=>{
  const bend=Math.sin(Math.PI*v),z=Math.cos(a)*r,w=Math.sin(a)*r;
  return [A[0]+dx*v+bend*px*6*(1-tension)+px*z, A[1]+dy*v+bend*py*6*(1-tension)+py*z+w*.29];
 };
 for(let band=0;band<2;band++)for(let j=0;j<n;j++){
  const l=j/n,p=(j+1)/n,a=l*26-q*5+band*Math.PI,b=p*26-q*5+band*Math.PI,r=2.12+Math.sin(l*Math.PI)*1.13;
  const P=[V(l,a+.55,r),V(l,a-.55,r),V(p,b-.55,r),V(p,b+.55,r)];
  const light=(Math.cos((a+b)*.5)+1)*.5;
  ctx.globalAlpha=alpha*(.48+light*.48);
  ctx.fillStyle=light>.48?(band?'#dbc6ea':'#cba4df'):(band?'#746083':'#81568c');
  ctx.beginPath();ctx.moveTo(...P[0]);for(let k=1;k<4;k++)ctx.lineTo(...P[k]);ctx.closePath();ctx.fill();
 }
}
function afM54Read(q){
 const x=Math.max(0,Math.min(57,q*57)),i=Math.min(56,Math.floor(x)),k=x-i;
 const a=M54_TUG[i],b=M54_TUG[i+1];
 return [a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,i];
}
function afM54Fly(){
 const out=[];
 for(const k of AF285_PULLS){if(k.u?.heroType===afM54Kind){const row=afM54Cord(k);if(Array.isArray(row))out.push(row);}}
 for(const u of units){
  const f=afM54Shots.get(u);if(!f||u.hp<=0||u._afBattleGhost)continue;
  const p=(elapsed-f.t0)/f.life;if(p<0||p>=1)continue;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),d=f.team==='ally'?1:-1,s=a.px;
  const [wx,wy,i]=afM54Read(p),A=[a.x+d*s*(.12+wx*.22),a.y-s*(.53+wy*.23)],B=[b.x,b.y-b.px*.57];
  const end=.20+.76*p,from=Math.max(0,end-.52);
  const at=t=>[A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t-s*.13*Math.sin(Math.PI*t)];
  ctx.save();try{afM54Braid(at(from),at(end),p,.67,af285Lite(),.50);}finally{ctx.restore();}
  out.push(['cast',u.uid,f.t0,i,f.lane]);
 }
 return out;
}
function afM54Cord(k){
 const {u,t,fx:f}=k;
 if(!u||!t||u.hp<=0||t.hp<=0||u.lane!==f.lane||t.lane!==f.lane||t._af285DragEnd!==k.end)return true;
 const a=af285Pos(u),b=af285Pos(t),q=Math.max(0,Math.min(1,(elapsed-k.start)/(k.end-k.start))),[x,y,i]=afM54Read(q);
 const A=[a.x+af285Dir(u)*a.px*(.19+x*.22),a.y-a.px*(.60+y*.27)],B=[b.x,b.y-b.px*.61];
 ctx.save();try{
  afM54Braid(A,B,q,Math.min(1,.78+q*.18),af285Lite(),.62+q*.32);
  ctx.globalAlpha=.76;
  const s=Math.max(2,b.px*.078);
  afM53Ribbon([B[0]-s,B[1]],[B[0],B[1]-s*1.3],[B[0]+s,B[1]],[B[0],B[1]+s],'#e5ceb5','#9a6c98');
 }finally{ctx.restore();}
 return ['pull',t.uid,u.uid,k.start,k.end,t.x,i,f.lane];
}
