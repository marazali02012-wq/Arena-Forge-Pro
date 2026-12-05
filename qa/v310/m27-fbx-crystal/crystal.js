const afM27Kind='af37_kristal_golem',afM27Fx=new WeakMap(),afM27Snap=new WeakMap();
function afM27Pose(u,P){
 if(u.heroType!==afM27Kind||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 const r=afM27Snap.get(u),age=r==null?2:elapsed-r;
 if(age>=0&&age<.48)return {k:'break',q:Math.min(32,2+age/.48*30)};
 if(P?.s===AF285_WIND||P?.s===AF285_CAST)return {k:'guard',q:(P.s===AF285_WIND?18*P.p:18+9*P.p),w:P.s===AF285_WIND?P.p:1};
 if(u._af285CrystalUntil>elapsed&&u.absorb>0&&elapsed-(u._afHitAt??-20)>.35)
  return {k:'guard',q:75*((elapsed+3.5-u._af285CrystalUntil)%1.56)/1.56,w:1};
 return null;
}
function afM27Draw(f,p){
 const e=afM27Fx.get(f);if(!e||af285Lite())return false;
 const o=af285At(f.lane,f.x0),U=Math.min(69,o.px),d=f.team==='ally'?1:-1;
 const poly=(ink,v)=>{ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(...v[0]);for(let i=1;i<v.length;i++)ctx.lineTo(...v[i]);ctx.closePath();ctx.fill();};
 const map=(x,y,z)=>[o.x+d*U*x*(1+.22*z),o.y+U*(.23*z-y)*(1+.22*z)];
 const a=(1-p)**1.28;ctx.save();try{
 if(e.k==='set'){
   const h=.90+.05*Math.sin(p*Math.PI);
   const P=[map(-.20,h-.38,.3),map(.05,h-.16,.3),map(.20,h+.03,.3),map(.22,h-.34,.3)];
   ctx.globalAlpha=a*.69;poly('#5892b5',[P[0],P[1],P[3]]);poly('#b8e5ee',[P[1],P[2],P[3]]);
   return 'set';
 }
 const faces=[];
 for(let i=0;i<10;i++){
  const s=i%2?1:-1,g=(i+.5)/10,q=Math.min(1,Math.max(0,(p-g*.075)*1.12)),z=.19+i*.043+s*q*.14;
  const x=s*(.28+.046*(i%5)+q*(.59+.20*g));
  const y=Math.max(.12,.36+(i%4)*.106+Math.sin(q*Math.PI)*(.44-.12*g)-q*q*.33);
  const w=(.070+.024*(i%4))*(1-q*.64),h=(.17+.048*(i%3))*(1-q*.61),r=(i*.70+q*5.4)*(i%2?1:-1);
  const c=Math.cos(r),k=Math.sin(r);
  const v=(xx,yy,zz)=>map(x+w*(xx*c-yy*k),y+(xx*k*w+yy*c*h),z+zz*.13);
  const A=v(-.55,-.62,-.28),B=v(.59,-.35,-.11),C=v(.67,.38,.15),D=v(-.12,.94,.14),E=v(-.71,.15,.08),F=v(.03,.08,.64);
  faces.push([z,A,B,C,D,E,F]);
 }
 ctx.globalAlpha=Math.min(.95,a*.99);
 for(const [,A,B,C,D,E,F] of faces.sort((a,b)=>a[0]-b[0])){
  poly('#32557f',[A,B,F,E]);poly('#8dc3d7',[E,F,D]);poly('#d6fbf4',[F,C,D]);poly('#6291c5',[B,C,F]);
  ctx.globalAlpha=a*.37;poly('#fff9e6',[E,F,D]);ctx.globalAlpha=Math.min(.95,a*.99);
 }
 }finally{ctx.restore();}
 return 'break';
}
