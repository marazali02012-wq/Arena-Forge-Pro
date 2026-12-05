/* Ayaz Kabuğu: additive visuals only, keyed by the existing damage-break event. */
const afM22Kind='afn_ayaz_kalkanlisi',afM22Breaks=new WeakMap();
const afM22Colors=['#1f688e','#64bed9','#aae3ef','#e3f8ff','#377eaa','#9ddded'];
function afM22Brace(u,now){
 const P=af285PoseOf(u);
 if(!P||!u._af285C||!(u.hp>0)||u._afBattleGhost||u.stunUntil>now||af285Lite())return null;
 const n=P.s===AF285_WIND?13*P.p:P.s===AF285_CAST?13+7*P.p:P.s===AF285_REC?20+17*P.p:null;
 return n==null?null:n;
}
window.__afM22Brace=afM22Brace;
function afM22Shatter(f,p){
 const mark=afM22Breaks.get(f);
 if(!mark||af285Lite())return false;
 if(p>.87)return true;
 const v=af285At(f.lane,f.x0), s=Math.min(69,mark.px||v.px),dir=f.team==='ally'?1:-1;
 const x=v.x+dir*s*.22,y=v.y-s*.36,t=Math.min(1,p/.87);
 const fade=Math.min(1,.68+p*10)*(1-t*t),faces=[];
 const count=9;
 for(let i=0;i<count;i++){
  const n=(i+1)/(count+1),ang=(n-.5)*Math.PI*1.48;
  const r=(.20+t*.80)*s,sp=Math.sin(ang),cp=Math.cos(ang);
  const at=[x+dir*(cp*r-s*.16),y+sp*r*.71+s*.31*t*t];
  const size=s*(.14+.045*((i*7)%4))*(1-t*.28);
  const ay=(i*.81+t*(3.8+.5*(i%2))),az=(i*.46-1.05)+t*(1.6+(i%3)*1.42);
  const cy=Math.cos(ay),sy=Math.sin(ay),cz=Math.cos(az),sz=Math.sin(az);
  const verts=[[-.42,-.52,-.25],[.44,-.48,-.25],[.17,.63,-.25],
               [-.42,-.52,.25],[.44,-.48,.25],[.17,.63,.25]];
  const pts=verts.map(([a,b,c])=>{
    const xx=a*cy+c*sy,zz=c*cy-a*sy,px=xx*cz-b*sz,py=xx*sz+b*cz;
    const k=1/(1-zz*.25);
    return [at[0]+dir*px*size*k,at[1]+(py+zz*.22)*size*k,zz+n*.7];
  });
  [[0,1,2],[3,4,5],[0,1,4,3],[1,2,5,4],[2,0,3,5]].forEach((ids,j)=>{
   faces.push([ids.reduce((a,k)=>a+pts[k][2],0)/ids.length,afM22Colors[(j+i)%6],ids.map(k=>pts[k])]);
  });
 }
 ctx.save();try{
  ctx.globalAlpha*=fade;
  for(const [,fill,vv] of faces.sort((a,b)=>a[0]-b[0])){
   ctx.fillStyle=fill;ctx.beginPath();ctx.moveTo(vv[0][0],vv[0][1]);
   for(let j=1;j<vv.length;j++)ctx.lineTo(vv[j][0],vv[j][1]);
   ctx.closePath();ctx.fill();
  }
 }finally{ctx.restore();}
 return true;
}
