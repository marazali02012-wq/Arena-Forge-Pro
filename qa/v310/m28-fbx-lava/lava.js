const afM28Kind='af37_lav_golemi',afM28PoolByCast=new WeakMap(),afM28SheetPool=new WeakMap();
function afM28Pose(u,P){
 if(!P||u.heroType!==afM28Kind||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {k:'summon',q:25*P.p};
 if(P.s===AF285_CAST)return {k:'summon',q:25+17*P.p};
 if(P.s===AF285_REC)return {k:'summon',q:42+15*P.p};
 return null;
}
function afM28Ground(){
 if(!playing||af285Lite()||!af285Fx)return [];
 const rendered=[];
 for(const f of af285Fx){
  const pool=afM28SheetPool.get(f),age=elapsed-f.t0;
  if(!pool||age<0||age>=f.life||pool.end<=elapsed)continue;
  const im=afp298Img(24);
  if(!im?.naturalWidth)continue;
  const M=AFP298_META[24]||{bot:.85,top:.10,x0:.05,x1:.95};
  const mid=af285At(f.lane,f.x0),l=af285At(f.lane,f.x0-.073),r=af285At(f.lane,f.x0+.073);
  const rx=Math.max(4,(r.x-l.x)*.5),U=Math.min(mid.px,69),ry=U*.155;
  const fade=Math.min(1,age*12,(f.life-age)*5),phase=age/f.life;
  const last=pool.next-.5,energy=age<.18?0:Math.max(0,1-(elapsed-last)*5);
  const A=(x,y,z)=>[mid.x+x*rx*(1+.065*z),mid.y+U*.092+z*ry-y*U*(1+.08*z)];
  const poly=(ink,v)=>{ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(...v[0]);for(let i=1;i<v.length;i++)ctx.lineTo(...v[i]);ctx.closePath();ctx.fill();};
  const loc=(i,n=1,h=0)=>{const t=i*Math.PI/7,v=(.91+.044*Math.sin(i*12.1))*n;return A(v*Math.cos(t),h,v*Math.sin(t));};
  ctx.save();
  try{
   ctx.globalAlpha*=fade*.94;
   poly('#352326',Array.from({length:14},(_,i)=>loc(i,1.00,-.04)));
   const grd=ctx.createRadialGradient(mid.x,mid.y+U*.095,1,mid.x,mid.y+U*.095,rx);
   grd.addColorStop(0,energy>.3?'#ffcf75':'#ee8139');grd.addColorStop(.46,'#e65a2c');grd.addColorStop(1,'#602b23');
   poly(grd,Array.from({length:14},(_,i)=>loc(i,.956,.003)));
   const fw=im.naturalWidth/4,fh=im.naturalHeight/4,frame=Math.min(15,Math.floor(phase*16));
   const sx=(frame%4)*fw,sy=Math.floor(frame/4)*fh;
   const insetX=(M.x1-M.x0)>.2?M.x0:.05,insetY=M.top<.68?M.top:.1;
   const sw=Math.max(fw*.36,fw*((M.x1??.95)-insetX)),sh=Math.max(fh*.2,fh*((M.bot??.85)-insetY));
   ctx.save();
   ctx.beginPath();for(let i=0;i<14;i++){const v=loc(i,.94,.005);if(i===0)ctx.moveTo(...v);else ctx.lineTo(...v);}ctx.closePath();ctx.clip();
   ctx.globalAlpha*=.75;
   ctx.drawImage(im,sx+fw*insetX,sy+fh*insetY,sw,sh,mid.x-rx*.96,mid.y+U*.092-ry,rx*1.92,ry*2);
   ctx.restore();
   for(const i of [8,9,10,11,12,13,7,0,1,2,3,4,5,6]){
    const k=i%3===0?.059:.037,g=k+.016*Math.sin(i*2);
    const a=loc(i,.94,g),b=loc(i+.8,.93,k),c=loc(i+.72,.77,k*.42),d=loc(i-.12,.80,k*.36);
    poly(i%3===0?'#674346':'#55363a',[a,b,loc(i+.8,.93),loc(i,.94)]);
    poly(i%2?'#856359':'#674944',[a,b,c,d]);if(energy>.25&&i%2===0)poly('#f19752',[d,c,loc(i+.56,.72,k*.48)]);
   }
   // Ground-facing narrow fissures keep the active footprint readable even under a pack.
   const heat=(.30+.70*energy)*fade;
   ctx.globalAlpha=heat*.91;
   for(let i=0;i<6;i++){
    const x=-.72+i*.27,z=.49+(i%2)*.13,x2=x+.18;
    const v=A(x,.007,z),w=A(x2,.01,z-.18),t=A(x2+.052,.008,z-.074),u=A(x+.025,.005,z+.089);
    const inx=A(x2,.01,z-.18),inn=A(x2+.03,.012,z-.21);
    poly(i%2?'#ff9d43':'#ffca68',[v,w,t,u]);
    if(energy>.25)poly('#ffd58a',[w,inn,A(x2+.08,.008,z-.16)]);
   }
   ctx.globalAlpha=fade*.92;
   if(energy>.1){
    ctx.globalAlpha*=energy;
    for(let j=0;j<5;j++){
     const x=Math.sin(j*2.41+last*2)*.63,z=Math.sin(j*1.37)*.57,h=.065+.078*(1-energy);
     poly(j%2?'#fcb26a':'#ffda91',[A(x-.025,h,z),A(x+.021,h+.024,z),A(x+.026,h-.014,z)]);
    }
   }
  }finally{ctx.restore();}
  rendered.push([f.x0,f.t0,Number(rx.toFixed(3))]);
 }
 return rendered;
}
