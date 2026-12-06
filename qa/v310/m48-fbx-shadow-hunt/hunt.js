const afM48Kind='af37_golge_avcisi',afM48Slash=new WeakMap(),afM48Queue=new WeakMap();
function afM48Pose(u,P){
 if(!P||u.hp<=0||u.stunUntil>elapsed||u._afBattleGhost||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:21*P.p};
 if(P.s===AF285_CAST)return {q:21+17*P.p};
 if(P.s===AF285_REC)return {q:38+22*P.p};
 return null;
}
function afM48Heal(m,u,n){
 const k=af378Heals.length,h=af327HealUnit(u,n,u);
 if(af378Heals.length>k)afM48Queue.set(af378Heals[af378Heals.length-1],m);
 else m.gain=h;
}
function afM48Commit(q,h){
 const m=afM48Queue.get(q);
 if(m){m.gain=h;afM48Queue.delete(q);}
}
function afM48Facet(a,b,c,color){
 ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);ctx.lineTo(...c);ctx.closePath();ctx.fill();
}
function afM48Draw(f,p){
 const m=afM48Slash.get(f);
 if(!m)return false; // remote traces use the original safe renderer
 const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),s=a.px,dir=f.team==='ally'?1:-1,fade=1-p;
 const lo=af285Lite(),n=lo?5:9,dx=b.x-a.x;
 // Two faces of a curved spatial mantle, with a lifted central ridge.
 const g=ctx.createLinearGradient(a.x,a.y-s*.2,b.x,b.y-s*.82);g.addColorStop(0,'#36224d');g.addColorStop(.44,'#513481');g.addColorStop(1,'#a97adb');
 const l=ctx.createLinearGradient(a.x,a.y-s*.2,b.x,b.y-s*.82);l.addColorStop(0,'#584179');l.addColorStop(.53,'#9571ba');l.addColorStop(1,'#ead0ff');
 const d3=(q,j)=>{
  const bend=Math.sin(Math.PI*q),depth=(j===1?.11:0)*bend;
  const width=(.025+.095*bend)*(j===2?1:j===0?-1:0);
  return [a.x+dx*q+dir*s*depth*.24,a.y+(b.y-a.y)*q-s*(.25+.50*q+depth+width)-p*s*.08];
 };
 ctx.globalAlpha=.95*fade;
 for(let j=0;j<n;j++){
  const x=j/n,y=(j+1)/n,U=[d3(x,0),d3(x,1),d3(x,2)],V=[d3(y,0),d3(y,1),d3(y,2)];
  ctx.globalAlpha=fade*((x+.14)**.75)*.94;
  afM48Facet(U[0],U[1],V[1],g);afM48Facet(U[0],V[1],V[0],g);
  afM48Facet(U[1],U[2],V[2],l);afM48Facet(U[1],V[2],V[1],l);
 }
 if(m.d>0){
  const pos=af285At(f.lane,m.x),x=pos.x-dir*s*.18,y=pos.y-s*.62,h=s*(.32+.12*p);
  ctx.globalAlpha=Math.min(1,fade*1.5);
  afM48Facet([x-dir*h*.59,y+h*.42],[x+dir*h*.44,y-h*.65],[x+dir*h*.19,y+h*.16],m.exec?'#ff527d':'#bd93ff');
  afM48Facet([x-dir*h*.59,y+h*.42],[x+dir*h*.44,y-h*.65],[x+dir*h*.06,y-h*.17],m.exec?'#ffddd2':'#f0e3ff');
 }
 if(m.gain>.001){
  const pos=af285At(f.lane,m.x),q=Math.min(1,p*1.22),x=pos.x+(b.x-pos.x)*q,y=pos.y+(b.y-pos.y)*q-s*(.47+.37*Math.sin(Math.PI*q)),w=s*(.08+.016*Math.sin(q*8)),h=w*1.48;
  const L=[x-w,y],R=[x+w,y],A=[x,y-h],B=[x,y+h],C=[x+w*.20,y-h*.12];
  ctx.globalAlpha=Math.min(1,(1-q)*3+.05);
  afM48Facet(A,L,C,'#ffb0a8');afM48Facet(A,C,R,'#ef466a');afM48Facet(L,B,C,'#9d2052');afM48Facet(C,B,R,'#641b44');
 }
 return ['hunt',m.d,m.gain,m.exec,m.uid,f.id,m.x];
}
