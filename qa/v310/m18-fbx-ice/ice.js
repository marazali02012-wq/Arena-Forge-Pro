/* M18: original 2D material, sword attached to hand. Faceted ice in true
   lane world projection; preserve original ice contact atlases and lite path. */
const afM18Kind='af37_buz_sovalyesi',afM18Normals=[];
function afM18Phase(u,env,P){
 if(env.stun||!(u.hp>0)||u._afBattleGhost||af285Lite())return null;
 if(P?.s===AF285_WIND)return {k:'ridge',q:-1+.76*P.p};
 if(P?.s===AF285_CAST)return {k:'ridge',q:P.p<.55?-.24+.24*P.p/.55:.25*(P.p-.55)/.45};
 if(P?.s===AF285_REC)return {k:'ridge',q:.25+.75*P.p};
 if(!P){
  const a=elapsed-(u._afHitAt??-9);
  if(a>=0&&a<.27)return {k:'normal',q:a/.27};
  if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
   return {k:'normal',q:Math.min(-.002,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
 }
 return null;
}
function afM18Prism(faces,cx,cy,s,d,height,width,tilt,z0,style){
 const rim=[],cap=[];
 const project=(x,y,z)=>{const m=1/(1-.5*z);return [cx+d*x*s*m,cy+(y+z*.46)*s*m,z];};
 for(let i=0;i<5;i++){
  const a=(i+.13)*Math.PI*.4,w=(i===3?.82:1)*width,x=Math.cos(a)*w,z=Math.sin(a)*w*.9;
  rim.push(project(x,0,z+z0));cap.push(project(x*.40+tilt*.68,-height*.69,z*.42+z0+.025));
 }
 const tip=project(tilt,-height,z0+.038),ink=style?['#b4efff','#2f7193','#17465d','#3f91b2','#6ac4df']:['#b3e8f1','#458bac','#265675','#65adca','#90d1e7'];
 for(let i=0;i<5;i++){
  const j=(i+1)%5,z=rim[i][2]+rim[j][2],c=ink[i];
  faces.push([z,[rim[i],cap[i],cap[j],rim[j]],c],[z+.01,[cap[i],tip,cap[j]],i===0||i===4?'#e7fbff':c]);
 }
}
function afM18Paint(faces,opacity){
 faces.sort((a,b)=>a[0]-b[0]);ctx.save();
 try{ctx.globalAlpha*=opacity;
 for(const [,v,c] of faces){ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(v[0][0],v[0][1]);for(let i=1;i<v.length;i++)ctx.lineTo(v[i][0],v[i][1]);ctx.closePath();ctx.fill();}
 }finally{ctx.restore();}
}
function afM18Ridge(f,p){
 if(f.card!==afM18Kind||af285Lite()||!(p>=0&&p<1))return false;
 const items=[],d=Math.sign(f.x1-f.x0)||1,front=af285Ease(Math.min(1,p*1.8)),fade=1-Math.max(0,(p-.66)/.34);
 const shaft=[[.17,.20,.065,-.09],[.35,.32,.100,.08],[.54,.30,.082,.13],[.74,.39,.105,.13],[.92,.28,.072,.08]];
 for(let i=0;i<shaft.length;i++){
  const [k,h,w,a]=shaft[i],grown=Math.min(1,Math.max(0,(front-k+.07)*5.6));
  if(grown<=0)continue;
  const v=af285At(f.lane,f.x0+(f.x1-f.x0)*k),s=Math.min(51,v.px)*(.92+.08*fade);
  items.push([v,s,h,w,a,grown,i]);
 }
 ctx.save();try{
  for(const [v,s,,, ,g,i] of items){
    ctx.globalAlpha=.17*g*fade;ctx.fillStyle=i%2?'#86d9f1':'#5eaacb';ctx.beginPath();ctx.ellipse(v.x,v.y+s*.018,s*.15,s*.058,-d*.1,0,Math.PI*2);ctx.fill();
  }
 }finally{ctx.restore();}
 for(const [v,s,h,w,a,g,i] of items){
  const faces=[],rise=Math.sqrt(g);
  afM18Prism(faces,v.x,v.y,s,d,h*rise,w,a,.015,1);
  afM18Prism(faces,v.x-d*s*.10,v.y+s*.023,s,d,h*rise*.56,w*.64,-a*.41,.10,0);
  if(i===1||i===3)afM18Prism(faces,v.x+d*s*.092,v.y-s*.022,s,d,h*rise*.45,w*.48,a*.67,-.09,0);
  afM18Paint(faces,.77*fade*Math.min(1,g*2.6));
 }
 return true;
}
function afM18Normal(u,t){
 if(af285Lite()||u._afBattleGhost||t._afBattleGhost||u.lane!==t.lane||!u._af321?.K?.m18Rigid||afM18Normals.length>=3)return false;
 afM18Normals.push({u,t,lane:t.lane,at:elapsed});return true;
}
function afM18DrawNormals(){
 for(let i=afM18Normals.length-1;i>=0;i--){
  const e=afM18Normals[i],p=(elapsed-e.at)/.17;
  if(!(p>=0&&p<1)||!units.includes(e.u)||e.u.lane!==e.lane||e.t.lane!==e.lane){afM18Normals.splice(i,1);continue;}
  if(af285Lite())continue;
  if(!e.pin){
   const v=af285Pos(e.t),d=Math.sign(e.t.x-e.u.x)||af285Dir(e.u),s=Math.min(53,v.px),st=e.u._af321;
   let x=v.x-d*s*.24,y=v.y-s*.49;
   if(st?.M&&st.V){
    const h=AF321.bonePoint(st.K,st.M,AF321.BONES.WP[0],186,220,st.V);
    if(h?.every(Number.isFinite)&&Math.hypot(h[0]-x,h[1]-y)<s*.55){x=x*.76+h[0]*.24;y=y*.76+h[1]*.24;}
   }
   e.pin=[x,y,s,d];
  }
  const [x,y,s,d]=e.pin,faces=[];
  afM18Prism(faces,x+d*s*p*.22,y-s*p*.26,s,d,.22,.060,.16,.10,1);
  afM18Prism(faces,x-d*s*.06+d*s*p*.33,y-s*(.04+p*.44),s,d,.13,.036,.115,-.08,0);
  afM18Paint(faces,.93*(1-p)**1.45);
 }
}
