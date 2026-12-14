
// --- m59-sweep test kodu (yalnız yerel test yanıtı) ---
window.sweepInit=()=>{
 window.__AF321_FORCE_2D=true;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;window.__afSeed=326;
 resize(true);startGame('arena');cancelAnimationFrame(af316Raf);af316Raf=0;
 endGame=()=>{};
 return PREP_HERO_TYPES.slice();
};
window.sweepWarm=id=>{
 try{units=[];const u=sweepUnit(id,'ally',.4);units=[u];for(let i=0;i<3;i++){draw(.016);}}catch(e){}
};
function sweepUnit(type,team,x){
 const s=heroStats(type),ally=team==='ally';
 return {team,lane:1,x,hp:s.hp*8,maxHp:s.hp*8,speed:ally?s.speed:-s.speed,mass:s.mass,power:s.power,atk:s.atk,cd:.2,
  attackPeriod:s.period,phase:1.7,heroType:type,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,
  showLabelUntil:elapsed-1,facingDir:ally?1:-1};
}
window.__skin={};window.__heat={};window.__skinState='';
window.__skinProbe=(K,M,cl)=>{
 const mesh=K.mesh,D=mesh.data,I=mesh.index,N=mesh.nv,P=new Float32Array(N*2);
 for(let i=0;i<N;i++){const o=i*13,x=D[o],y=D[o+1];let a=0,b=0;
  for(let j=0;j<4;j++){const w=D[o+8+j];if(!w)continue;const k=D[o+4+j]*6;a+=(M[k]*x+M[k+2]*y+M[k+4])*w;b+=(M[k+1]*x+M[k+3]*y+M[k+5])*w;}
  if(cl){a+=cl[0]*D[o+12];b+=cl[1]*D[o+12];}P[i*2]=a;P[i*2+1]=b;}
 const tri=[];let pos=0,neg=0;
 for(let i=0;i<I.length;i+=3){const v=[I[i],I[i+1],I[i+2]];
  const r=v.map(j=>[D[j*13],D[j*13+1]]),d=v.map(j=>[P[j*2],P[j*2+1]]);
  const ar=(r[1][0]-r[0][0])*(r[2][1]-r[0][1])-(r[1][1]-r[0][1])*(r[2][0]-r[0][0]);
  const ad=(d[1][0]-d[0][0])*(d[2][1]-d[0][1])-(d[1][1]-d[0][1])*(d[2][0]-d[0][0]);
  if(Math.abs(ar)<.5)continue;
  const L=(p,a,b)=>Math.hypot(p[a][0]-p[b][0],p[a][1]-p[b][1]);
  let mx=0,mn=9;for(const [a,b] of [[0,1],[1,2],[2,0]]){const q=L(d,a,b)/Math.max(.5,L(r,a,b));mx=Math.max(mx,q);mn=Math.min(mn,q);}
  const s=Math.sign(ar)*Math.sign(ad);if(s>0)pos+=Math.abs(ar);else neg+=Math.abs(ar);
  tri.push([mx,mn,s,Math.abs(ar),(r[0][0]+r[1][0]+r[2][0])/3,(r[0][1]+r[1][1]+r[2][1])/3,i>=mesh.bodyCount]);}
 const maj=pos>=neg?1:-1,ms=tri.map(t=>t[0]).sort((a,b)=>a-b),med=ms[ms.length>>1]||1;
 let tot=0,bad=0;const cells={};
 for(const t of tri){tot+=t[3];const st=t[0]/med,cp=t[1]/med,flip=t[2]!==maj;
  if(st>2.2||cp<.4||flip){bad+=t[3];const c=(t[6]?'W':'B')+Math.round(t[4]/16)*16+','+Math.round(t[5]/16)*16+(flip?"f":st>2.2?"s":"c");cells[c]=(cells[c]||0)+t[3];}}
 const fr=bad/Math.max(1,tot),S=window.__skin[K.name]||(window.__skin[K.name]={n:0,bad:0,max:0,cells:{},st:{}});
 const H=window.__heat[K.name]||(window.__heat[K.name]={K,c:new Float32Array(I.length/3)});
 {let ti=0;for(let i=0;i<I.length;i+=3){const v=[I[i],I[i+1],I[i+2]],r=v.map(j=>[D[j*13],D[j*13+1]]);
  const ar=(r[1][0]-r[0][0])*(r[2][1]-r[0][1])-(r[1][1]-r[0][1])*(r[2][0]-r[0][0]);if(Math.abs(ar)<.5)continue;
  const t=tri[ti++];if(t[0]/med>2.2||t[1]/med<.4||t[2]!==maj)H.c[i/3]+=1;}}
 S.n++;if(fr>.004){S.bad++;S.st[window.__skinState]=(S.st[window.__skinState]||0)+1;}S.max=Math.max(S.max,fr);
 for(const [c,v] of Object.entries(cells))S.cells[c]=(S.cells[c]||0)+v;
};
window.heatPic=()=>{const out={};for(const [name,H] of Object.entries(window.__heat)){
 const K=H.K,D=K.mesh.data,I=K.mesh.index,c=document.createElement('canvas');c.width=512;c.height=512;const g=c.getContext('2d');
 g.fillStyle='#777';g.fillRect(0,0,512,512);g.drawImage(K.img,0,0,256,256,0,0,512,512);g.drawImage(K.img,256,0,256,256,0,0,512,512);
 const n=Math.max(1,window.__skin[name]?.n||1);
 for(let i=0;i<I.length;i+=3){const f=H.c[i/3]/n;if(f<.05)continue;g.fillStyle='rgba(255,0,0,'+Math.min(.85,f)+')';g.beginPath();
  for(let k=0;k<3;k++){const j=I[i+k];g.lineTo(D[j*13]*2,D[j*13+1]*2);}g.fill();}
 out[name]=c.toDataURL('image/png');}return out;};
window.sweepRun=id=>{window.__skin={};window.__heat={};
 const DPR=canvas.width/W,CW=240,CH=210,FR=1/30;
 playing=true;battlePaused=false;gameSpeed=1;elapsed=20;af330State=326;
 af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];AFX.clear();
 allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
 try{af327E.think=af327E.laneThink=1e9;af327S.think=af327S.laneThink=1e9;}catch(_){}
 const a=sweepUnit(id,'ally',.30),e=sweepUnit(id,'enemy',.70);
 units=[a,e];
 const mine=new Set([a,e]);
 const realNow=performance.now.bind(performance);let fake=5e5;performance.now=()=>fake;
 let ts=fake,last0=ts;last=ts;lastPresentedFrame=ts-100;
 const rec={ally:[],enemy:[]},scene=[],ev={hits:{ally:0,enemy:0},special:{ally:0,enemy:0},summons:0,foreign:0,shots:0};
 const tmp=document.createElement('canvas');tmp.width=CW;tmp.height=CH;const tg=tmp.getContext('2d',{willReadFrequently:true});
 const sheet={ally:[],enemy:[]},zoomPics=[];
 const base=ctx.getTransform();
 function sceneCrop(){
  const x0=laneX(.18)*DPR,x1=laneX(.82)*DPR,yc=laneY(1,laneX(.5))*DPR;
  const c=document.createElement('canvas');c.width=Math.round((x1-x0)/2);c.height=Math.round(130*DPR/2);
  c.getContext('2d').drawImage(canvas,x0,yc-95*DPR,x1-x0,130*DPR,0,0,c.width,c.height);return c;
 }
 function iso(u){
  ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,canvas.width,canvas.height);ctx.setTransform(base);
  const __R=Math.random;let __s=99;Math.random=()=>{__s=(__s*1664525+1013904223)>>>0;return __s/4294967296;};try{window.__skinState=u.team;drawHero(u);}catch(err){Math.random=__R;ctx.restore();return {err:String(err).slice(0,120)};}Math.random=__R;
  ctx.restore();
  const gx=laneX(u.x)*DPR,gy=laneY(u.lane,laneX(u.x))*DPR;
  tg.clearRect(0,0,CW,CH);
  tg.drawImage(canvas,gx-CW/2,gy-CH+40,CW,CH,0,0,CW,CH);
  const d=tg.getImageData(0,0,CW,CH).data;
  let n=0,minX=CW,maxX=-1,minY=CH,maxY=-1,lum=0,dark=0,h=2166136261,sat=0;
  for(let y=0;y<CH;y++)for(let x=0;x<CW;x++){const i=(y*CW+x)*4,al=d[i+3];
   if(al>40){n++;const L=.299*d[i]+.587*d[i+1]+.114*d[i+2];lum+=L;if(L<14)dark++;
    const mx=Math.max(d[i],d[i+1],d[i+2]),mn=Math.min(d[i],d[i+1],d[i+2]);sat+=mx?(mx-mn)/mx:0;
    if(x<minX)minX=x;if(x>maxX)maxX=x;if(y<minY)minY=y;if(y>maxY)maxY=y;}
   if((x&3)===0&&(y&3)===0)h=Math.imul(h^(al>40?d[i]^d[i+1]<<8:0),16777619);}
  const c=document.createElement('canvas');c.width=CW;c.height=CH;c.getContext('2d').drawImage(tmp,0,0);
  return {n,box:n?[minX,minY,maxX,maxY]:null,lum:n?lum/n:0,sat:n?sat/n:0,dark:n?dark/n:0,hash:h>>>0,foot:n?(CH-40)-maxY:null,pic:c};
 }
 const origHit=af323ApplyHit;
 af323ApplyHit=function(att,v,...r){const b=v.hp,res=origHit.call(this,att,v,...r);if(v.hp<b&&att&&mine.has(att))ev.hits[att.team]++;return res;};
 const prevS={ally:0,enemy:0};
 function step(i,phase){
  ts+=1000*FR;fake=ts;
  tick(ts);if(af316Raf){cancelAnimationFrame(af316Raf);af316Raf=0;}
  for(const u of units)if(!mine.has(u)){if(u.isRoster&&!u.isSummon&&!u._afSummon&&u.spawnedAt>20&&!u.owner)ev.foreign++;else{mine.add(u);ev.summons++;}}
  for(const u of [a,e]){const s=u._af285S|0;if(s&&!prevS[u.team])ev.special[u.team]++;prevS[u.team]=s;}
  if(i%6===0)scene.push(sceneCrop());
  if(i%2)return;
  for(const u of [a,e]){
   if(!units.includes(u)||!(u.hp>0)){continue;}
   const m=iso(u);
   const st=(u.stunUntil||0)>elapsed?'stun':(u._af285S|0)?'special'+(u._af285S|0):(elapsed-(u._afHitAt??-9))<.45?'attack':(u.hitFlash>0?'hurt':(Math.abs(u.x-(u._af309PrevX??u.x))>1e-5?'walk':'idle'));
   const row={t:+elapsed.toFixed(3),ph:phase,st,x:+u.x.toFixed(4),hp:Math.round(u.hp),...m};delete row.pic;
   rec[u.team].push(row);
   if(m.pic&&rec[u.team].length%2===1)sheet[u.team].push([m.pic,st]);
   if(m.pic&&window.__zoom&&u.team==='ally'&&phase==='fight')zoomPics.push(['z'+String(i).padStart(3,'0')+'-'+st,m.pic.toDataURL('image/png')]);
  }
 }
 let i=0;
 for(;i<240;i++)step(i,'fight');
 a.stunUntil=elapsed+.9;e.stunUntil=elapsed+.9;
 for(let j=0;j<30;j++,i++)step(i,'stun');
 const deathAt=elapsed;
 a.hp=0;a.killedBy='enemy';
 for(let j=0;j<75;j++,i++)step(i,'death');
 e.hp=0;e.killedBy='ally';
 for(let j=0;j<60;j++,i++)step(i,'death2');
 af323ApplyHit=origHit;performance.now=realNow;
 // ölçüm bayrakları
 const flags=[];
 for(const team of ['ally','enemy']){
  const r=rec[team].filter(x=>x.ph==='fight'||x.ph==='stun');
  const miss=r.filter(x=>!x.n).length;if(miss)flags.push(team+':missing'+miss);
  let sj=0,tj=0,pj=0,fr=0,run=0,maxRun=0;
  for(let k=1;k<r.length;k++){const p=r[k-1],q=r[k];if(!p.box||!q.box)continue;
   const hp=p.box[3]-p.box[1],hq=q.box[3]-q.box[1];if(hp>10&&(hq/hp>1.3||hq/hp<.77))sj++;
   if(Math.abs(q.lum-p.lum)>22)tj++;
   const cx=(p.box[0]+p.box[2])/2,cq=(q.box[0]+q.box[2])/2;if(Math.abs(cq-cx)>28)pj++;
   if(q.hash===p.hash&&(q.st==='walk'||q.st==='attack'))run++;else run=0;maxRun=Math.max(maxRun,run);}
  if(sj)flags.push(team+':scale'+sj);if(tj)flags.push(team+':tone'+tj);if(pj)flags.push(team+':jump'+pj);if(maxRun>=10)flags.push(team+':frozen'+maxRun);
  const feet=r.filter(x=>x.foot!=null).map(x=>x.foot).sort((x,y)=>x-y);
  const med=feet[feet.length>>1];
  if(med>10)flags.push(team+':float'+med);if(med<-8)flags.push(team+':sink'+med);
  const dk=r.reduce((s,x)=>s+x.dark,0)/Math.max(1,r.length);if(dk>.1)flags.push(team+':dark'+dk.toFixed(2));
  if(!ev.hits[team])flags.push(team+':nohit');
  if(!ev.special[team])flags.push(team+':nospecial');
 }
 if(ev.foreign)flags.push('foreign'+ev.foreign);
 // görseller
 const pics={};
 for(const team of ['ally','enemy']){
  const L=sheet[team],cols=14,s=.55,w=Math.round(240*s),h=Math.round(210*s),rows=Math.ceil(L.length/cols);
  const c=document.createElement('canvas');c.width=cols*w;c.height=Math.max(1,rows)*h;const g=c.getContext('2d');
  g.fillStyle='#6b7a66';g.fillRect(0,0,c.width,c.height);g.font='9px sans-serif';
  L.forEach(([pic,st],k)=>{const x=(k%cols)*w,y=Math.floor(k/cols)*h;g.drawImage(pic,x,y,w,h);g.fillStyle='#000';g.fillText(st,x+2,y+9);
   g.strokeStyle='rgba(0,0,0,.25)';g.strokeRect(x,y,w,h);});
  pics[team]=c.toDataURL('image/png');
 }
 {const cols=6,w=scene[0].width,h=scene[0].height,rows=Math.ceil(scene.length/cols);
  const s=.62,c=document.createElement('canvas');c.width=Math.round(cols*w*s);c.height=Math.round(rows*h*s);const g=c.getContext('2d');
  scene.forEach((pic,k)=>g.drawImage(pic,(k%cols)*w*s,Math.floor(k/cols)*h*s,w*s,h*s));
  pics.scene=c.toDataURL('image/jpeg',.8);}
 units=[];fallenUnits=[];
 const skin=JSON.parse(JSON.stringify(window.__skin));for(const k in skin){const c=Object.entries(skin[k].cells).sort((a,b)=>b[1]-a[1]).slice(0,40);skin[k].cells=c;}
 for(const [k,v] of zoomPics)pics[k]=v;
 Object.assign(pics,Object.fromEntries(Object.entries(heatPic()).map(([k,v])=>['heat-'+k,v])));
 return {id,flags,ev,rec,deathAt,pics,skin};
};
