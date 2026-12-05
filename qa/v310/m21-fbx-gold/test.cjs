'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);const variant=process.env.CANCEL||'';const low=process.env.LITE==='1';fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const s=fs.readFileSync(file,'utf8');assert.equal(s.split(marker).length,2);
const probe=`
window.m15QA=(()=>{
 const id='af37_altin_muhafiz';let g,labels=[],badges=[],seals=[],human=[];
 let textBoxes=[],damageBoxes=[],rendered=[],shots21={};
 const draw0=ctx.drawImage;
 ctx.drawImage=function(im,...args){
   if(g&&args.length===8&&im){
    if(im===AF285_DOME_IMG.gold){shots21.domes||=[];shots21.domes.push([args[4]+args[6]*.5,args[5],args[6],args[7],this.globalAlpha,args[0],args[1]]);}
    if(im===AFP298_IMG[26])shots21.sheet=(shots21.sheet||0)+1;
   }
   return draw0.call(this,im,...args);
 };
 if(typeof afM21Filament==='function'){
  const fn=afM21Filament;
  afM21Filament=function(f,p){const v=afM21Bursts.get(f),ok=fn(f,p);
   if(g&&ok&&v&&p<.68&&v.t.hp>0)shots21.link=v.t.uid;
   return ok;
  };
 }
 if(typeof afM12Faces==='function'){const f=afM12Faces;afM12Faces=function(...a){if(g)rendered.push(a);return f(...a)};}
 const previousFill=ctx.fillText;
 ctx.fillText=function(t,x,y,...a){
  if(g&&this.globalAlpha>.18&&(t==='ALTIN NÖBET'||/^[+−-][0-9]{1,5}$/.test(String(t)))){
   const m=this.measureText(t),p=t==='ALTIN NÖBET'?6:3;
   const q=[x-m.width*.5-p,y-m.actualBoundingBoxAscent-2,x+m.width*.5+p,y+(m.actualBoundingBoxDescent||0)+2];
   (t==='ALTIN NÖBET'?textBoxes:damageBoxes).push(q);
  }
  return previousFill.call(this,t,x,y,...a)
 };
 function clashes(){return textBoxes.filter(x=>damageBoxes.some(y=>x[0]<y[2]&&x[2]>y[0]&&x[1]<y[3]&&x[3]>y[1])).length;}
 
 const dh=af320DrawHud,arc=ctx.arc,text=ctx.fillText;
 af320DrawHud=function(u){ctx.arc=function(x,y,r,...a){if(g&&r>=7&&r<=25)badges.push({x,y,r});return arc.call(this,x,y,r,...a)};try{return dh(u)}finally{ctx.arc=arc}};
 ctx.fillText=function(t,x,y,...a){if(g&&t==='ALTIN NÖBET'){const h=this.measureText(t).width*.5+6;labels.push({left:x-h,right:x+h,top:y-12,bottom:y+2});}return text.call(this,t,x,y,...a)};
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
 atlas(){const i=g.a._af321.K.img,c=document.createElement('canvas');c.width=512;c.height=256;c.getContext('2d').drawImage(i,0,0);return c.toDataURL().split(',')[1]},
 fxmode(lite){af285Lite=()=>lite;},
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,soft,cancel){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;af330State=0x310008;let seed=0x310008;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.38:.62;
  const a=unit(id,team,lane,x,1),main=unit('af37_kilicli_asker',foe,lane,x+dir*.05,2),
    alternate=unit('af37_kilicli_asker',foe,lane,x+dir*.40,3),
    other=unit('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.02,4);
  main.x=x+dir*.132;alternate.x=x+dir*.172;
  const f=unit('af37_kilicli_asker',team,lane,x+dir*.061,7,.35);
  const n=unit('af37_kilicli_asker',team,lane,x+dir*.119,8,.8);
  const off=unit('af37_kilicli_asker',team,lane,x+dir*.24,9,.75);
  units=[a,main,alternate,other,f,n,off];
  if(cancel==='self'){a.hp=a.maxHp*.38;f.hp=f.maxHp*.84;}
  if(cancel==='none'){f.hp=f.maxHp*.86;}
  if(cancel==='strong'){f.absorb=1400;f.absorbUntil=14;}
  if(cancel==='normal'){a._af285R=Infinity;a.cd=.1;main.x=a.x+dir*.049;f.hp=f.maxHp;units=[a,main,alternate];}
  if(cancel==='normal'){a._af285R=Infinity;a.cd=.1;main.x=a.x+dir*.045;}
  if(cancel==='shield'){main.absorb=50;main.absorbUntil=20;}

  g={a,main,alternate,f,n,off,soft,cancel,dir,reset:false,swapped:false,hits:[],normals:[],events:[],errors:window.__arenaForgeTickErrors||0};
  last=performance.now();lastPresentedFrame=last;draw(.016);return {x,atk:a.atk,maxHp:a.maxHp,dir,period:af327Period(a),rig:a._af321?.K?.rig?Object.fromEntries(Object.entries(a._af321.K.rig).filter(([k])=>["f","hL","hR","sL","sR","eL","eR","w","atk","ch","p"].includes(k))):null,kn:a._af321?.K?.name,keys:Object.keys(a),atlas:typeof AFNewMinions!=="undefined"&&AFNewMinions.has?.(id)};
 },
 step(){stop();shots21={};labels=[];badges=[];seals=[];textBoxes=[];damageBoxes=[];rendered=[];enemyClock=0;eventClock=0;const a=g.a;
  
  if(g.cancel==='stun'&&!g.reset&&af285PoseOf(a)?.s===AF285_WIND&&af285PoseOf(a).p>.29){g.reset=true;a.stunUntil=elapsed+2;}
  const victim=g.cancel==='self'?a:g.f;
  if(victim._af285Aegis>elapsed&&victim.absorb>0&&!g.incoming&&g.cancel!=='none'){
    const old=victim.absorb,before=victim.hp,kind=g.cancel==='break'?1500:10;
    af327DealDamage(victim,kind,{team:g.main.team,kind:'spell',text:false,u:g.main});
    g.incoming={uid:victim.uid,old,new:victim.absorb,before,after:victim.hp,t:elapsed,until:victim.absorbUntil};
  }
  tick(last+40);stop();const p=af285PoseOf(a);
  const st=a._af321,b=g.main._vis,t=g.alternate._vis;
  const pose=st?.P?.m21Pose?.slice()??null;
  const cut=typeof afM10Cuts!=='undefined'?afM10Cuts.find(e=>e.u===a):null;
  const edge=cut?{target:cut.t.uid,t:cut.at,at:cut.origin}:null;
  const tip=st?.K&&st?.M&&st?.V?AF321.tipPoint(st.K,st.M,st.V):null;
  for(const e of af285Fx){if(e.card===id&&e.k==='gold_burst'&&!g.events.some(x=>x.id===e.id))g.events.push({id:e.id,k:e.k,x0:e.x0,x1:e.x1,t:e.t0,life:e.life});}
  const w=st?.K?.rig.w?.[0],bone=st?.K?.items?.[0]?.side===1&&st.M&&st.V?AF321.BONES.WP[1]:null;
  const ends=bone===null?null:w.p.filter((_,i)=>i%2===0).map(([x,y])=>AF321.bonePoint(st.K,st.M,bone,x,y,st.V));
  const rig=st?.K?.m21Rigid||0,scale=st?.V?.[3];
  return {shots21,byId:units.map(z=>[z.uid,z.x,z.hp,z.absorb||0,z.absorbUntil||0,z._af285Aegis||0,z._af285Dome||0,z._af285DomeB||0]),hp:[a.hp,g.main.hp,g.alternate.hp],absorb:a.absorb||0,wardUntil:a.absorbUntil||0,incoming:g.incoming??null,rig,scale,ends,rendered,foeX:g.main.x,altX:g.alternate.x,pose,tip,seals,edge,markedVis:b?[b.x,b.y,b.px]:null,alternateVis:t?[t.x,t.y,t.px]:null,titleClash:clashes(),t:elapsed,x:a.x,p:p?.s??0,prog:p?.p??0,labels:labels.length,badges:badges.length,overlap:labels.filter(l=>badges.some(b=>b.x+b.r>l.left&&b.x-b.r<l.right&&b.y+b.r>l.top&&b.y-b.r<l.bottom)).length,mark:a._af285DuelTarget?.uid||null,until:a._af285DuelUntil||0,lane: a.lane,normal:g.normals.slice(),hits:g.hits.slice(),events:g.events.slice(),errors:(window.__arenaForgeTickErrors||0)-g.errors};}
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
 page.on('pageerror',e=>errors.push(String(e)));await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());await page.goto('http://127.0.0.1:'+server.address().port,{timeout:120000});
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.m15QA,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 assert.equal(await page.evaluate(()=>window.m15QA.start()),true);
 if(!process.env.NATIVE)await page.evaluate(low=>window.m15QA.fxmode(low),low);
 const results=[];
 for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]) {
  await page.setViewportSize({width,height:360});await page.waitForFunction(()=>window.m15QA.ready());
  for(const team of ['ally','enemy'])for(const soft of [true]){
    if((variant||low)&&(!soft||(width!==740&&variant!=='normal')))continue;
    if(process.env.SINGLE==='1'&&(lane!==0||team!=='ally'||!soft))continue;
    if(['strong','self'].includes(variant)&&lane!==0)continue;
    if(process.env.TEASER==='1'&&!((lane===0&&width===740&&team==='ally')||(lane===1&&width===800&&team==='enemy')))continue;
    const label=[width,team,lane,soft?'same':'swap'].join('-');
    const init=await page.evaluate(({team,lane,soft,variant})=>window.m15QA.set(team,lane,soft,variant),{team,lane,soft,variant});
    if(process.env.ATLAS==='1'){fs.writeFileSync(path.join(out,'spear.png'),Buffer.from(await page.evaluate(()=>m15QA.atlas()),'base64'));return;}
    const trace=[],seen=new Set(),movie=process.env.RECORD==='1'&&soft&&((lane===1&&width===800&&team==='enemy')||(lane===0&&width===740&&team==='ally')),dir=path.join(out,'motion',label);
    if(movie)fs.mkdirSync(dir,{recursive:true});
    const total=variant==='normal'?55:variant==='stun'||variant==='none'?47:['break','strong','self'].includes(variant)?65:139;
    if(!movie)trace.push(...await page.evaluate(n=>Array.from({length:n},()=>m15QA.step()),total));
    for(let i=0;movie&&i<total;i++){
      const t=await page.evaluate(()=>window.m15QA.step());trace.push(t);
      if(movie&&(i<55||i>111))fs.writeFileSync(path.join(dir,String(i).padStart(4,'0')+'.jpg'),Buffer.from(await page.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.94).split(',')[1]),'base64'));
      const k=i===0?'start':t.hits.length?(t.t-t.hits[0].t<.05?'impact':t.t-t.hits[0].t>.15&&t.t-t.hits[0].t<.29?'recover':null):t.p===1&&t.prog>.45?'wind':null;
      if(false){seen.add(k);await page.screenshot({path:path.join(out,label+'-'+k+'.png'),timeout:20000});}
      
    }
    const last=trace.at(-1),hits=last.hits;results.push({label,init,trace,errors:errors.slice()});
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    assert.equal(hits.length,0,label);
    const at=trace.find(z=>z.events.length),pos=uid=>at?.byId.find(z=>z[0]===uid);
    if(['stun','none','normal'].includes(variant)){
      assert.equal(at,undefined,label);
      if(variant==='normal')assert.ok(last.normal.length>=1,label);
    }else{
      assert.ok(at,label);
      if(variant==='self'){
        assert.ok(Math.abs(pos(1)[2]-init.maxHp*.43)<.001,label);
        assert.ok(pos(7)[3]>0&&!pos(8)[3],label);
      }else{
        assert.equal(pos(7)[2],4000);
        assert.equal(pos(7)[3],variant==='strong'?1400:1200);
        assert.equal(pos(8)[3],600);
        assert.equal(pos(8)[2],8000);
        assert.equal(pos(9)[3],0);
        assert.ok(Math.abs(pos(7)[4]-at.events[0].t-4)<.001);
        assert.equal(pos(2)[3],0);
      }
      assert.ok(last.incoming,label);
      if(variant==='break')assert.equal(last.incoming.new,0,label);
      else assert.ok(last.incoming.after===last.incoming.before&&last.incoming.new<last.incoming.old,label);
    }
    assert.deepEqual(errors,[]);assert.ok(trace.every(z=>z.errors===0));
    console.log(label,JSON.stringify({main:pos(7),near:pos(8),off:pos(9),incoming:last.incoming,pose:trace.filter(z=>z.pose).length,links:trace.filter(z=>z.shots21.link).length,dome:trace.reduce((n,z)=>n+(z.shots21.domes?.length||0),0),sheet:trace.reduce((n,z)=>n+(z.shots21.sheet||0),0)}));
  }
 }
 assert.equal(results.length,process.env.SINGLE==='1'?1:process.env.TEASER==='1'?2:variant==='normal'?8:['strong','self'].includes(variant)?2:variant||low?6:8);const top=results.filter(x=>x.label.split('-')[2]==='0');

 console.log('upper overlap',top.reduce((n,x)=>n+x.trace.filter(t=>t.overlap>0).length,0));
 console.log('M21_GOLD_STOCK_PASS');
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
