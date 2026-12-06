const afM49Kind='afn_firtina_baglayici';
const afM49FX=new WeakMap(), afM49Opening=new WeakMap();
let afM49Roots=new WeakMap();
function afM49Cue(u,c,x0,x1,lane,index){
 const f=af285Emit('chain_hop',u,{x0,x1,lane,life:.42});
 const w={f,index,confirmed:false,d:0,root:false,at:-99};
 afM49FX.set(f,w);
 if(!index)afM49Opening.set(u,w);
 return w;
}
function afM49Motion(p,phase){
 const n=phase===AF285_WIND?49*p:phase===AF285_CAST?49+13*p:62+14*p;
 const i=Math.min(75,Math.floor(n)),a=M49_WRISTS[i],b=M49_WRISTS[i+1],w=n-i;
 return [a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w,a[2]+(b[2]-a[2])*w,n];
}
function afM49Poly(A,B,C,color){
 ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(...A);ctx.lineTo(...B);ctx.lineTo(...C);ctx.closePath();ctx.fill();
}
function afM49Crystal(x,y,w,h,z,glow){
 const A=[x-w,y],B=[x,y-h],C=[x+w,y],D=[x,y+h],P=[x+.43*w*z,y-.17*h];
 afM49Poly(A,B,P,glow?'#f4fdff':'#feeab5');afM49Poly(B,C,P,glow?'#9cf6ff':'#dcb763');
 afM49Poly(C,D,P,glow?'#3a90ee':'#68718c');afM49Poly(D,A,P,glow?'#155eaa':'#826141');
}
function afM49Charge(u,p){
 if(af285Lite()||u._afBattleGhost)return null;
 const pos=af285Pos(u),s=pos.px,dir=af285Dir(u),[reach,lift,spread,f]=afM49Motion(p,u._af285S|0);
 const cx=pos.x+dir*s*(.16+reach),cy=pos.y-pos.top*(.66+lift);
 ctx.save();try{
  ctx.globalAlpha=.52+p*.46;
  afM49Crystal(cx,cy,Math.max(2,s*(.054+spread*.065)),s*(.088+.028*p),Math.cos(f*.24),true);
 }finally{ctx.restore();}
 return [f,cx,cy];
}
function afM49Travel(f,p){
 const w=afM49FX.get(f);if(!w)return false;
 const A=af285At(f.lane,f.x0),B=af285At(f.lane,w.x??f.x1),s=A.px;
 if(!w.confirmed||!w.d&&!w.root){
  // Short preview arc never makes a false contact flash.
  const q=(elapsed-f.t0)/.17;
  if(q>=0&&q<1){
   const l=Math.max(.2,Math.min(.92,q*.87+.20));
   af327Zig(A.x,A.y-s*.39,A.x+(B.x-A.x)*l,A.y+(B.y-A.y)*l-s*.39,'#a3dbff',.65*(1-q*q),f.id);
  }
  return true;
 }
 const age=elapsed-w.at;
 if(age>=0&&age<.21&&w.d>0){
  ctx.save();try{
   const k=age/.21,n=af285Lite()?2:4;
   ctx.globalAlpha=1-k;
   for(let j=0;j<n;j++){
    const a=j*6.283/n+w.index*.8,kx=Math.cos(a),ky=Math.sin(a);
    afM49Crystal(B.x+s*kx*(.10+k*.27),B.y-s*(.40+k*.21+.12*ky),s*.053*(1-k*.6),s*.11*(1-k*.56),kx,true);
   }
  }finally{ctx.restore();}
 }
 return false; // Strong original blue atlas remains for every confirmed damaging or rooting hop.
}
function afM49Confirm(w,v,d,root){
 if(!w)return;
 w.confirmed=true;w.uid=v.uid;w.x=v.x;w.at=elapsed;w.d=d;w.root=root;
}
function afM49RootDraw(){
 const out=[];
 for(const v of units){
  if(!v||v.hp<=0)continue;
  const z=afM49Roots.get(v);
  if(!z||v._af264RootUntil!==z.end||elapsed>=z.end)continue;
  const p=af285Pos(v),s=p.px,h=z.end-elapsed;ctx.save();try{
   ctx.globalAlpha=Math.min(.94,h*7.5);
   for(let j=-1;j<=1;j++)afM49Crystal(p.x+j*s*.19,p.y+2+(1-Math.abs(j))*s*.045,s*.093,s*.080,j*.41,false);
  }finally{ctx.restore();}
  out.push(['root',v.uid,z.end]);
 }
 return out;
}
