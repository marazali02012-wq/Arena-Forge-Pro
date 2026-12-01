'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const out=process.argv[2];assert.ok(out);fs.mkdirSync(out,{recursive:true});
const html=fs.readFileSync('app/src/main/assets/www/index.html','utf8');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(html.split(marker).length,2);
const source=fs.readFileSync('test/v310-m01-opposed.cjs','utf8'),bt=String.fromCharCode(96);
const original=source.split('const probe = '+bt+'\n')[1].split('\n'+bt+';\nconst html=base.replace(marker,probe+marker);')[0];
const anchor='    duelSetup(lane){';assert.equal(original.split(anchor).length,2);
const extra=String.raw`
    spellSetup(lane,slot){
      window.__afSeed=0x310001;this.begin();af285ResetBattleEffects();elapsed=10;enemyClock=0;eventClock=0;af330State=0x310001;
      if(af316Raf)cancelAnimationFrame(af316Raf);
      // Current AF332 hero system deliberately has no on-field commander.
      if(!af327S||af327S.abil?.length!==2)throw Error('real spell side missing');
      const expected=['ru_lava','ru_spirit'];
      if(af327S.abil[slot].sp.id!==expected[slot])throw Error('unexpected default spell '+af327S.abil[slot].sp.id);
      units=[];
      af327S.armed=-1;af327S.abil[slot].cd=0;af327S.events=[];af327S.fx=[];
      const targets=[];
      for(let l=0;l<3;l++)for(const team of ['ally','enemy']){
        const u=make('af37_kilicli_asker',team,.62,l,100+l*2+(team==='enemy'?1:0));
        u.hp=u.maxHp=1000;u.speed=0;u.cd=1e6;u._af285R=Infinity;units.push(u);targets.push(u);
      }
      groupAudit={targets,slot,lane,initialGold:gold,initialCasts:af327S.casts,ev:null};
      updateHUD();draw(.016);
      const r=canvas.getBoundingClientRect(),x=laneX(.62);
      return {x:r.left+x*r.width/W,y:r.top+laneY(lane,x)*r.height/H,id:expected[slot],gold,cd:af327S.abil[slot].sp.cd};
    },
    spellState(){
      const g=groupAudit,ev=af327S.events.find(e=>e.slot===g.slot&&!e.sub);
      if(ev)g.ev=ev;
      return {armed:af327S.armed,casts:af327S.casts-g.initialCasts,gold,cd:af327S.abil[g.slot].cd,event: g.ev?{id:g.ev.sp.id,lane:g.ev.lane,x:g.ev.x,done:!!g.ev.done,hits:g.ev.hits,dealt:g.ev.dealt}:null,
        targets:g.targets.map(u=>({team:u.team,lane:u.lane,hp:u.hp,buff:u.buffDamage||1,buffUntil:u.buffUntil||0}))};
    },
    spellAdvance(){
      elapsed+=.04;af327TickSide(af327S,.04);draw(.016);return this.spellState();
    },
    spellEnd(){groupAudit=null;playing=false;},
`;
const pageHtml=html.replace(marker,original.replace(anchor,extra+anchor)+marker);
const server=createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(pageHtml);});
async function main(){
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const browser=await chromium.launch({args:['--no-sandbox']});const cases=[],errors=[];
 try{
  const page=await browser.newPage({viewport:{width:800,height:360},hasTouch:true});
  page.on('pageerror',e=>errors.push(String(e)));page.on('console',m=>{if(/yetenek çözümlenemedi|büyü çözümlenemedi|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text());});
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310AbilityAudit,{},{timeout:60000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.tap({timeout:30000});await guest.waitFor({state:'hidden',timeout:30000});
  const cdp=await page.context().newCDPSession(page),touch=(type,touchPoints)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints});
  for(const width of [800,740]){
   await page.setViewportSize({width,height:360});
   for(const lane of [0,1,2])for(const slot of [0,1])for(const method of ['tap','drag']){
    const label=[width,lane,slot,method].join('-');
    const init=await page.evaluate(({lane,slot})=>window.af310AbilityAudit.spellSetup(lane,slot),{lane,slot});
    await page.waitForFunction(()=>window.af310AbilityAudit.sceneReady(),{},{timeout:45000});
    const btn=page.locator(slot?'#skill2':'#skill'),r=await btn.boundingBox();assert.ok(r);
    if(method==='tap'){
     await btn.tap();
     const armed=await page.evaluate(()=>window.af310AbilityAudit.spellState());assert.equal(armed.armed,slot,'arm '+label);
     await page.touchscreen.tap(init.x,init.y);
    }else{
     const x=r.x+r.width/2,y=r.y+r.height/2;
     await touch('touchStart',[{x,y,id:1}]);
     for(let j=1;j<=8;j++)await touch('touchMove',[{x:x+(init.x-x)*j/8,y:y+(init.y-y)*j/8,id:1}]);
     await touch('touchEnd',[]);
    }
    const cast=await page.evaluate(()=>window.af310AbilityAudit.spellState());
    const record={label,init,cast};cases.push(record);fs.writeFileSync(out+'/spell-results.json',JSON.stringify(cases,null,2));
    assert.equal(cast.casts,1,label);assert.equal(cast.armed,-1,label);assert.equal(cast.gold,init.gold,label);
    assert.equal(cast.event?.id,init.id,label);assert.equal(cast.event?.lane,lane,label);
    assert.ok(cast.cd>0,label);
    if(slot===0)assert.ok(Math.abs(cast.event.x-.62)<.02,label);
    await page.screenshot({path:out+'/'+label+'-cast.png'});
    let resolved;
    for(let i=0;i<30;i++)resolved=await page.evaluate(()=>window.af310AbilityAudit.spellAdvance());
    record.resolved=resolved;fs.writeFileSync(out+'/spell-results.json',JSON.stringify(cases,null,2));
    assert.ok(resolved.event.done,label);
    for(const t of resolved.targets){
     if(slot===0){assert.equal(t.hp<1000,t.team==='enemy'&&t.lane===lane,label+' '+JSON.stringify(t));}
     else{assert.equal(t.buff>1,t.team==='ally'&&t.lane===lane,label+' '+JSON.stringify(t));assert.equal(t.hp,1000,label);}
    }
    assert.equal(resolved.casts,1,label);assert.equal(resolved.gold,init.gold,label);
    await page.screenshot({path:out+'/'+label+'-resolved.png'});
    // No second cast while the same spell is cooling down.
    // The actual cooldown button advertises aria-disabled; locator.tap waits
    // for enabled and never sends a touch. Use physical touchscreen coordinates.
    assert.equal(await btn.getAttribute('aria-disabled'),'true',label+' cooldown accessibility');
    const cooling=await btn.boundingBox();assert.ok(cooling);
    await page.touchscreen.tap(cooling.x+cooling.width/2,cooling.y+cooling.height/2);
    const blocked=await page.evaluate(()=>window.af310AbilityAudit.spellState());
    assert.equal(blocked.armed,-1,label);assert.equal(blocked.casts,1,label);
    await page.evaluate(()=>window.af310AbilityAudit.spellEnd());
    console.log('spell acceptance '+label);
   }
  }
  assert.equal(cases.length,24);assert.deepEqual(errors,[]);
 }finally{fs.writeFileSync(out+'/errors.json',JSON.stringify(errors));await browser.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
