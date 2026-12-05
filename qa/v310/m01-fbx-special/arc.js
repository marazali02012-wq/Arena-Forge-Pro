// The two stock FBX blade tips each emit a differently shaped XYZ ribbon.
// Eight cross sections, four faces: no full-screen ring, glow, or additional hit.
function af310M01Arc3D(row,size,p){
  const lead=row===0, N=lead?7:6, sections=[], polys=[];
  const spin=(lead?-.64:.51)+(lead?.7:-.54)*p;
  const cy=Math.cos(spin),sy=Math.sin(spin),shift=.095*p;
  for(let j=0;j<=N;j++){
    const r=j/N,u=r*2-1;
    const x=(lead?.31:.205)*u+(lead?.024:.035)+shift;
    const y=(lead?.14:-.097)*u*u+(lead?.12:-.24)*u-.10;
    const z=.16*Math.sin(r*Math.PI)+u*(lead?-.14:.18)+p*.11;
    const w=(lead?.073:.061)*Math.pow(Math.sin(Math.PI*r),.65)+.003;
    const h=(lead?.043:.033)*Math.sin(Math.PI*r)+.002;
    const side=lead?1:-1;
    sections.push([[x-w*.32,y+w*.7,z-h],[x+w*.16,y-w*.7,z-h],[x+w*.44,y-w*.42,z+h],[x-w*.10,y+w*.48,z+h]].map(([a,b,c])=>{
      const dep=-a*sy+c*cy;
      const k=2.3/(2.3-dep);
      return [(a*cy+c*sy)*k*size,(b+side*dep*.16)*k*size,dep];
    }));
  }
  const cols=lead?['#7298af','#d5edf3','#497285','#a9d7e3']:['#466eb2','#c1e6fc','#577fa6','#89bde1'];
  for(let j=0;j<N;j++)for(let k=0;k<4;k++){
    const n=(k+1)%4,a=sections[j][k],b=sections[j][n],c=sections[j+1][n],d=sections[j+1][k];
    polys.push({v:[a,b,c,d],depth:(a[2]+b[2]+c[2]+d[2])*.25,shade:cols[k]});
  }
  polys.sort((a,b)=>a.depth-b.depth);
  ctx.globalAlpha*=.87*Math.pow(1-p,1.12);
  for(const q of polys){
    const [a,b,c,d]=q.v;
    ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.lineTo(d[0],d[1]);
    ctx.closePath();ctx.fillStyle=q.shade;ctx.fill();
  }
  return true;
}
