const afM50Kind='afn_buz_zurnacisi';
let afM50Tempo=new WeakMap(),afM50Slow=new WeakMap();
let afM50Flights=new WeakMap();
function afM50WaveMark(v,old,slow){
 const until=slow?v.slowUntil:v._af267TempoUntil;
 if(!(until>old&&until>elapsed))return;
 (slow?afM50Slow:afM50Tempo).set(v,{until,at:elapsed,span:until-elapsed});
}
function afM50Poly(A,B,C,color){
 ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(...A);ctx.lineTo(...B);ctx.lineTo(...C);ctx.closePath();ctx.fill();
}
function afM50Ice(x,y,w,h,fold){
 const A=[x-w,y],B=[x+w,y],P=[x+w*fold,y-h*.22],T=[x-w*.12,y-h],Q=[x,y+h*.72];
 afM50Poly(A,T,P,'#c8fbff');afM50Poly(T,B,P,'#6cb8ef');afM50Poly(B,Q,P,'#346aa5');afM50Poly(Q,A,P,'#8bd2f4');
}
function afM50Wave(f,p){
 const A=af285At(f.lane,f.x0),B=af285At(f.lane,f.x1),s=Math.min(48,A.px),d=f.team==='ally'?1:-1;
 const low=af285Lite(),n=low?3:6;
 const rows=M50_BREATH, t=Math.min(rows.length-1,Math.floor(p*(rows.length-1))),b=rows[t];
 const o=(q,j)=>[A.x+d*s*b[0]*.19+(B.x-A.x)*q,(A.y+(B.y-A.y)*q)-s*(.46+.20*Math.sin(q*Math.PI)+b[1]*.28)+s*.12*j];
 const phase=t*.16+p*3.8;
 for(let j=n-1;j>=0;j--){
  const w=j/(n-1),q=Math.max(0,p-w*.46);if(j&&q<=0)continue;
  const [x,y]=o(q,0),r=s*(.20-.10*w),run=s*(.08+.05*(1-w)),turn=phase+w*1.24;
  // A moving crescent swept through depth; local z is resolved into light and screen x.
  const V=(ang,k)=>{const y0=Math.sin(ang)*r*k,z=Math.cos(ang)*r*k;
    return [x-d*run*(.3+.7*k)+d*z*.67,y+y0-z*.19];};
  const N=low?4:8;
  ctx.globalAlpha=Math.max(0,1-Math.max(0,p-.79)*4.1)*(.19+.52*(1-w));
  for(let k=0;k<N;k++){
   const a=-1.35+k*2.72/N+turn,c=a+2.72/N;
   const shade=Math.cos((a+c)*.5);
   const [A,B,C,D]=[V(a,.50),V(a,1),V(c,1),V(c,.50)];
   afM50Poly(A,B,C,shade>0?'#99e8ff':'#3f8ed4');afM50Poly(A,C,D,shade>.3?'#d5fcff':'#7dd0ef');
  }
  if(j===0){ctx.globalAlpha=Math.max(0,1-p*.76);afM50Ice(x+d*run*.35,y,s*.06,s*.12,Math.cos(turn)*.65);}
 }
 return ['wind',f.uid,f.t0,t];
}
function afM50Draw(){
 const out=[];
 for(const v of units){
  if(!v||v.hp<=0||v._afBattleGhost)continue;
  const f=afM50Flights.get(v),age=f?elapsed-f.t0:-1;
  if(f&&age>=0&&age<f.life){
   ctx.save();try{out.push(afM50Wave(f,age/f.life));}finally{ctx.restore();}
  }
  const boost=afM50Tempo.get(v),slow=afM50Slow.get(v);
  const go=boost&&v._af267TempoUntil===boost.until&&v._af267Tempo===.78&&elapsed<boost.until;
  const fr=slow&&v.slowUntil>=slow.until&&elapsed<slow.until;
  if(!go&&!fr)continue;
  const P=af285Pos(v),s=Math.min(49,P.px);
  ctx.save();try{
   if(go){
    const age=elapsed-boost.at,k=1-(age*2.6)%1;
    ctx.globalAlpha=Math.min(.90,(boost.until-elapsed)*5)*(.60+.4*k);
    // A compact pair of beats, not a shield halo.
    for(let j of [-1,1]){
     const x=P.x+j*s*.22,y=P.y+s*.075,k0=s*.09,h=s*(.095+.055*k);
     afM50Poly([x-k0,y],[x,y-h],[x+k0,y],'#ffe79b');
     afM50Poly([x-k0,y],[x,y-h],[x,y+h*.12],'#a48c49');
    }
    out.push(['tempo',v.uid,boost.until,boost.span]);
   }
   if(fr){
    const age=elapsed-slow.at,m=Math.min(1,age*5);
    ctx.globalAlpha=Math.min(.94,(slow.until-elapsed)*4.8);
    for(let j=-1;j<=1;j++)afM50Ice(P.x+j*s*.18,P.y+2+Math.abs(j)*1,s*.072,s*(.078+.036*m),j*.34);
    out.push(['slow',v.uid,slow.until,slow.span]);
   }
  }finally{ctx.restore();}
 }
 return out;
}
