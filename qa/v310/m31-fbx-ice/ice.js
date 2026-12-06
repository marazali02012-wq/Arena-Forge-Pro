const afM31Kind='af37_buz_elementali',afM31Hits=new WeakMap(),afM31Ends=new WeakMap(),afM31Impacts=new WeakSet(),afM31Sheets=new WeakSet(),afM31Waves=new WeakSet();
function afM31Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:21*P.p};
 if(P.s===AF285_CAST)return {q:21+22*P.p};
 if(P.s===AF285_REC)return {q:43+20*P.p};
 return null;
}
const afM31IceFaces=[[0,1,4],[1,2,4],[2,3,4],[3,0,4]];
function afM31IceFacet(x,y,w,h,angle,alpha){
 const s=Math.sin(angle),c=Math.cos(angle),r=w*.70;
 const v=[[-w,0,-r],[w,0,-r],[w,0,r],[-w,0,r],[w*.21,h,r*.22]]
   .map(([a,b,d])=>{const z=d*c-a*s;return [x+a*c+d*s,y-b+z*.31,z];});
 const faces=afM31IceFaces.map((q,i)=>[q,i,q.reduce((n,j)=>n+v[j][2],0)]).sort((a,b)=>a[2]-b[2]);
 const colors=[['#dbfaff','#5cbfee','#2a759e'],['#90d9ff','#417fb9','#114a79'],['#f1ffff','#9ddff7','#3a88bd'],['#71ceff','#4380bb','#204874']];
 ctx.globalAlpha=alpha;
 for(const [inds,i] of faces){
  const [tip,mid,dark]=colors[i],g=ctx.createLinearGradient(0,y-h,0,y+h*.1);
  g.addColorStop(0,tip);g.addColorStop(.39,mid);g.addColorStop(1,dark);ctx.fillStyle=g;
  ctx.beginPath();inds.forEach((j,k)=>k?ctx.lineTo(v[j][0],v[j][1]):ctx.moveTo(v[j][0],v[j][1]));ctx.closePath();ctx.fill();
 }
 if(h>6){
  const edge=v.reduce((a,q)=>q[2]>a[2]?q:a,v[0]),tip=v[4];
  ctx.globalAlpha=alpha*.56;ctx.strokeStyle='#d8f8ff';ctx.lineWidth=.55;
  ctx.beginPath();ctx.moveTo(tip[0],tip[1]);ctx.lineTo(edge[0]*.92+tip[0]*.08,edge[1]*.92+tip[1]*.08);ctx.stroke();
 }
}
function afM31Draw(f,p){
 if(af285Lite())return false;
 if(f.k==='frost_wave'&&afM31Waves.has(f)){
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),s=Math.min(a.px,48),q=Math.min(1,p/.43);
  const d=Math.sign(b.x-a.x),alpha=Math.min(1,p*17)*Math.max(0,1-p/.76);
  if(!d||alpha<=0)return true;
  const x=a.x+(b.x-a.x)*q,y=a.y+(b.y-a.y)*q,span=Math.min(s*.6,Math.abs(x-a.x));
  const mist=ctx.createLinearGradient(x-d*span,y,x,y);
  mist.addColorStop(0,'rgba(99,197,254,0)');mist.addColorStop(.58,'rgba(112,206,255,.32)');mist.addColorStop(1,'rgba(215,251,255,.65)');
  ctx.globalAlpha=alpha;ctx.fillStyle=mist;ctx.beginPath();ctx.moveTo(x-d*span,y+1);
  ctx.quadraticCurveTo(x-d*span*.4,y-s*.16,x,y-s*.10);
  ctx.quadraticCurveTo(x+s*.13*d,y,x-d*span*.14,y+s*.11);ctx.closePath();ctx.fill();
  // Project a moving front from caster toward the actual cast range, capped inside its own lane.
  for(let j=0;j<5;j++){
   const z=(j-2)/2,t=Math.max(0,q-(z*z)*.16),x=a.x+(b.x-a.x)*t-s*.045*d*z*z,y=a.y+(b.y-a.y)*t+s*.12*z;
   afM31IceFacet(x,y,s*(.052+.026*(1-Math.abs(z))),s*(.105+.20*(1-Math.abs(z))),d*.7+z,alpha*.78);
  }
  return true;
 }
 const hit=afM31Hits.get(f);if(!hit)return false;if(hit==='covered')return true;
 if(hit==='lock'){const end=afM31Ends.get(f);if(!(end>elapsed))return true;p=(elapsed-f.t0)/(end-f.t0);}
 const a=af285At(f.lane,f.x0),s=Math.min(a.px,48),lock=hit==='lock';
 const rise=Math.min(1,p*16),out=Math.max(0,1-p),opacity=Math.min(1,rise*1.6)*Math.pow(out,lock?.8:1.5);
 if(opacity<=0)return true;
 const halo=ctx.createRadialGradient(a.x,a.y+1,0,a.x,a.y+1,s*(lock?.48:.30));
 halo.addColorStop(0,lock?'rgba(176,247,255,.92)':'rgba(160,229,255,.74)');
 halo.addColorStop(.42,'rgba(55,170,242,.63)');halo.addColorStop(1,'rgba(69,153,224,0)');
 ctx.globalAlpha=opacity*.9;ctx.fillStyle=halo;ctx.beginPath();ctx.ellipse(a.x,a.y+1,s*(lock?.47:.30),s*.16,0,0,Math.PI*2);ctx.fill();
 for(let j=0;j<(lock?6:3);j++){
  const o=j%3-1,front=j>=3,z=front?1:-1;
  const x=a.x+o*s*(lock?.195:.14)+(j%2?.035:-.025)*s,y=a.y+z*s*.086;
  const h=s*(lock?(front?.22:.30)+.068*(j%3):.127+.035*(j%3))*rise*(.65+.35*out);
  afM31IceFacet(x,y,s*(lock?.10:.057),h,.65+j*.99,opacity*(front?1:.88));
 }
 if(p<.42){
  // Short-lived specks eject from the near and far planes on impact;
  // they do not raise the horizontal damage footprint.
  for(let j=0;j<(lock?7:4);j++){
   const t=p/.42,o=(j%2?1:-1),v=(j%4+1)/4,x=a.x+o*s*(.064+v*.28*t),y=a.y-s*(.045+(.17+v*.20)*4*t*(1-t));
   ctx.globalAlpha=(1-t)*(.66+v*.27);ctx.fillStyle=j%2?'#d4f6ff':'#91d9fa';ctx.beginPath();ctx.ellipse(x,y,.53+v*.50,.42+v*.29,o*.65,0,Math.PI*2);ctx.fill();
  }
 }
 return true;
}
