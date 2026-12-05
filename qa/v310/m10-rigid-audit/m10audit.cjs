'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);const variant=process.env.CANCEL||'';const low=process.env.LITE==='1';fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const s=fs.readFileSync(file,'utf8');assert.equal(s.split(marker).length,2);
const probe=`
window.m10QA=(()=>{
 const id='af37_kizil_duellocu';let g,labels=[],badges=[],seals=[],human=[];
 let textBoxes=[],damageBoxes=[];
 const previousFill=ctx.fillText;
 ctx.fillText=function(t,x,y,...a){
  if(g&&this.globalAlpha>.18&&(t==='DÜELLO İMZASI'||/^[+−-][0-9]{1,5}$/.test(String(t)))){
   const m=this.measureText(t),p=t==='DÜELLO İMZASI'?6:3;
   const q=[x-m.width*.5-p,y-m.actualBoundingBoxAscent-2,x+m.width*.5+p,y+(m.actualBoundingBoxDescent||0)+2];
   (t==='DÜELLO İMZASI'?textBoxes:damageBoxes).push(q);
  }
  return previousFill.call(this,t,x,y,...a)
 };
 function clashes(){return textBoxes.filter(x=>damageBoxes.some(y=>x[0]<y[2]&&x[2]>y[0]&&x[1]<y[3]&&x[3]>y[1])).length;}
 
 const dh=af320DrawHud,arc=ctx.arc,text=ctx.fillText;
 af320DrawHud=function(u){ctx.arc=function(x,y,r,...a){if(g&&r>=7&&r<=25)badges.push({x,y,r});return arc.call(this,x,y,r,...a)};try{return dh(u)}finally{ctx.arc=arc}};
 ctx.fillText=function(t,x,y,...a){if(g&&t==='DÜELLO İMZASI'){const h=this.measureText(t).width*.5+6;labels.push({left:x-h,right:x+h,top:y-12,bottom:y+2});}return text.call(this,t,x,y,...a)};
 if(typeof afM10Facet==='function'){
  const orig=afM10Facet;
  afM10Facet=function(x,y,size,a,o,k){if(g)seals.push([x,y,size,a,o,k]);return orig.apply(this,arguments)}
 }
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const dmg=af285Dmg;
 af285Dmg=function(u,v,n,...rest){const before=v.hp;const ret=dmg.call(this,u,v,n,...rest);if(g&&u===g.a)g.hits.push({uid:v.uid,n,before,after:v.hp,t:elapsed,x:u.x});return ret;};
 const hit=af323ApplyHit;
 af323ApplyHit=function(u,v,n,...rest){const before=v.hp,t=elapsed,p=af327Period(u);const ret=hit.call(this,u,v,n,...rest);if(g&&u===g.a&&v.hp<before)g.normals.push({uid:v.uid,before,after:v.hp,t,p,boost:u._af285DuelTarget===v&&u._af285DuelUntil>t});return ret;};
 function unit(heroType,team,lane,x,uid,ratio=1){
  const s=heroStats(heroType);const maxHp=uid===1?s.hp:10000;
  return {uid,heroType,team,lane,x,hp:maxHp*ratio,maxHp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};
 }
 return {
 atlasInfo(){const k=g.a._af321.K,a=k.mesh.data,b=AF321.BONES.WP[1],q=a.slice(-52);return {mode:af321Mode,gl:AF321.hasGL(),mask:k.m10RigidPixels??0,quads:k.items.length,body:k.mesh.bodyCount,all:k.mesh.count,oneWeight:q.every((v,i)=>i%13!==8||v===1),rightHand:q.every((v,i)=>i%13!==4||v===b)};},
 atlas(){const k=g.a._af321.K,c=document.createElement("canvas");c.width=512;c.height=256;c.getContext("2d").drawImage(k.img,0,0);return c.toDataURL("image/png").split(",")[1];},
 fxmode(lite){af285Lite=()=>lite;},
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,soft,cancel){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;af330State=0x310008;let seed=0x310008;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.38:.62;
  const a=unit(id,team,lane,x,1),main=unit('af37_kilicli_asker',foe,lane,x+dir*.05,2),
    alternate=unit('af37_kilicli_asker',foe,lane,x+dir*.40,3),
    other=unit('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.02,4);
  units=[a,main,alternate,other];
  g={a,main,alternate,soft,cancel,dir,reset:false,swapped:false,hits:[],normals:[],events:[],errors:window.__arenaForgeTickErrors||0};
  last=performance.now();lastPresentedFrame=last;draw(.016);return {x,atk:a.atk,dir,period:af327Period(a),rig:a._af321?.K?.rig?Object.fromEntries(Object.entries(a._af321.K.rig).filter(([k])=>["f","hL","hR","sL","sR","eL","eR","w","atk","ch","p"].includes(k))):null,kn:a._af321?.K?.name,keys:Object.keys(a),atlas:typeof AFNewMinions!=="undefined"&&AFNewMinions.has?.(id)};
 },
 step(){stop();labels=[];badges=[];seals=[];textBoxes=[];damageBoxes=[];enemyClock=0;eventClock=0;const a=g.a;
  if(g.hits.length&&!g.reset){a.cd=.12;g.reset=true;}
  if(!g.soft&&!g.swapped&&g.hits.length&&elapsed>=g.hits[0].t+.72){g.swapped=true;g.main.x=a.x+g.dir*.25;g.alternate.x=a.x+g.dir*.052;}
  if(g.cancel&&af285PoseOf(a)?.s===AF285_CAST&&af285PoseOf(a).p>=.50){
    if(g.cancel==='range')g.main.x=a.x+g.dir*.225;
    else if(g.cancel==='dead')g.main.hp=0;
    else if(g.cancel==='stun')a.stunUntil=elapsed+2;
  }
  tick(last+40);stop();const p=af285PoseOf(a);
  const st=a._af321,b=g.main._vis,t=g.alternate._vis;
  const pose=st?.P?.m10Pose?.slice()??null;
  const cut=typeof afM10Cuts!=='undefined'?afM10Cuts.find(e=>e.u===a):null;
  const edge=cut?{target:cut.t.uid,t:cut.at,at:cut.origin}:null;
  const tip=st?.K&&st?.M&&st?.V?AF321.tipPoint(st.K,st.M,st.V):null;
  for(const e of af285Fx){if(e.card===id&&e.k==='ability_burst'&&!g.events.some(x=>x.id===e.id))g.events.push({id:e.id,k:e.k,x0:e.x0,t:e.t0,life:e.life});}
  return {pose,tip,seals,edge,markedVis:b?[b.x,b.y,b.px]:null,alternateVis:t?[t.x,t.y,t.px]:null,titleClash:clashes(),t:elapsed,x:a.x,p:p?.s??0,prog:p?.p??0,labels:labels.length,badges:badges.length,overlap:labels.filter(l=>badges.some(b=>b.x+b.r>l.left&&b.x-b.r<l.right&&b.y+b.r>l.top&&b.y-b.r<l.bottom)).length,mark:a._af285DuelTarget?.uid||null,until:a._af285DuelUntil||0,lane: a.lane,normal:g.normals.slice(),hits:g.hits.slice(),events:g.events.slice(),errors:(window.__arenaForgeTickErrors||0)-g.errors};}
 };
})();
`;
const html=s.replace(marker,probe+marker);
(async()=>{
 const server=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(html)});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 try {
 browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
 const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
 page.on('pageerror',e=>errors.push(String(e)));await page.addInitScript(f=>{localStorage.setItem('afpFtueOffV1','1');if(f)window.__AF321_FORCE_2D=true;},process.env.FORCE2D==='1');
 await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());await page.goto('http://127.0.0.1:'+server.address().port,{timeout:120000});
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.m10QA,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 assert.equal(await page.evaluate(()=>window.m10QA.start()),true);
 if(low||process.env.EXPECT==='1')await page.evaluate(low=>window.m10QA.fxmode(low),low);
 const results=[];
 for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]) {
  await page.setViewportSize({width,height:360});await page.waitForFunction(()=>window.m10QA.ready());
  for(const team of ['ally','enemy'])for(const soft of [true,false]){
    if(low&&(!soft||width!==740))continue;
    if(process.env.SINGLE==='1'&&(lane!==0||team!=='ally'||!soft))continue;
    const label=[width,team,lane,soft?'same':'swap'].join('-');
    const init=await page.evaluate(({team,lane,soft,variant})=>window.m10QA.set(team,lane,soft,variant),{team,lane,soft,variant});
    if(label==='740-ally-0-same'){const stats=await page.evaluate(()=>window.m10QA.atlasInfo());fs.writeFileSync(path.join(out,'atlas-info.json'),JSON.stringify(stats,null,2));fs.writeFileSync(path.join(out,'atlas.png'),Buffer.from(await page.evaluate(()=>window.m10QA.atlas()),'base64'));if(process.env.RIGID==='1')assert.ok(stats.mask===1191&&stats.quads===1&&stats.all-stats.body===6&&stats.oneWeight&&stats.rightHand);}
    const trace=[],seen=new Set(),movie=process.env.RECORD==='1'&&soft&&((lane===1&&width===800)||(lane===0&&width===740)),dir=path.join(out,'motion',label);
    if(movie)fs.mkdirSync(dir,{recursive:true});
    for(let i=0;i<(variant?35:180);i++){
      const t=await page.evaluate(()=>window.m10QA.step());trace.push(t);
      if(movie&&i<72)fs.writeFileSync(path.join(dir,String(i).padStart(4,'0')+'.jpg'),Buffer.from(await page.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.94).split(',')[1]),'base64'));
      const k=i===0?'start':t.hits.length?(t.t-t.hits[0].t<.05?'impact':t.t-t.hits[0].t>.15&&t.t-t.hits[0].t<.29?'recover':null):t.p===1&&t.prog>.45?'wind':null;
      if(false){seen.add(k);await page.screenshot({path:path.join(out,label+'-'+k+'.png'),timeout:20000});}
      if(t.hits.length&&t.normal.some(n=>n.t>t.until+.02))break;
    }
    const last=trace.at(-1),hits=last.hits;results.push({label,init,trace,errors:errors.slice()});
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    if(variant){assert.equal(hits.length,0,label+' cancelled hit');assert.equal(last.mark,null);
      assert.ok(trace.every(t=>t.seals.length===0));continue;}
    if(low){const first=trace.find(t=>t.hits.length);assert.equal(first.seals.length,1);assert.ok(trace.every(t=>!t.edge));}
    if(process.env.EXPECT==='1'&&!low){
      const contact=trace.find(t=>t.hits.length);
      assert.equal(contact.seals.length,7,label+' actual first rendered mark');
      assert.ok(contact.pose?.[8]>.80,label+' loaded pose at actual special hit');
      assert.ok(trace.filter(t=>t.t>=contact.t+.8&&t.t<t.until-.035).every(t=>t.seals.length===1
        &&Math.abs(t.seals[0][0]-t.markedVis[0])<23&&Math.abs(t.seals[0][0]-t.alternateVis[0])>10));
      assert.ok(trace.filter(t=>t.t>t.until+.035).every(t=>!t.seals.length));
      const landed=trace.filter((t,i)=>t.normal.length>(trace[i-1]?.normal.length||0));
      assert.ok(landed.length>=2&&landed.every(t=>t.edge&&t.edge.at?.every(Number.isFinite)&&
        t.edge.t===t.t&&t.edge.target===t.normal.at(-1).uid&&t.pose?.[8]>.8),label+' normal FBX and mesh on real hit');
    }
    assert.equal(hits.length,1,label+' single special strike');assert.equal(hits[0].uid,2,label+' nearest eligible same-lane target');
    assert.ok(Math.abs(hits[0].n-init.atk*.58)<.001&&hits[0].after<hits[0].before,label+' actual special damage');
    assert.ok(Math.abs(last.until-hits[0].t-3)<.001&&last.mark===2,label+' mark lifetime and identity');
    assert.ok(last.events.some(e=>e.k==='ability_burst'),label+' native mark impact cue');
    const boosted=last.normal.filter(n=>n.uid===2&&n.boost);
    assert.ok(boosted.length>=1&&boosted.every(n=>n.before-n.after===Math.round(init.atk*1.22)&&Math.abs(n.p-init.period*.76)<.001),label+' active boost damage and cadence');
    const unmarked=last.normal.filter(n=>n.uid===(soft?2:3)&&!n.boost&&n.t>hits[0].t);
    assert.ok(unmarked.length>=1&&unmarked.every(n=>n.before-n.after===init.atk&&Math.abs(n.p-init.period)<.001),label+' normal damage and cadence restored');
    if(!soft)assert.ok(unmarked.some(n=>n.t<last.until),label+' unmarked target must not inherit boost during window');
    assert.ok(trace.some(x=>x.p===1)&&trace.some(x=>x.p===3),label+' preparation/recovery');assert.ok(trace.every(x=>x.errors===0));assert.deepEqual(errors,[]);
    console.log(label,'mark',hits[0].uid,'initial damage',hits[0].before-hits[0].after,'normal',last.normal.map(n=>[n.uid,n.before-n.after,+n.p.toFixed(3),n.boost]));
  }
 }
 assert.equal(results.length,process.env.SINGLE==='1'?1:low?6:16);const top=results.filter(x=>x.label.split('-')[2]==='0');
 if(!variant)assert.ok(top.some(x=>x.trace.some(t=>t.labels>0&&t.badges>0)));
 console.log('upper overlap',top.reduce((n,x)=>n+x.trace.filter(t=>t.overlap>0).length,0));
 console.log('M10_SPECIAL_REAL_ENGINE_PASS');
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
