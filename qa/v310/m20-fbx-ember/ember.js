/* M20 real armor bloom: warm gauntlets and short ground-bound slag, not a protective shield. */
const afM20Kind='af37_alev_muhafizi';
function afM20Phase(u,env,P){
 if(env.dead||env.stun||u.hp<=0||u._afBattleGhost||af285Lite())return null;
 if(P?.s===AF285_WIND)return {k:'nova',q:-1+.78*P.p};
 if(P?.s===AF285_CAST)return {k:'nova',q:-.22+.22*P.p};
 if(P?.s===AF285_REC)return {k:'nova',q:P.p};
 if(!P){
  const h=elapsed-(u._afHitAt??-10);
  if(h>=0&&h<.25)return {k:'normal',q:h/.25};
  if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
   return {k:'normal',q:Math.min(-.001,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
 }
 return null;
}
function afM20Plate(faces,cx,cy,s,x,y,z,a,r,h){
 const pt=(i,j,k)=>{const m=1/(1-k*.54);return [cx+i*s*m,cy+(j+k*.37)*s*m,k];};
 const ct=Math.cos(a),st=Math.sin(a),v=[];
 for(let k=0;k<4;k++){
  const c=k*Math.PI/2+.44,dx=Math.cos(c)*r,dz=Math.sin(c)*r*.68;
  v.push(pt(x+dx*ct-dz*st,y,z+dx*st+dz*ct));
 }
 const top=pt(x+.018*ct,y-h,z+.020*st),base=pt(x,y+h*.30,z);
 const pal=['#ffcf8c','#d55a32','#722b20','#fe9855'];
 for(let k=0;k<4;k++){
  const j=(k+1)%4,z=(v[k][2]+v[j][2])/2;
  faces.push([z,pal[k],[v[k],v[j],top]],[z-.0005,k===0?'#b44b2b':'#562a24',[v[j],v[k],base]]);
 }
}
function afM20Faces(faces,alpha){
 ctx.save();try{
  ctx.globalAlpha*=alpha;
  for(const [,color,a] of faces.sort((a,b)=>a[0]-b[0])){
   ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(a[0][0],a[0][1]);
   for(let i=1;i<a.length;i++)ctx.lineTo(a[i][0],a[i][1]);
   ctx.closePath();ctx.fill();
  }
 }finally{ctx.restore();}
}
function afM20Gather(u,p){
 const q=af285Pos(u),s=Math.min(69,q.px),lite=af285Lite(),d=af285Dir(u);
 if(!(s>=8&&Number.isFinite(q.x+q.y+s)))return;
 const k=Math.min(1,.17+.83*p),st=u._af321,spots=[];
 for(let i=0;i<2;i++){
  const kx=i?172:55,ky=i?138:141;
  const bone=st?.K&&st.M&&st.V?AF321.bonePoint(st.K,st.M,AF321.BONES.FA[i],kx,ky,st.V):null;
  const f=[q.x+d*s*(i?.44:-.42),q.y-q.top*.40];
  const x=bone?.every(Number.isFinite)&&Math.hypot(bone[0]-f[0],bone[1]-f[1])<s*.58?bone[0]:f[0];
  const y=bone?.every(Number.isFinite)&&Math.hypot(bone[0]-f[0],bone[1]-f[1])<s*.58?bone[1]:f[1];
  const fx=x+d*s*(i?.055:-.040),fy=y+s*.04;spots.push([fx,fy]);
  const r=Math.max(3,s*(.079+.065*k)),g=ctx.createRadialGradient(fx,fy,0,fx,fy,r);
  g.addColorStop(0,'rgba(255,186,83,'+(.62*k)+')');g.addColorStop(.37,'rgba(255,98,35,'+(.48*k)+')');g.addColorStop(1,'rgba(105,25,17,0)');
  ctx.fillStyle=g;ctx.fillRect(fx-r,fy-r,r*2,r*2);
 }
 if(lite)return;
 const faces=[];
 for(let i=0;i<spots.length;i++)for(let j=0;j<2;j++){
  const [x,y]=spots[i],a=elapsed*6+j*Math.PI+(i?.8:0),r=.09-k*.045;
  afM20Plate(faces,x,y,s,Math.cos(a)*r,Math.sin(a)*r*.62,.06,a,.028,.039);
 }
 afM20Faces(faces,k*.77);
}
function afM20Burst(f,p){
 if(f.card!==afM20Kind||f.k!=='ember_nova'||f.a<=0||af285Lite())return false;
 if(!(p>=0&&p<1))return true;
 const c=af285At(f.lane,f.x0),s=Math.min(70,c.px),R=Math.abs(laneX(f.x0+.092)-c.x),faces=[];
 if(!(s>=8&&Number.isFinite(c.x+c.y+R)))return false;
 const g=1-(1-Math.min(1,p*1.23))**2.5;
 const fade=(1-p)**1.32;
 for(let i=0;i<11;i++){
  const a=(i+.38)*Math.PI*2/11,b=.76+.16*Math.sin(6.31*i+2.7);
  const x=Math.cos(a)*R/s*(.27+g*.64)*b,z=Math.sin(a)*.36;
  const y=Math.sin(a)*(.08+.18*g)-.26*Math.sin(Math.PI*Math.min(1,p/.77))*(.56+.43*(i%3)/2);
  const r=(.043+.025*(i%4)/3)*(1-.45*p);
  afM20Plate(faces,c.x,c.y+1,s,x,y,z,a+p*2.1,r,.061*(1-.35*p));
 }
 ctx.save();try{
  const y=c.y+2;
  const g=ctx.createRadialGradient(c.x,y,1,c.x,y,Math.max(4,R*.91));
  g.addColorStop(0,'rgba(255,160,55,'+(.29*fade)+')');g.addColorStop(.51,'rgba(239,79,29,'+(.34*fade)+')');g.addColorStop(1,'rgba(130,29,18,0)');
  ctx.translate(c.x,y);ctx.scale(1,.31);ctx.translate(-c.x,-y);
  ctx.fillStyle=g;ctx.fillRect(c.x-R,y-R,R*2,R*2);
 }finally{ctx.restore();}
 afM20Faces(faces,fade*.94*Math.min(1,.27+p*15));
 return true;
}
