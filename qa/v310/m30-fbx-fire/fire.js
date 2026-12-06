const afM30Kind='af37_ates_elementali',afM30Local=new WeakSet(),afM30Casts=new WeakSet(),afM30Sheet=new WeakSet();
function afM30Pose(u,P){
 if(u.heroType!==afM30Kind||!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {k:'shoot',q:3*P.p};
 if(P.s===AF285_CAST)return {k:'shoot',q:3+18*P.p};
 if(P.s===AF285_REC)return {k:'shoot',q:21+7*P.p};
 return null;
}
function afM30Draw(f,p){
 if(!afM30Local.has(f)||af285Lite())return false;
 const im=afp298Img(5);
 if(!im?.naturalWidth)return true; // #5 stays as a fallback if it wasn't available at cast.
 const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),U=Math.min(51,a.px),d=Math.sign(b.x-a.x);
 if(!d)return false;
 const clamp=x=>Math.min(1,Math.max(0,x));
 const q=clamp(p/.63),lead=q*(2-q),fade=clamp(p*10)*(1-clamp((p-.57)/.41));
 if(fade<=.001)return [f.lane,f.x0,f.x1,lead,fade,0];
 const reach=Math.abs(b.x-a.x),lag=Math.max(0,lead-.56),span=(lead-lag)*reach;
 const cx=a.x+d*reach*lag,y=a.y+(b.y-a.y)*lead;
 const M=AFP298_META[5],cw=im.naturalWidth/4,ch=im.naturalHeight/4,fr=Math.min(15,3+Math.floor(p*12));
 const sx=(fr%4)*cw+M.x0*cw,sy=Math.floor(fr/4)*ch+M.top*ch;
 const sw=cw*(M.x1-M.x0),sh=ch*(M.bot-M.top);
 if(!(sw>0&&sh>0&&span>.5))return [f.lane,f.x0,f.x1,lead,fade,0];
 ctx.save();ctx.translate(cx,y);ctx.scale(d,1);
 try{
  const g=ctx.createLinearGradient(0,0,span,0);g.addColorStop(0,'rgba(143,44,17,0)');g.addColorStop(.62,'rgba(228,79,29,.3)');g.addColorStop(1,'rgba(255,172,65,.50)');
  ctx.globalAlpha=fade;ctx.fillStyle=g;
  ctx.beginPath();ctx.moveTo(0,1);ctx.quadraticCurveTo(span*.53,-U*.20,span,-U*.08);
  ctx.quadraticCurveTo(span*.91,U*.14,0,1);ctx.fill();
  // Texture wraps a depth profile rather than being stamped onto the unit or drawn as rigid triangles.
  for(let i=0;i<10;i++){
   const k=i/10,z=Math.sin(Math.PI*k),rise=(.62+.38*z)*U*(.31+.06*Math.sin(Math.PI*q));
   const dx=k*span, bottom=U*(.035+.10*z)-k*U*.09;
   ctx.globalAlpha=fade*(.88+.12*z);
   ctx.drawImage(im,sx+k*sw,sy,sw/10+.15,sh,dx,bottom-rise,span/10+.30,rise);
  }
  ctx.fillStyle='#ffb654';
  for(let j=0;j<5;j++){
   const t=(p*1.55+j*.187)%1,dx=span*(.30+j*.13-t*.16),h=U*(.06+t*.29),r=.55+(j%3)*.30;
   ctx.globalAlpha=fade*(1-t)*.65;
   ctx.beginPath();ctx.ellipse(dx,-h,r*1.55,r,0,0,Math.PI*2);ctx.fill();
  }
 }finally{ctx.restore();}
 return [f.lane,f.x0,f.x1,lead,fade,10];
}
