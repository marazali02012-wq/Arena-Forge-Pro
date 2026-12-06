'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,n,dashes,onset,geom,cinders;
 const paint=ctx.drawImage,dash=ctx.setLineDash,real=draw;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&typeof afV310WaveAtlas!=='undefined'&&a[0]===afV310WaveAtlas){n++;geom.push([a[1],...a.slice(-4),this.globalAlpha]);}
  else if(g&&a[0]===afV310CinderAtlas)cinders++;
  else if(g&&typeof a[0]?.src==='string'&&a[0].src.startsWith('data:image/webp;base64,UklGRipZAABXRUJQVlA4WAoAAAAQAAAA/wIAXwAAQUxQSJMk'))onset++;
  return paint.apply(this,a);
 };
 ctx.setLineDash=function(a){if(g&&a.length===2&&a[0]===6&&a[1]===5)dashes++;return dash.call(this,a);};
 function unit(uid,team,lane,x){
  const type='af37_kilicli_asker',h=heroStats(type);
  return {uid,team,heroType:type,lane,x,hp:700,maxHp:700,level:1,isRoster:true,speed:0,cd:1e5,
   attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:elapsed,showLabelUntil:0,
   facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady&&
   (typeof afV310WaveAtlas==='undefined'||afV310WaveAtlas.complete);},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const make=(t)=>af332MakeSide(t,'ruul',12,t==='enemy'?{abil:2,lv:12}:null,['ru_wave'],{ru_wave:lv});
   const foe=team==='ally'?'enemy':'ally',side=make(team),other=make(foe);
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const pos=d=>team==='ally'?d:1-d,rr=lv>=4?.38:.28;
   const t=unit(1,foe,lane,pos(.15)),out=unit(2,foe,lane,pos(rr+(mode==='dual'?.045:.002))),otherLane=unit(3,foe,(lane+2)%3,pos(.15)),
    border=unit(4,foe,lane,pos(rr)),friend=unit(5,team,lane,pos(.267)),replace=unit(6,foe,lane,pos(.095)),
    far=unit(7,foe,lane,pos(.72)),dual=unit(8,team,(lane+1)%3,1-pos(.14));
   // draw() sorts units in place; preserve the identity order of observed targets.
   const tracked=[t,out,otherLane,border,friend,replace,far,dual];units=tracked.slice(0,mode==='dual'?8:7);
   const power=(lv===7?9:5)*af327SpellMul(side.type,0,side)*af332Mods(side).dmg;
   if(mode==='mixed'){
    af327AddDot(t,power+10,4,'burn',team,'qa-older-stronger');
    af327AddDot(border,power,1,'burn',team,'qa-older-equal');
    af327AddDot(replace,power-1,5,'burn',team,'qa-older-weaker');
   }
   if(mode==='lethal')replace.hp=1;
   const errors=window.__arenaForgeTickErrors||0;side.abil[0].cd=other.abil[0].cd=0;
   const cast=af327Cast(0,lane,.83,side);
   g={team,lane,mode,side,other,tracked,power,errors,idx:0};
   draw(.016);last=performance.now();lastPresentedFrame=last;
   return {cast,W,H,low:LOW_POWER_DEVICE,atlas:typeof afV310WaveAtlas==='undefined'?0:afV310WaveAtlas.naturalWidth};
  },
  step(full=false){
   const i=g.idx++;g.draw=full||i<13||i%16===0||[24,25,32,33,73,74,75,76,81,82,106,107,108,109].includes(i);
   n=dashes=onset=cinders=0;geom=[];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(g.mode==='dual'&&i===24)af327Cast(0,(g.lane+1)%3,.1,g.other);
   if(g.mode==='mixed'&&i===25)af327AddDot(g.tracked[5],g.power+17,4,'burn',g.team,'qa-later-stronger');
   if(g.mode==='extend'&&i===24)af327AddDot(g.tracked[0],g.power,6,'burn',g.team,'qa-equal-extends');
   tick(last+40);stop();
   const burns=g.tracked.map(u=>{const d=u.dots.burn;return d?[d.dps,d.until,d.acc,d.tick,d.key??null,d.team]:null});
   return {now:elapsed,burns,render:g.draw,stamps:n,cinders,onset,geom,hp:g.tracked.map(u=>u.hp),
    state:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0]),portal:[allySharedHP,enemySharedHP],
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],
    casts:[af327S.casts,af327E.casts],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,full){return Array.from({length:n},()=>this.step(full));},
  frame(){return ctx.canvas.toDataURL('image/png').split(',')[1];}
 };
})();\n`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const page=src.replace(marker,probe+marker),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  p.setDefaultTimeout(120000);
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());
  const cases=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
  cases.push(['ally',1,4,800,'dual'],['enemy',0,7,740,'mixed'],['ally',2,4,740,'lethal'],['enemy',1,1,800,'extend']);
  const rows=[];
  for(const [team,lane,lv,width,mode] of cases){
   const key=[team,lane,lv,width,mode].join('-');
   if(process.env.ONLY&&!key.startsWith(process.env.ONLY))continue;
   if(process.env.SELECT&&!new RegExp(process.env.SELECT).test(key))continue;
   await p.setViewportSize({width,height:360});
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);assert.equal(pre.low,low);assert.equal(pre.W,width);assert.ok(pre.cast);
   assert.equal(pre.atlas,changed&&!process.env.BROKEN?960:0);
   const shots=record&&(process.env.CAPTURE?new RegExp(process.env.CAPTURE).test(key):(mode==='dual'||key==='ally-1-4-740-plain'))?Array.from({length:66},(_,i)=>i*2):[];
   if(shots.length)await p.evaluate(()=>dotQA.__dense=true);else await p.evaluate(()=>dotQA.__dense=false);
   let tr=[],idx=0;
   for(const stop of [...shots,191]){
    tr.push(...await p.evaluate(n=>dotQA.steps(n,!!dotQA.__dense),stop+1-idx));idx=stop+1;
    if(stop!==191)fs.writeFileSync(path.join(out,key+'-'+stop+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
   }
   assert.equal(tr.at(-1).errors,0);
   const after=tr.find(r=>r.hp[0]<700);assert.ok(after);
   const final=tr.at(-1).hp;
   assert.equal(tr[0].stamps,0);assert.equal(final[1],700,key+' outside enemy');assert.equal(final[2],700,key+' other lane');
   assert.equal(final[4],700);assert.equal(final[6],700);
   assert.ok(final[0]<after.hp[0]);assert.ok(final[3]<700);
   assert.equal(!!(final[5]===0),mode==='lethal');
   assert.equal(final[7]<700,mode==='dual');
   assert.ok(tr.some(r=>r.onset>0));
   const born=after.now, dur=(lv===7?4:3);
   const secondBorn=tr.find(r=>r.hp[7]<700)?.now??Infinity;
   for(const r of tr){
    if(r.render){
     const active=i=>r.hp[i]>0&&r.burns[i]?.[1]>r.now;
     const expectation=[0,3,5].filter(active).filter(i=>r.now>=born&&r.now<born+dur)
      .filter(i=>mode!=='mixed'||(i===5&&r.burns[5]?.[4]===null)).length+
      (active(7)&&r.now>=secondBorn&&r.now<secondBorn+dur?1:0);
     const w=changed&&!process.env.BROKEN?expectation:0;
     assert.equal(r.stamps,w,JSON.stringify({key,r,expectation}));
     assert.equal(r.cinders,w===0?([0,3,5,7].filter(active).length):([0,3,5,7].filter(active).length-w));
     for(const [sx,x,y,width,height,alpha] of r.geom){
      assert.equal(sx%96,0);assert.ok(sx>=0&&sx<=864&&y<0&&Math.abs(x+width*.47)<1e-8&&width>=38&&width<=57&&alpha>0&&alpha<=.94);
      assert.ok(Math.abs(height-width*80/96)<1e-8);
     }
    }
    assert.deepEqual(r.portal,tr[0].portal);
   }
   rows.push({key,pre,tr});fs.writeFileSync(path.join(out,'partial.json'),JSON.stringify({low,rows}));console.log(key,JSON.stringify(tr.at(-1).hp));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

