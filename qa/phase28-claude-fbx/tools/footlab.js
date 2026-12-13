window.footLab=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 function sole(u){
  const cv=ctx.canvas,sc=cv.width/cv.clientWidth,x0=laneX(u.x),y0=laneY(u.lane,x0),px=(u._vis&&u._vis.px)||H*.12;
  const bx=Math.max(0,Math.floor((x0-px)*sc)),by=Math.max(0,Math.floor((y0-px*1.4)*sc)),bw=Math.min(cv.width-bx,Math.ceil(px*2*sc)),bh=Math.min(cv.height-by,Math.ceil(px*1.7*sc));
  if(bw<=0||bh<=0)return null;
  const d=ctx.getImageData(bx,by,bw,bh).data;let ymax=-1;
  for(let y=bh-1;y>=0&&ymax<0;y--)for(let x=0;x<bw;x++)if(d[(y*bw+x)*4+3]>140){ymax=y;break;}
  if(ymax<0)return null;const band=Math.max(1,Math.round(2*sc)),xs=[];
  for(let y=ymax;y>=Math.max(0,ymax-band);y--)for(let x=0;x<bw;x++)if(d[(y*bw+x)*4+3]>140)xs.push(x);
  xs.sort((a,b)=>a-b);const cl=[];let s=xs[0],p=xs[0];
  for(const x of xs.slice(1)){if(x-p>3*sc){cl.push((s+p)/2);s=x;}p=x;}cl.push((s+p)/2);
  return {cl:cl.map(c=>(bx+c)/sc),ground:y0,yBottom:(by+ymax)/sc,body:x0,px};
 }
 function run(type,team='ally',steps=300,lane=1,gl=false){
  for(const n of ['06','07','13','14','15'])window['__A'+n+'Audit']=window['__A'+n+'Audit']||new WeakMap();let akW=0,akN=0;
  stop();window.__AF321_FORCE_2D=!gl;window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
  try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();
  units=[];try{af323Shots=[];af323Resolved=[];af285ResetBattleEffects();}catch(_){}
  const s=heroStats(type),dir=team==='ally'?1:-1;
  const u={uid:9001,team,lane,x:team==='ally'?.12:.88,hp:s.hp*50,maxHp:s.hp*50,atk:0,power:s.power,speed:dir*s.speed,mass:s.mass,cd:9,attackPeriod:s.period,phase:0,heroType:type,level:s.level,isRoster:true,isHero:false,facingDir:dir,dots:{},spawnedAt:elapsed};
  units.push(u);try{af264Start(u)}catch(_){}
  if(gl){try{if(!AF321.hasGL()&&AF321.glInit)AF321.glInit();if(AF321.hasGL())af321Mode='gl';}catch(e){window.__glErr=String(e)}}else af321Mode='2d';
  let ts=performance.now();last=ts;try{lastPresentedFrame=ts-1000;}catch(_){}const rows=[];
  for(let k=0;k<steps;k++){
   ts+=1000/60;const el0=elapsed;{const d0=draw;draw=function(){};try{tick(ts);}finally{draw=d0;}}stop();units=units.filter(v=>v===u);if(!playing||u.hp<=0)break;if(elapsed===el0){window.__flSkip=(window.__flSkip||0)+1;continue;} /* QA: only draw when the simulation advanced (30 fps cap) */
   ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,ctx.canvas.width,ctx.canvas.height);ctx.restore();
   try{if(gl&&typeof AF321!=='undefined')AF321.begin();drawHero(u);if(gl&&typeof AF321!=='undefined')af321Flush();}catch(e){rows.push({err:String(e)});break;}
   const mo2=window.__afnQA&&__afnQA.motion.get(u);const drawnX=laneX(u.x)+(u.facingDir||1)*((mo2&&Number.isFinite(mo2.flO))?mo2.flO:0);const m=sole(u);if(m)m.drawnX=drawnX;if(window.__ftHook)window.__ftHook(u,m);const mo=window.__afnQA&&__afnQA.motion.get(u);if(m)rows.push({k,x:u.x,move:u.animMove||0,walk:mo?+(+mo.walk).toFixed(3):null,...m});if(window.__trace)window.__trace.push([k,+u.x.toFixed(4),mo?+(+mo.walk).toFixed(3):null,u.animMove,u._afCrowdWantsMove,u.facingDir]);
   if(window.__ws){const w=window.__ws;if(k>=w.start&&(k-w.start)%w.every===0&&w.frames.length<w.count){const cv=ctx.canvas,sc=cv.width/cv.clientWidth,px=(u._vis&&u._vis.px)||H*.12;if(!w.win){const x0=laneX(u.x),y0=laneY(u.lane,x0);w.win=window.__wsFeet?{x:x0-px*.45,y:y0-px*.32,w:px*1.3,h:px*.4,g:y0,mk:[]}:{x:x0-px*.7,y:y0-px*1.1,w:px*1.6,h:px*1.25,g:y0,mk:[x0-px*.4,x0-px*.2,x0,x0+px*.2,x0+px*.4,x0+px*.6]};w.trace=[];}
     const W2=w.win,c=document.createElement('canvas');c.width=Math.round(W2.w*sc);c.height=Math.round(W2.h*sc);const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(cv,W2.x*sc,W2.y*sc,c.width,c.height,0,0,c.width,c.height);
     if(window.__wsFeet&&!W2.mk.length){for(let i=0;i<14;i++)W2.mk.push(W2.x+i*W2.w/13);}g.strokeStyle='rgba(0,0,0,.25)';for(const m of W2.mk){g.beginPath();g.moveTo((m-W2.x)*sc,0);g.lineTo((m-W2.x)*sc,c.height);g.stroke();}g.strokeStyle='#f00';g.beginPath();g.moveTo(0,(W2.g-W2.y)*sc);g.lineTo(c.width,(W2.g-W2.y)*sc);g.stroke();
     const mo=window.__afnQA&&__afnQA.motion.get(u);w.trace.push([k,mo&&mo.qaS,mo&&mo.qaF,mo&&mo.qaExtra,mo?+(+mo.walk).toFixed(3):null,mo?+(mo.pawPhase||0).toFixed(3):null,mo&&mo.flO!=null?+mo.flO.toFixed(2):null]);w.frames.push(c.toDataURL());}}
   if(window.__strip&&k%3===0&&k>=60&&k<60+3*24){const cv=ctx.canvas,sc=cv.width/cv.clientWidth,x0=laneX(u.x),y0=laneY(u.lane,x0),px=(u._vis&&u._vis.px)||H*.12;const c=document.createElement('canvas');c.width=Math.round(px*1.6*sc);c.height=Math.round(px*1.6*sc);const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(cv,(x0-px*.8)*sc,(y0-px*1.3)*sc,c.width,c.height,0,0,c.width,c.height);g.strokeStyle='#f00';g.beginPath();g.moveTo(0,px*1.3*sc);g.lineTo(c.width,px*1.3*sc);g.stroke();window.__strip.push(c.toDataURL());}
   if(u.x>.8||u.x<.2&&team==='enemy'&&k>30)break;
  }
  // match sole clusters between consecutive frames
  const sd=[],bd=[];let hover=[];
  for(let i=1;i<rows.length;i++){const a=rows[i-1],b=rows[i];if(!a.cl||!b.cl)continue;const db=b.body-a.body;if(Math.abs(db)<.05)continue;
   hover.push(b.ground-b.yBottom);
   for(const c of b.cl){let best=null;for(const q of a.cl){const dd=c-q;if(best===null||Math.abs(dd)<Math.abs(best))best=dd;}if(best!==null&&Math.abs(best)<b.px*.06){sd.push(best/db);}}}
  // net drift along continuous sole tracks (tolerates frame-change jumps up to 0.22 body px)
  const tracks=[];let open=[];
  for(let i=0;i<rows.length;i++){const r=rows[i];if(!r.cl){open=[];continue;}const next=[];
   for(const c of r.cl){let bi=-1,bd=1e9;open.forEach((t,j)=>{const d=Math.abs(c-t.x);if(d<bd){bd=d;bi=j;}});
    if(bi>=0&&bd<r.px*.22){const t=open[bi];open.splice(bi,1);t.x=c;t.n++;t.bx=r.body;t.xs.push(c);next.push(t);}else next.push({x0:c,x:c,b0:r.body,bx:r.body,n:1,xs:[c]});}
   for(const t of open)tracks.push(t);open=next;}
  tracks.push(...open);
  const good=tracks.filter(t=>t.n>=8&&Math.abs(t.bx-t.b0)>2);
  let num=0,den=0;for(const t of good){num+=(t.x-t.x0);den+=(t.bx-t.b0);}
  const netDrift=den?num/den:null;
  // window lock: over a body travel of D=.12*px, does any sole cluster stay at the same world x?
  const wl=[];
  for(let i=0;i<rows.length;i++){const a=rows[i];if(!a.cl)continue;const D=.12*a.px;let j=i+1;while(j<rows.length&&Math.abs(rows[j].body-a.body)<D)j++;if(j>=rows.length)break;const b=rows[j];if(!b.cl)continue;
   let best=1e9;for(const c of a.cl)for(const q of b.cl)best=Math.min(best,Math.abs(q-c));wl.push(best/Math.abs(b.body-a.body));}
  wl.sort((a,b)=>a-b);const winLock=wl.length?wl[Math.floor(wl.length/2)]:null;const winLock25=wl.length?wl[Math.floor(wl.length*.25)]:null;
  // min-of-track: planted foot = track whose net motion is smallest (per window of 1 cycle)
  // jerk: per-frame drawn anchor velocity minus body velocity
  const jk=[];for(let i=1;i<rows.length;i++){const a=rows[i-1],b=rows[i];if(b.drawnX==null||a.drawnX==null)continue;const db=b.body-a.body;if(Math.abs(db)<.05)continue;jk.push(Math.abs((b.drawnX-a.drawnX)-db));}
  jk.sort((a,b)=>a-b);const jerkMax=jk.length?+jk[jk.length-1].toFixed(2):null,jerk95=jk.length?+jk[Math.floor(jk.length*.95)].toFixed(2):null;
  sd.sort((a,b)=>a-b);hover.sort((a,b)=>a-b);const med=v=>v.length?v[Math.floor(v.length/2)]:null;
  // fraction of matched sole samples that are locked (|ratio|<.25)
  const lockFrac=sd.length?sd.filter(r=>Math.abs(r)<.25).length/sd.length:null;
  return {walkKeyRatio:akN?+(akW/akN).toFixed(3):null,jerkMax,jerk95,winLock:winLock!=null?+winLock.toFixed(2):null,winLock25:winLock25!=null?+winLock25.toFixed(2):null,netDrift:netDrift!=null?+netDrift.toFixed(3):null,tracks:good.length,glErr:window.__glErr,hasGL:(()=>{try{return AF321.hasGL()}catch(_){return 'x'}})(),mode:af321Mode,type,team,frames:rows.length,samples:sd.length,ratioMed:med(sd)!=null?+med(sd).toFixed(3):null,lockFrac:lockFrac!=null?+lockFrac.toFixed(2):null,p25:sd.length?+sd[Math.floor(sd.length*.25)].toFixed(2):null,p75:sd.length?+sd[Math.floor(sd.length*.75)].toFixed(2):null,hoverMed:med(hover)!=null?+med(hover).toFixed(1):null,px:rows[0]&&+rows[0].px.toFixed(1),speedPxPerF:rows.length>2?+((rows[rows.length-1].body-rows[0].body)/(rows.length-1)).toFixed(2):null,err:rows.find(r=>r.err)?.err};
 }
 return {run,sole};
})();
window.footTab=(()=>{
 const phaseOf=(u)=>{const t=u.heroType;try{
   const mo=window.__afnQA&&__afnQA.motion.get(u);
   const S={af37_ates_elementali:typeof afA06State!=='undefined'&&afA06State,af37_buz_elementali:typeof afA07State!=='undefined'&&afA07State,af37_iskelet_savasci:typeof afA13State!=='undefined'&&afA13State,af37_iskelet_kalkanli:typeof afA14State!=='undefined'&&afA14State,af37_tas_devi:typeof afA15State!=='undefined'&&afA15State}[t];
   if(S){const s=S.get(u);return s?s.gait:null;}return mo?mo.walk:null;}catch(_){return null}};
 function run(type,n,steps=420){
  const st0=performance.now();const samples=[];
  const orig=footLab.sole;
  let lastP=null;window.__ftHook=(u,m)=>{const p=phaseOf(u);if(p==null||!m||!m.cl)return;const adv=lastP!=null&&p!==lastP;lastP=p;if(!adv)return;const fi=Math.min(n-1,Math.floor(p*n));if(!window.__ftImg)window.__ftImg={};if(!window.__ftImg[fi]&&p*n-fi>.3&&p*n-fi<.7){const cv=ctx.canvas,sc=cv.width/cv.clientWidth,X=m.body,Y=m.ground,P=m.px;const c=document.createElement('canvas');c.width=Math.round(P*1.6*sc);c.height=Math.round(P*1.5*sc);const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(cv,(X-P*.8)*sc,(Y-P*1.35)*sc,c.width,c.height,0,0,c.width,c.height);g.strokeStyle='#f00';g.beginPath();g.moveTo(0,P*1.35*sc);g.lineTo(c.width,P*1.35*sc);g.stroke();g.strokeStyle='#0a0';g.beginPath();g.moveTo(P*.8*sc,0);g.lineTo(P*.8*sc,c.height);g.stroke();window.__ftImg[fi]=c.toDataURL();}samples.push({f:Math.min(n-1,Math.floor(p*n)),rel:m.cl.map(c=>(c-m.body)*(u.facingDir||1)/m.px),px:m.px});};
  window.__ftImg={};const r=footLab.run(type,'ally',steps);window.__ftHook=null;const imgs=window.__ftImg;window.__ftImg=null;
  const by=[];for(let f=0;f<n;f++){const s=samples.filter(q=>q.f===f);by.push(s);}
  // per frame: representative cluster set = the sample in the middle of that frame's samples
  const rep=by.map(s=>s.length?s[Math.floor(s.length/2)].rel:[]);const allRel=by.map(s=>s.slice(0,6).map(q=>q.rel.map(v=>+v.toFixed(2))));
  const D=[];for(let f=0;f<n;f++){const a=rep[f],b=rep[(f+1)%n];let best=0;for(const q of b){const c=a.filter(p=>Math.abs(q-p)<.35).map(p=>p-q);if(c.length)best=Math.max(best,Math.max(...c));}D.push(+best.toFixed(3));}
  return {imgs,allRel,type,n,counts:by.map(s=>s.length),rep:rep.map(a=>a.map(v=>+v.toFixed(3))),D,E:+D.reduce((a,b)=>a+b,0).toFixed(3),metric:r};
 }
 return {run};
})();
window.footDuel=(type,frames=150)=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};stop();window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();units=[];
 const mk=(team,x)=>{const s=heroStats(type),dir=team==='ally'?1:-1;const u={uid:team==='ally'?9101:9102,team,lane:1,x,hp:s.hp*20,maxHp:s.hp*20,atk:s.atk,power:s.power,speed:dir*s.speed,mass:s.mass,cd:.4,attackPeriod:s.period,phase:0,heroType:type,level:s.level,isRoster:true,isHero:false,facingDir:dir,dots:{},spawnedAt:elapsed};units.push(u);try{af264Start(u)}catch(_){}return u;};
 const A=mk('ally',.44),B=mk('enemy',.56);if(window.__dmgTrace){let hv=B.hp;Object.defineProperty(B,'hp',{configurable:true,get(){return hv},set(v){if(v<hv){const st=(new Error().stack||'').split('\n').slice(2,9).map(l=>(l.match(/at ([\w$.]+)/)||[])[1]).filter(Boolean).join('>');(window.__dmgLog=window.__dmgLog||[]).push({t:+elapsed.toFixed(3),d:+(hv-v).toFixed(1),src:st});}hv=v;}});}let ts=performance.now();last=ts;try{lastPresentedFrame=ts-1000;}catch(_){}const log=[];let hp0=B.hp;
 for(let k=0;k<frames;k++){ts+=1000/60;const el0=elapsed;{const d0=draw;draw=function(){};try{tick(ts);}finally{draw=d0;}}stop();if(elapsed===el0)continue;
  ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,ctx.canvas.width,ctx.canvas.height);ctx.restore();
  try{drawHero(A);}catch(e){log.push({err:String(e)});break;}
  const mo=window.__afnQA&&__afnQA.motion.get(A);const au=window.__A11Audit?.get?.(A)||window.__A13Audit?.get?.(A);
  const hit=B.hp<hp0;hp0=B.hp;
  let img=null;if(window.__duelImg){const cv=ctx.canvas,sc=cv.width/cv.clientWidth,x0=laneX(A.x),y0=laneY(A.lane,x0),px=(A._vis&&A._vis.px)||H*.12;const c=document.createElement('canvas');c.width=Math.round(px*2*sc);c.height=Math.round(px*1.5*sc);const g=c.getContext('2d');g.fillStyle=hit?'#fdd':'#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(cv,(x0-px*.6)*sc,(y0-px*1.3)*sc,c.width,c.height,0,0,c.width,c.height);img=c.toDataURL();}
  let aud=null;for(const n of ['06','07','11','13','14','15']){const m2=window['__A'+n+'Audit'];const q=m2&&m2.get&&m2.get(A);if(q)aud=q.key+':'+q.frame;}
  const rig=A._af321?{tau:A._af321.tau,wA:+(A._af321.wA||0).toFixed(2)}:null;
  log.push({dot:hit?Object.keys(B.dots||{}).filter(k=>B.dots[k]&&(B.dots[k].until||B.dots[k].t||B.dots[k].left||1)).join(',')+'|'+Object.keys(B).filter(k=>/burn|bleed|poison|dot|Burn|Bleed|Poison/.test(k)&&B[k]).join(','):null,k,t:+elapsed.toFixed(3),hit,hurtB:B.hp<hp0,eng:!!A._afEng,wind:A._af290WindEnd>elapsed,st:mo&&mo.qaS,fr:mo&&mo.qaF,aud,rig,sp:A._af285S|0,img});
 }
 return log;
};
window.footDeath=(type,frames=420)=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};stop();window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();units=[];fallenUnits.length=0;
 const mk=(team,x,hpMul)=>{const s=heroStats(type),dir=team==='ally'?1:-1;const u={uid:team==='ally'?9201:9202,team,lane:1,x,hp:s.hp*hpMul,maxHp:s.hp*hpMul,atk:s.atk,power:s.power,speed:dir*s.speed,mass:s.mass,cd:.4,attackPeriod:s.period,phase:0,heroType:type,level:s.level,isRoster:true,isHero:false,facingDir:dir,dots:{},spawnedAt:elapsed};units.push(u);try{af264Start(u)}catch(_){}return u;};
 const A=mk('ally',.44,30),B=mk('enemy',.56,1);B.atk=0;if(window.__passiveB){B.cd=999;B.attackPeriod=999;}B.hp=B.maxHp=Math.max(1,Math.min(B.hp,(A.atk||10)*3));
 let ts=performance.now();last=ts;try{lastPresentedFrame=ts-1000;}catch(_){}let hp0=B.hp,firstHit=-1,hurtSeen=false,deathAt=-1,fallen0=0,graves=0,deathAnim=false,k2=0;
 for(let k=0;k<frames;k++){ts+=1000/60;const el0=elapsed;{const d0=draw;draw=function(){};try{tick(ts);}finally{draw=d0;}}stop();if(elapsed===el0)continue;k2++;
  ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,ctx.canvas.width,ctx.canvas.height);ctx.restore();
  try{if(units.includes(B))drawHero(B);drawHero(A);drawFallenUnits(.033);}catch(e){return {type,err:String(e).slice(0,160)};}
  const hit=B.hp<hp0;hp0=B.hp;if(hit&&firstHit<0&&B.hp>0)firstHit=k2;
  if(firstHit>=0&&!hurtSeen&&k2-firstHit<=12&&B.hp>0){const mo=window.__afnQA&&__afnQA.motion.get(B);let aud=null;for(const n of ['04','05','06','07','08','09','11','12','13','14','15']){const m2=window['__A'+n+'Audit'];const q=m2&&m2.get&&m2.get(B);if(q)aud=q.key;}
   if((mo&&(mo.qaS==='hurt'))||aud==='hurt'||(B._af321&&B._af321.hurt>.02))hurtSeen=true;}
  if(B.hp<=0&&deathAt<0)deathAt=k2;
  if(deathAt>=0){const gv=fallenUnits.filter(f=>f.grave).length;graves=Math.max(graves,gv);if(fallenUnits.some(f=>!f.grave))deathAnim=true;if(k2-deathAt>90)break;}
 }
 return {type,firstHit,hurtSeen,died:deathAt>=0,deathAnim,graves,removed:!units.includes(B)};
};
