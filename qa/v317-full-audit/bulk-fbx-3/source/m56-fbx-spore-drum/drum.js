const afM56Kind='afn_mantar_davulcusu';
let afM56Hands=new WeakMap(),afM56Spore=new WeakMap();
function afM56Begin(u,wind,cast){
 afM56Hands.set(u,{lane:u.lane,t:elapsed,wind,cast});
}
function afM56Touch(t,prev){
 if(t._af267Tempo!==.73||!(t._af267TempoUntil>prev&&t._af267TempoUntil>elapsed))return;
 afM56Spore.set(t,{t:elapsed,end:t._af267TempoUntil});
}
const afM56Clamp=x=>Math.max(0,Math.min(1,x));
function afM56Poly(coords,col){
 ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(...coords[0]);for(let i=1;i<coords.length;i++)ctx.lineTo(...coords[i]);ctx.closePath();ctx.fill();
}
function afM56Read(p){
 const ix=afM56Clamp(p)*(M56_WORK.length-1),i=Math.min(M56_WORK.length-2,Math.floor(ix)),q=ix-i;
 return [...M56_WORK[i].map((n,j)=>n+q*(M56_WORK[i+1][j]-n)),i];
}
// A small felt-tipped mallet is projected from six 3D facets. It is a visual drum prop only.
function afM56Mallet(x,y,size,dir,twist){
 const a=-Math.PI*.23+twist*.65,c=Math.cos(a),s=Math.sin(a);
 const P=(u,v,z)=>[x+dir*size*(u*c-v*s)+size*z*.32,y+size*(u*s+v*c)-size*z*.55];
 afM56Poly([P(-.25,-.05,0),P(.25,-.05,0),P(.29,.055,0),P(-.25,.07,0)],'#49324d');
 afM56Poly([P(-.23,-.05,0),P(.26,-.05,0),P(.26,-.05,.07),P(-.23,-.05,.07)],'#a87099');
 const a5=[ [.23,-.11],[.42,-.12],[.50,-.035],[.48,.075],[.37,.12],[.23,.065] ];
 const top=a5.map(([u,v])=>P(u,v,.14)),base=a5.map(([u,v])=>P(u,v,-.03));
 for(let i=0;i<top.length;i++){const j=(i+1)%top.length;afM56Poly([base[i],base[j],top[j],top[i]],i%2?'#965856':'#614155');}
 afM56Poly(top,'#f6b483');afM56Poly([P(.30,-.075,.144),P(.43,-.068,.144),P(.455,.018,.144),P(.332,.062,.144)],'#fff2b5');
}
// Pleated fungal fan, with slopes and underside evaluated at the ally's foot position.
function afM56Fan(x,y,s,flip,skew,small){
 const M=(u,v,z)=>[x+flip*s*(u+.28*v+z*skew),y+s*(.34*v-z)];
 const count=small?5:8,C=M(0,0,0),T=M(0,0,.69);
 const ring=(i,r,z)=>{const a=i*Math.PI*2/count;return M(Math.cos(a)*r,Math.sin(a)*r*.80,z);};
 const pal=['#8eefdc','#a7ffe9','#68dec6','#4fbeb1','#368782','#5ab0aa','#6cdbbd','#b2ffe5'];
 afM56Poly([C,M(-.073,-.1,.06),M(-.080,0,.38),M(.087,0,.38),M(.078,.12,.055)],'#c2e3c7');
 const sectors=Array.from({length:count},(_,i)=>i).sort((a,b)=>Math.sin((a+.5)*2*Math.PI/count)-Math.sin((b+.5)*2*Math.PI/count));
 for(const i of sectors){
  const j=i+1, A=ring(i,.51,.34),B=ring(j,.51,.34),D=ring(j,.42,.24),E=ring(i,.42,.24);
  afM56Poly([A,B,D,E],i%2?'#153b58':'#225d68');
  afM56Poly([A,B,T],pal[i]);
 }
 afM56Poly([M(-.10,-.05,.62),M(.02,-.08,.701),M(.16,.04,.56),M(.045,.08,.60)],'#dbfff2');
}
function afM56Draw(){
 const out=[];
 for(const u of units){
  if(out.length>=12)break;
  if(u.hp<=0||u._afBattleGhost||u._afp177CaptiveBy)continue;
  const w=afM56Hands.get(u),b=afM56Spore.get(u);
  const swing=w&&w.lane===u.lane&&(u._af285S===AF285_WIND||u._af285S===AF285_CAST);
  const boosted=b&&elapsed<b.end&&u._af267Tempo===.73&&u._af267TempoUntil>=b.end;
  if((!swing&&!boosted)||u.isBarrier)continue;
  const p=af285Pos(u);
  if(swing){
   const phase=u._af285S===AF285_WIND ? .58*afM56Clamp((elapsed-u._af285A)/w.wind) : .58+.42*afM56Clamp((elapsed-u._af285A)/w.cast);
   const [dy,dz,tw,fr]=afM56Read(phase),dir=af285Dir(u),x=p.x+dir*p.px*(.16+dy*.20),y=p.y-p.px*(.47+.40*dz);
   ctx.save();try{ctx.globalAlpha=.91;afM56Mallet(x,y,p.px*.64,dir,tw);}finally{ctx.restore();}
   out.push(['beat',u.uid,u.lane,fr,x,y]);
  }
  if(boosted){
   const age=elapsed-b.t,k=afM56Clamp(age/.26),fade=afM56Clamp((b.end-elapsed)/.21);
   const s=p.px*(.35+.23*Math.sin(k*Math.PI))*(.92+.08*Math.cos(age*15)),lite=af285Lite();
   ctx.save();
   try{
    ctx.globalAlpha=fade*(.84+.14*Math.sin(k*Math.PI));
    afM56Fan(p.x-p.px*.35,p.y-p.px*.055,s,-1,.13,lite);
    if(!lite||k<1)afM56Fan(p.x+p.px*.33,p.y-p.px*.023,s*.86,1,-.15,lite);
   }finally{ctx.restore();}
   out.push(['spore',u.uid,u.lane,u.x,b.t,b.end]);
  }
 }
 return out;
}
