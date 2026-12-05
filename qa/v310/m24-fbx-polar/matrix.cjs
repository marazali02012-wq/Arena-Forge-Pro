'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const s=fs.readFileSync(file,'utf8');assert.equal(s.split(marker).length,2);
const probe=`
window.m15QA=(()=>{
 const id='afn_kutup_kiricisi';let g,labels=[],badges=[],seals=[],human=[];
 let textBoxes=[],damageBoxes=[],rendered=[],m24fx=[],m24pose=[];
 if(typeof afM24Ground==='function'){const o=afM24Ground;afM24Ground=(f,p)=>{const z=o(f,p);if(z)m24fx.push([f.id,p]);return z;};}
 if(typeof window.__afM24Pose==='function'){const o=window.__afM24Pose;window.__afM24Pose=(...a)=>{const z=o(...a);if(z)m24pose.push(z);return z;};}
 if(typeof afM12Faces==='function'){const f=afM12Faces;afM12Faces=function(...a){if(g)rendered.push(a);return f(...a)};}
 const previousFill=ctx.fillText;
 ctx.fillText=function(t,x,y,...a){
  if(g&&this.globalAlpha>.18&&(t==='KUTUP ÇATLAĞI'||/^[+−-][0-9]{1,5}$/.test(String(t)))){
   const m=this.measureText(t),p=t==='KUTUP ÇATLAĞI'?6:3;
   const q=[x-m.width*.5-p,y-m.actualBoundingBoxAscent-2,x+m.width*.5+p,y+(m.actualBoundingBoxDescent||0)+2];
   (t==='KUTUP ÇATLAĞI'?textBoxes:damageBoxes).push(q);
  }
  return previousFill.call(this,t,x,y,...a)
 };
 function clashes(){return textBoxes.filter(x=>damageBoxes.some(y=>x[0]<y[2]&&x[2]>y[0]&&x[1]<y[3]&&x[3]>y[1])).length;}
 
 const dh=af320DrawHud,arc=ctx.arc,text=ctx.fillText;
 af320DrawHud=function(u){ctx.arc=function(x,y,r,...a){if(g&&r>=7&&r<=25)badges.push({x,y,r});return arc.call(this,x,y,r,...a)};try{return dh(u)}finally{ctx.arc=arc}};
 ctx.fillText=function(t,x,y,...a){if(g&&t==='KUTUP ÇATLAĞI'){const h=this.measureText(t).width*.5+6;labels.push({left:x-h,right:x+h,top:y-12,bottom:y+2});}return text.call(this,t,x,y,...a)};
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
  main.x=x+dir*.050;alternate.x=x+dir*.086;
  const third=unit('af37_kilicli_asker',foe,lane,x+dir*.118,5),fourth=unit('af37_kilicli_asker',foe,lane,x+dir*.149,6);
  const distant=unit('af37_kilicli_asker',foe,lane,x+dir*.187,7);
  units=[a,main,alternate,other,third,fourth,distant];
  main.absorb=10;main.absorbUntil=30;main._af264Ice=45;main._af264IceUntil=30;
  third.immuneUntil=30;
  if(cancel==='shield'){main.absorb=50;main._af264Ice=45;}
  if(cancel==='miss'){for(const v of [main,alternate,third,fourth,distant])v.x=x+dir*.27;}
  if(cancel==='normal'){a._af285R=Infinity;a.cd=.1;main.x=a.x+dir*.045;main.absorb=0;main._af264Ice=0;}


  g={a,main,alternate,soft,cancel,dir,reset:false,swapped:false,hits:[],normals:[],events:[],errors:window.__arenaForgeTickErrors||0};
  last=performance.now();lastPresentedFrame=last;draw(.016);return {x,atk:a.atk,dir,period:af327Period(a),rig:a._af321?.K?.rig?Object.fromEntries(Object.entries(a._af321.K.rig).filter(([k])=>["f","hL","hR","sL","sR","eL","eR","w","atk","ch","p"].includes(k))):null,kn:a._af321?.K?.name,keys:Object.keys(a),atlas:typeof AFNewMinions!=="undefined"&&AFNewMinions.has?.(id)};
 },
 step(){stop();labels=[];badges=[];seals=[];textBoxes=[];damageBoxes=[];rendered=[];m24fx=[];m24pose=[];enemyClock=0;eventClock=0;const a=g.a;
  
  if(false){g.swapped=true;g.main.x=a.x+g.dir*.25;g.alternate.x=a.x+g.dir*.046;}
  if(g.cancel&&g.hits.length===1&&elapsed>=g.hits[0].t+.06){
    if(g.cancel==='range')g.main.x=a.x+g.dir*.225;
    else if(g.cancel==='dead')g.main.hp=0;
    else if(g.cancel==='stun')a.stunUntil=elapsed+2;
  }
  if(g.cancel==='stuncast'&&(a._af285S|0)===1)a.stunUntil=elapsed+2;
  tick(last+40);stop();const p=af285PoseOf(a);
  const cols=units.map(z=>[z.uid,z.hp,z.absorb||0,z._af264Ice||0,z._af264Crack||0,z._af264CrackUntil||0]);
  const fx=af285Fx.filter(f=>f.card===id&&f.k==='lib'&&AF285_LIBKEYS[Math.floor(f.a)]==='fx_302_ice').map(f=>[f.id,f.x0,f.t0,f.b]);
  const st=a._af321,b=g.main._vis,t=g.alternate._vis;
  const pose=st?.P?.m15Pose?.slice()??null;
  const cut=typeof afM10Cuts!=='undefined'?afM10Cuts.find(e=>e.u===a):null;
  const edge=cut?{target:cut.t.uid,t:cut.at,at:cut.origin}:null;
  const tip=st?.K&&st?.M&&st?.V?AF321.tipPoint(st.K,st.M,st.V):null;
  for(const e of af285Fx){if(e.card===id&&e.k==='frost_ridge'&&!g.events.some(x=>x.id===e.id))g.events.push({id:e.id,k:e.k,x0:e.x0,x1:e.x1,t:e.t0,life:e.life});}
  const w=st?.K?.rig.w?.[0],bone=st?.K?.items?.[0]?.side===1&&st.M&&st.V?AF321.BONES.WP[1]:null;
  const ends=bone===null?null:w.p.filter((_,i)=>i%2===0).map(([x,y])=>AF321.bonePoint(st.K,st.M,bone,x,y,st.V));
  const rig=st?.K?.m12RigidPixels||0,scale=st?.V?.[3];
  return {m24fx,m24pose,cols,fx,byId:units.map(z=>[z.uid,z.x,z.hp]),hp:[a.hp,g.main.hp,g.alternate.hp],absorb:g.main.absorb||0,rig,scale,ends,rendered,foeX:g.main.x,altX:g.alternate.x,pose,tip,seals,edge,markedVis:b?[b.x,b.y,b.px]:null,alternateVis:t?[t.x,t.y,t.px]:null,titleClash:clashes(),t:elapsed,x:a.x,p:p?.s??0,prog:p?.p??0,labels:labels.length,badges:badges.length,overlap:labels.filter(l=>badges.some(b=>b.x+b.r>l.left&&b.x-b.r<l.right&&b.y+b.r>l.top&&b.y-b.r<l.bottom)).length,mark:a._af285DuelTarget?.uid||null,until:a._af285DuelUntil||0,lane: a.lane,normal:g.normals.slice(),hits:g.hits.slice(),events:g.events.slice(),errors:(window.__arenaForgeTickErrors||0)-g.errors};}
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
 await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:180000});
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.m15QA,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 assert.equal(await page.evaluate(()=>window.m15QA.start()),true);

 const results=[];
 const specs=[
  ...[[740,0],[740,1],[740,2],[800,1]].flatMap(([w,l])=>['ally','enemy'].map(t=>[w,l,t,'full'])),
  ...['lite','normal','miss','stuncast'].flatMap(k=>[[740,0,'ally',k],[740,1,'enemy',k],[740,2,'ally',k],[800,1,'enemy',k]])
 ];
 for(const [width,lane,team,kind] of specs){
    const low=kind==='lite',variant=['normal','miss','stuncast'].includes(kind)?kind:'',soft=true;
    await page.setViewportSize({width,height:360});
    await page.evaluate(low=>window.m15QA.fxmode(low),low);
    await page.waitForFunction(()=>window.m15QA.ready(),{},{timeout:90000});
    const label=[width,team,lane,kind].join('-');
    const init=await page.evaluate(({team,lane,soft,variant})=>window.m15QA.set(team,lane,soft,variant),{team,lane,soft,variant});

    const trace=[],seen=new Set(),movie=process.env.RECORD==='1'&&kind==='full'&&((lane===1&&width===800&&team==='enemy')||(lane===0&&width===740&&team==='ally')),dir=path.join(out,'motion',label);
    if(movie)fs.mkdirSync(dir,{recursive:true});
    for(let i=0;i<(variant&&variant!=='normal'?38:54);i++){
      const t=await page.evaluate(()=>window.m15QA.step());trace.push(t);
      if(movie&&i<54)fs.writeFileSync(path.join(dir,String(i).padStart(4,'0')+'.jpg'),Buffer.from(await page.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.94).split(',')[1]),'base64'));
      const k=i===0?'start':t.hits.length?(t.t-t.hits[0].t<.05?'impact':t.t-t.hits[0].t>.15&&t.t-t.hits[0].t<.29?'recover':null):t.p===1&&t.prog>.45?'wind':null;
      if(false){seen.add(k);await page.screenshot({path:path.join(out,label+'-'+k+'.png'),timeout:20000});}
      if(i>=74)break;
    }
    const last=trace.at(-1),hits=last.hits;results.push({label,init,trace,errors:errors.slice()});
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    const isMiss=variant==='miss'||variant==='stuncast'||variant==='normal';
    if(isMiss){assert.equal(hits.length,0);assert.ok(trace.every(z=>!z.fx.length));}
    else{
     assert.deepEqual(hits.map(h=>h.uid),[2,3,6]);
     assert.ok(hits.every(h=>Math.abs(h.n-init.atk*.83)<1e-7));
     const near=last.cols.find(x=>x[0]===2),off=last.cols.find(x=>x[0]===4),imm=last.cols.find(x=>x[0]===5),far=last.cols.find(x=>x[0]===7);
     assert.equal(near[2],0);assert.ok(Math.abs(near[3]-7.75)<.001);assert.equal(near[1],10000);
     assert.equal(near[4],.16);assert.ok(near[5]>hits[0].t+2.29);
     assert.ok([off,imm,far].every(x=>x[1]===10000&&x[4]===0));
     assert.equal(new Set(trace.flatMap(z=>z.fx.map(f=>f[0]))).size,1);
    }
    assert.equal(last.x,init.x);
    const vfx=trace.flatMap(z=>z.m24fx), poses=trace.flatMap(z=>z.m24pose);
    assert.equal(vfx.length>2,!isMiss&&!low,label+' correct drawn event');
    if(low)assert.equal(poses.length,0);
    else if(!isMiss)assert.ok(new Set(poses.filter(x=>x.k==='slam').map(x=>Math.round(x.q))).size>=12);
    else if(variant==='normal')assert.ok(new Set(poses.filter(x=>x.k==='normal').map(x=>Math.round(x.q))).size>=5);
    if(variant==='normal')assert.ok(last.normal.length>0,label+' missing native normal hit');
    assert.ok(trace.every(z=>z.errors===0));assert.deepEqual(errors,[]);
    console.log(label,JSON.stringify({hits,cols:last.cols,fx:trace.find(z=>z.fx.length)?.fx??[],title:trace.filter(x=>x.overlap||x.titleClash).length}));
 }
 assert.equal(results.length,24);const top=results.filter(x=>x.label.split('-')[2]==='0');

 console.log('upper overlap',top.reduce((n,x)=>n+x.trace.filter(t=>t.overlap>0).length,0));
 console.log('M24_POLAR_PASS');
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
