'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);const variant=process.env.CANCEL||'';const low=process.env.LITE==='1';fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const s=fs.readFileSync(file,'utf8');assert.equal(s.split(marker).length,2);
const probe=`
window.m11QA=(()=>{
 const id='af37_dovus_ustasi';let g,labels=[],badges=[],seals=[],human=[];
 let textBoxes=[],damageBoxes=[];
 const previousFill=ctx.fillText;
 ctx.fillText=function(t,x,y,...a){
  if(g&&this.globalAlpha>.18&&(t==='ASA KARŞILIĞI'||/^[+−-][0-9]{1,5}$/.test(String(t)))){
   const m=this.measureText(t),p=t==='ASA KARŞILIĞI'?6:3;
   const q=[x-m.width*.5-p,y-m.actualBoundingBoxAscent-2,x+m.width*.5+p,y+(m.actualBoundingBoxDescent||0)+2];
   (t==='ASA KARŞILIĞI'?textBoxes:damageBoxes).push(q);
  }
  return previousFill.call(this,t,x,y,...a)
 };
 function clashes(){return textBoxes.filter(x=>damageBoxes.some(y=>x[0]<y[2]&&x[2]>y[0]&&x[1]<y[3]&&x[3]>y[1])).length;}
 
 const dh=af320DrawHud,arc=ctx.arc,text=ctx.fillText;
 af320DrawHud=function(u){ctx.arc=function(x,y,r,...a){if(g&&r>=7&&r<=25)badges.push({x,y,r});return arc.call(this,x,y,r,...a)};try{return dh(u)}finally{ctx.arc=arc}};
 ctx.fillText=function(t,x,y,...a){if(g&&t==='ASA KARŞILIĞI'){const h=this.measureText(t).width*.5+6;labels.push({left:x-h,right:x+h,top:y-12,bottom:y+2});}return text.call(this,t,x,y,...a)};
 if(typeof afM11Prism==='function'){
  const orig=afM11Prism;
  afM11Prism=function(x,y,size,dir,q,special){if(g&&q<1)seals.push([x,y,size,dir,q,special]);return orig.apply(this,arguments)}
 }
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const deal=af327DealDamage;
 af327DealDamage=function(v,n,opt){const h=v.hp;const r=deal.apply(this,arguments);
  if(g&&v===g.a&&v.hp!==h)g.damageEdges.push([elapsed,h,v.hp,n,opt?.kind,opt?.key,opt?.source?.uid,opt?.source?.heroType]);return r;}
 const dmg=af285Dmg;
 af285Dmg=function(u,v,n,...rest){const before=v.hp;const ret=dmg.call(this,u,v,n,...rest);if(g&&u===g.a)g.hits.push({uid:v.uid,n,before,after:v.hp,t:elapsed,x:u.x});return ret;};
 const hit=af323ApplyHit;
 af323ApplyHit=function(u,v,n,...rest){const before=v.hp,t=elapsed,p=af327Period(u);const dr=v.drUntil>elapsed?v.dr:0;const ret=hit.call(this,u,v,n,...rest);if(g&&v===g.a)g.incoming.push({uid:u.uid,before,after:v.hp,t,dr,source:n});if(g&&u===g.a&&v.hp<before)g.normals.push({uid:v.uid,before,after:v.hp,t,p,boost:u._af285DuelTarget===v&&u._af285DuelUntil>t});return ret;};
 function unit(heroType,team,lane,x,uid,ratio=1){
  const s=heroStats(heroType);const maxHp=uid===1?s.hp:10000;
  return {uid,heroType,team,lane,x,hp:maxHp*ratio,maxHp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};
 }
 return {
 fxmode(lite){af285Lite=()=>lite;},
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,soft,cancel){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;af330State=0x310008;let seed=0x310008;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.38:.62;
  const a=unit(id,team,lane,x,1),main=unit(soft?'af37_kilicli_asker':'af37_orman_okcu',foe,lane,x+dir*.045,2),
    alternate=unit('af37_kilicli_asker',foe,lane,x+dir*.40,3),
    other=unit('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.02,4);
  units=[a,main,alternate,other];main._afTgt=a;main.cd=.18;a.cd=soft?1e6:.10;
  g={a,main,alternate,soft,cancel,dir,reset:false,swapped:false,hits:[],normals:[],events:[],incoming:[],damageEdges:[],errors:window.__arenaForgeTickErrors||0};
  last=performance.now();lastPresentedFrame=last;draw(.016);return {x,atk:a.atk,dir,period:af327Period(a),rig:a._af321?.K?.rig?Object.fromEntries(Object.entries(a._af321.K.rig).filter(([k])=>["f","hL","hR","sL","sR","eL","eR","w","atk","ch","p"].includes(k))):null,kn:a._af321?.K?.name,keys:Object.keys(a),atlas:typeof AFNewMinions!=="undefined"&&AFNewMinions.has?.(id)};
 },
 step(){stop();labels=[];badges=[];seals=[];textBoxes=[];damageBoxes=[];enemyClock=0;eventClock=0;const a=g.a;
  if(g.hits.length&&!g.reset){a.cd=.12;g.reset=true;}

  if(g.cancel&&af285PoseOf(a)?.s===AF285_CAST&&af285PoseOf(a).p>=.50){
    if(g.cancel==='range')g.main.x=a.x+g.dir*.225;
    else if(g.cancel==='dead')g.main.hp=0;
    else if(g.cancel==='stun')a.stunUntil=elapsed+2;
  }
  tick(last+40);stop();const p=af285PoseOf(a);
  const st=a._af321,b=g.main._vis,t=g.alternate._vis;
  const pose=st?.P?.m11Pose?.slice()??null;
  const cut=typeof afM11Contacts!=='undefined'?afM11Contacts.find(e=>e.u===a):null;
  const edge=cut?{target:cut.t.uid,t:cut.at,at:cut.origin}:null;
  const tip=st?.K&&st?.M&&st?.V?AF321.tipPoint(st.K,st.M,st.V):null;
  for(const e of af285Fx){if(e.card===id&&e.k==='counter_strike'&&!g.events.some(x=>x.id===e.id))g.events.push({id:e.id,k:e.k,x0:e.x0,t:e.t0,life:e.life});}
  return {damageEdges:g.damageEdges.slice(),hp:a.hp,dhp:g.main.hp,tx:g.main.x,tcd:g.main.cd,dr:a.drUntil>elapsed?a.dr:0,incoming:g.incoming.slice(),pose,tip,seals,edge,markedVis:b?[b.x,b.y,b.px]:null,alternateVis:t?[t.x,t.y,t.px]:null,titleClash:clashes(),t:elapsed,x:a.x,p:p?.s??0,prog:p?.p??0,labels:labels.length,badges:badges.length,overlap:labels.filter(l=>badges.some(b=>b.x+b.r>l.left&&b.x-b.r<l.right&&b.y+b.r>l.top&&b.y-b.r<l.bottom)).length,mark:a._af285DuelTarget?.uid||null,until:a._af285DuelUntil||0,lane: a.lane,normal:g.normals.slice(),hits:g.hits.slice(),events:g.events.slice(),errors:(window.__arenaForgeTickErrors||0)-g.errors};}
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
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.m11QA,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 assert.equal(await page.evaluate(()=>window.m11QA.start()),true);
 if(low||process.env.EXPECT==='1'||process.env.HIGH==='1')await page.evaluate(low=>window.m11QA.fxmode(low),low);
 const results=[];
 for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]) {
  if(width!==740||lane!==0)continue;
  await page.setViewportSize({width,height:360});await page.waitForFunction(()=>window.m11QA.ready());
  for(const team of ['ally','enemy'])for(const soft of [true,false]){
    if(low&&(!soft||width!==740))continue;
    if(process.env.SINGLE==='1'&&(lane!==0||team!=='ally'||!soft))continue;
    const label=[width,team,lane,soft?'same':'swap'].join('-');
    const init=await page.evaluate(({team,lane,soft,variant})=>window.m11QA.set(team,lane,soft,variant),{team,lane,soft,variant});
    const trace=[],seen=new Set(),movie=process.env.RECORD==='1'&&((lane===1&&width===800)||(lane===0&&width===740)),dir=path.join(out,'motion',label);
    if(movie)fs.mkdirSync(dir,{recursive:true});
    for(let i=0;i<(variant?35:180);i++){
      const t=await page.evaluate(()=>window.m11QA.step());trace.push(t);
      if(movie&&i<72)fs.writeFileSync(path.join(dir,String(i).padStart(4,'0')+'.jpg'),Buffer.from(await page.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.94).split(',')[1]),'base64'));
      const k=i===0?'start':t.hits.length?(t.t-t.hits[0].t<.05?'impact':t.t-t.hits[0].t>.15&&t.t-t.hits[0].t<.29?'recover':null):t.p===1&&t.prog>.45?'wind':null;
      if(false){seen.add(k);await page.screenshot({path:path.join(out,label+'-'+k+'.png'),timeout:20000});}
      if(i>=68)break;
    }
    const last=trace.at(-1),hits=last.hits;results.push({label,init,trace,errors:errors.slice()});
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    assert.deepEqual(errors,[]);assert.ok(trace.every(x=>x.errors===0));
    if(soft&&!variant){
      assert.equal(hits.length,1,label+' counter once');
      assert.ok(hits[0].before>hits[0].after&&Math.abs(hits[0].n-init.atk*.9)<.001);
      assert.ok(trace.some(t=>t.dr===.4)&&last.events.length===1);
    }else if(!soft){
      assert.equal(hits.length,0,label+' ranged never triggers counter');
      assert.ok(last.normal.length>=2&&last.normal.every(h=>h.before-h.after===18),label+' normal staff damage');
    }else if(variant==='dead')assert.equal(hits.length,0,label+' dead only target');
    if(process.env.EXPECT==='1'&&!variant){
      if(soft){
        const f=trace.find(z=>z.hits.length);
        assert.ok(f.pose?.[8]>.92);
        assert.equal(f.seals.filter(s=>s[5]).length,low?0:1);
      }else{
        assert.ok(!trace.some(t=>t.seals.some(e=>e[5])));
        const attacks=trace.filter((t,i)=>t.normal.length>(trace[i-1]?.normal.length||0));
        assert.ok(attacks.every(t=>t.pose?.[8]>.92&& (low?!t.edge:!!t.edge&&t.edge.t===t.t)));
      }
    }
    console.log(label,JSON.stringify({rig:init.rig,kn:init.kn,atlas:init.atlas,hits,last:trace.at(-1).normal,incoming:last.incoming,dr:trace.filter(t=>t.dr).length}));

  }
 }
 assert.equal(results.length,4);const top=results.filter(x=>x.label.split('-')[2]==='0');
 
 console.log('upper overlap',top.reduce((n,x)=>n+x.trace.filter(t=>t.overlap>0).length,0));
 console.log('M11_REAL_ENGINE_PASS');
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
