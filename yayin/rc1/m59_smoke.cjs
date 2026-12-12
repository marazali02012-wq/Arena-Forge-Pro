'use strict';
// 59-minion smoke on the real engine: per type, both teams, three lanes, native attack/special/death/grave paths.
const fs=require('fs'),{createServer}=require('http'),{chromium}=require('playwright');
const [file,out,width='800',team='ally',stepsArg='900']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.__m59=(()=>{const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 return {run:(team,steps)=>new Promise(resolve=>{
  stop();let x=97;Math.random=()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296};
  window.__AF321_FORCE_2D=true;window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
  try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}
  stop();const types=PREP_HERO_TYPES.slice();const foes=['af37_kilicli_asker','af37_orman_okcu'];const res=[];let ti=0,uid=9000,TS=performance.now();
  const oldEnd=endGame;const ends=[];endGame=function(v,why){ends.push({t:+elapsed.toFixed(2),v,why:String(why||'').slice(0,80),a:typeof allySharedHP!=='undefined'?Math.round(allySharedHP):null,e:typeof enemySharedHP!=='undefined'?Math.round(enemySharedHP):null});return oldEnd.apply(this,arguments)};
  const oldAttack=attack;attack=function(u,t){const r=oldAttack.apply(this,arguments);if(r!==false&&u&&u.__m59)u.__m59.atk++;return r};
  const mk=(type,tm,lane,xx,mark)=>{const s=heroStats(type),dir=tm==='ally'?1:-1;const u={uid:uid++,team:tm,lane,x:xx,hp:s.hp,maxHp:s.hp,atk:s.atk,power:s.power,speed:dir*s.speed,mass:s.mass,cd:.3,attackPeriod:s.period,phase:lane*.3,heroType:type,level:s.level,isRoster:true,isHero:false,facingDir:dir,dots:{}};if(mark)u.__m59=mark;units.push(u);try{af264Start(u)}catch(_){};return u};
  const errs0=()=>(window.__arenaForgeTickErrors||0)+(window.__afDrawErrors||0);
  function next(){
   if(ti>=types.length){attack=oldAttack;endGame=oldEnd;stop();resolve(res);return}
   const T=types[ti++];units=[];fallenUnits=[];af323Shots=[];af323Resolved=[];try{af285ResetBattleEffects()}catch(_){}
   if(playing){try{oldEnd(false,'m59-reset',{suppressRewards:true})}catch(_){};playing=false}
   try{window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();units=[];fallenUnits=[];
   for(let i=0;i<3;i++){enemyHP[i]=Math.max(enemyHP[i],30000);allyTowerHP[i]=Math.max(allyTowerHP[i],30000)}
   try{allySharedHP=39819;enemySharedHP=39819;}catch(_){}
   const mark={atk:0,spec:0,drawn:0,graves:0};const opp=team==='ally'?'enemy':'ally';
   const mine=[0,1,2].map(l=>mk(T,team,l,team==='ally'?.40:.60,mark));
   [0,1,2].forEach(l=>foes.forEach((f,k)=>mk(f,opp,l,team==='ally'?.58+k*.04:.42-k*.04,null)));
   const oppHp0=units.filter(u=>u.team===opp).reduce((s,u)=>s+u.hp,0);const e0=errs0();let step=0,was=new WeakMap(),sawGrave=0;last=TS;lastPresentedFrame=TS;
   battlePaused=false;
   const loop=()=>{for(let j=0;j<60&&step<steps;j++,step++){TS+=40;try{tick(TS)}catch(e){mark.thrown=(mark.thrown||'')+String(e).slice(0,80)}stop();
     for(const u of mine){if(u._vis)mark.drawn=1;const S=u._af285S|0;if(S&&!was.get(u))mark.spec++;was.set(u,!!S)}
     sawGrave=Math.max(sawGrave,fallenUnits.filter(f=>f.grave&&(f.heroType===T||f.graveId===T)).length);
     if(!playing)break;if(step>60&&(mine.every(u=>u.hp<=0||!units.includes(u))||!units.some(u=>u.team===opp&&u.hp>0)))break;}
    if(step<steps&&playing&&!(step>60&&(mine.every(u=>u.hp<=0||!units.includes(u))||!units.some(u=>u.team===opp&&u.hp>0))))return setTimeout(loop,0);
    for(let k=0;k<6;k++){TS+=40;try{tick(TS)}catch(_){}stop();sawGrave=Math.max(sawGrave,fallenUnits.filter(f=>f.grave&&(f.heroType===T||f.graveId===T)).length)}
    const oppHp=units.filter(u=>u.team===opp&&u.hp>0).reduce((s,u)=>s+u.hp,0);
    res.push({type:T,team,steps:step,el:+elapsed.toFixed(2),paused:battlePaused,pl:playing,xs:mine.map(u=>+u.x.toFixed(3)),fx:units.filter(u=>u.team===opp).map(u=>+u.x.toFixed(3)).slice(0,6),ends:ends.splice(0),attacks:mark.atk,specials:mark.spec,drawn:!!mark.drawn,dealt:Math.round(oppHp0-oppHp),dead:mine.filter(u=>u.hp<=0||!units.includes(u)).length,graves:sawGrave,errors:errs0()-e0,thrown:mark.thrown||null,ended:!playing});
    setTimeout(next,0)};
   loop();
  }
  next();
 })};})();`.replace("steps","steps");
(async()=>{const src=fs.readFileSync(file,'utf8');if(src.split(marker).length!==2)throw Error('marker');const page=src.replace(marker,probe.split("steps").join('steps')+marker);
 const s=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(page)});await new Promise(r=>s.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']});const p=await b.newPage({viewport:{width:+width,height:360}});const pe=[];
 p.on('pageerror',e=>pe.push(String(e).slice(0,200)));
 await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:false,sound:false,music:false}))});
 await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());if(p.routeWebSocket)await p.routeWebSocket(/.*/,w=>w.close());
 await p.goto('http://127.0.0.1:'+s.address().port,{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.__m59,null,{timeout:120000});
 const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
 const r=await p.evaluate(([t,n])=>__m59.run(t,n),[team,+stepsArg]);fs.writeFileSync(out,JSON.stringify({file,width,team,pageErrors:pe,r},null,1));
 const bad=r.filter(x=>!x.drawn||(!x.attacks&&!x.specials)||x.errors||x.thrown);console.log(JSON.stringify({types:r.length,pageErrors:pe.length,bad:bad.map(x=>x.type+':'+[x.drawn?'':'nodraw',x.attacks||x.specials?'':'noaction',x.errors?'err'+x.errors:'',x.thrown?'thrown':''].join('')),noDeath:r.filter(x=>!x.dead).length,graves:r.filter(x=>x.graves>0).length}));
 await b.close();s.close()})().catch(e=>{console.error(e);process.exit(1)});
