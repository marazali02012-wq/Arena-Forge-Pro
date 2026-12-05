'use strict';
// Controlled real-engine baseline, no modifications to the tank.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='tank-evidence',variant]=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310TankQA=(()=>{
 let id='af37_agir_zirhli',g=null;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const dmg=af285Dmg;
 af285Dmg=function(u,v,amount,...args){const before=v.hp,ret=dmg.call(this,u,v,amount,...args);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,before,after:v.hp,t:elapsed,amount});return ret;};
 function make(card,team,lane,x,uid){
   const s=heroStats(card),hp=uid===1||uid===6?s.hp:10000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
     phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
     facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function pdraw(u){const t=u._af321;return {attack:t?.tau??null,eng:!!u._afEng,stun:(u.stunUntil||0)>elapsed,hits:u._afHits||0,foot:t?.P?.ft??null};}
 function status(u){return {uid:u.uid,x:u.x,hp:u.hp,dr:u.dr||0,drUntil:u.drUntil||0,absorb:u.absorb||0,absorbUntil:u.absorbUntil||0};}
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,mode='walk',card='af37_kilicli_asker'){id=card;
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;let q=0x310002;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=mode==='walk'?(team==='ally'?.25:.75):.5;
    const actor=make(id,team,lane,x,1);
    const targets=[.032,.050,.069,.080].map((d,i)=>make('af37_kilicli_asker',foe,lane,x+dir*d,i+2));
    const ally=make('af37_kilicli_asker',team,lane,x-dir*.09,6);
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.05,7);
    if(mode==='walk'){actor.speed=heroStats(id).speed;actor.cd=0;actor._af285R=Infinity;targets[0].x=x+dir*.34;}
    if(mode==='shield'){targets[0].absorb=999;targets[0].absorbUntil=25;}
    if(mode==='kill')targets[0].hp=1;
    units=mode==='walk'?[actor,targets[0]]:[actor,...targets,ally,other];g={actor,targets,ally,other,mode,hits:[],errors:window.__arenaForgeTickErrors||0};
    g.walkSpeed=actor.speed;actor.speed=0;g.step=0;draw(.016);
    last=performance.now();lastPresentedFrame=last;return {actor:status(actor),ally:status(ally),targets:targets.map(status),other:status(other)};
  },
  step(){stop();enemyClock=0;eventClock=0;if(g.mode==='walk'&&g.step++===4)g.actor.speed=g.walkSpeed;
    if(g.mode==='cancel'&&g.actor._af285S===1&&!g.cancelled){g.actor.stunUntil=elapsed+12;g.cancelled=true;}
    tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u),f=af285Fx.find(f=>f.card===id&&f.k==='steel_slam');
    const st=u._af321,tip=st?.K&&st?.V?AF321.tipPoint(st.K,st.M,st.V):null;
    const tipReach=tip&&u._vis?Math.abs(tip[0]-u._vis.x)/u._vis.px:null;
    const q=st?.P?.m02Guard;let shieldGrip=null,plateAngle=null;
    if(q&&st.K.rig.shd){const S=st.K.rig.shd.h,b=S==='R'?12:11,k=S==='R'?6:4,h=st.K.rig['h'+S],M=st.M;
      const ax=(o)=>[M[o]*h[0]+M[o+2]*h[1]+M[o+4],M[o+1]*h[0]+M[o+3]*h[1]+M[o+5]];
      const a=ax(b*6),c=ax(k*6);shieldGrip=Math.hypot(a[0]-c[0],a[1]-c[1]);plateAngle=Math.atan2(M[b*6+1],M[b*6]);
    }
    const victimReacts=g.targets.map(v=>v.hp>0&&v._af321?.P?.m02React||false);
    const soil=st?.K&&st.M&&st.V?['L','R'].map((s,i)=>{
      const M=st.M,V=st.V,h=st.K.rig['f'+s],o=(8+i*2)*6;
      const px=M[o]*h[0]+M[o+2]*h[1]+M[o+4],py=M[o+1]*h[0]+M[o+3]*h[1]+M[o+5];
      return [V[0]*px+V[2]*py+V[4],V[1]*px+V[3]*py+V[5]];
    }):null;
    return {soil,hasPose:!!st?.hasPose,draw:pdraw(u),px:st?.V?.[0]??null,scaleY:st?.V?.[3]??null,weight:st?.wW??null,phaseWalk:st?.p??null,sf:st?.sf??null,
      renderedX:u._vis?.x??null,laneX:laneX(u.x),renderY:u._vis?.y??null,groundY:laneY(u.lane,laneX(u.x)),tipReach,guard:q??null,shieldGrip,plateAngle,victimReacts,fallen:fallenUnits.length,t:elapsed,phase:P?.s||0,p:P?.p||0,ward:u._af285Ward||0,
      event:f?{t:f.t0,life:f.life,x0:f.x0,x1:f.x1}:null,hits:g.hits.slice(),actor:status(u),ally:status(g.ally),
      targets:g.targets.map(status),other:status(g.other),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n){return Array.from({length:n},()=>this.step());},
  end(){stop();g=null;playing=false;}
 };
})();
`;
async function main(){
 const s=fs.readFileSync(html,'utf8');assert.equal(s.split(marker).length,2);
 const pageHtml=s.replace(marker,probe+marker);
 const server=createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(pageHtml);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;const results=[];
 try{
  browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310TankQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310TankQA.begin());await page.waitForFunction(()=>window.af310TankQA.ready(),{},{timeout:60000});
  for(const card of ['af37_kilicli_asker','af37_agir_zirhli'])for(const team of ['ally','enemy'])for(const lane of [0,1,2]){
    const width=lane===2?800:740;
    await page.setViewportSize({width,height:360});await page.waitForFunction(()=>af310TankQA.ready());
    const mode='walk',init=await page.evaluate(a=>window.af310TankQA.setup(...a),[team,lane,mode,card]),count=135,trace=[];
    const record=lane===1;const dir=path.join(out,'motion',card,team);if(record)fs.mkdirSync(dir,{recursive:true});
    if(record){
     for(let i=0;i<90;i++){
       trace.push(await page.evaluate(()=>window.af310TankQA.step()));
       if(i%2===0)fs.writeFileSync(path.join(dir,String(i/2).padStart(4,'0')+'.jpg'),Buffer.from(await page.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.91).split(',')[1]),'base64'));
     }
     trace.push(...await page.evaluate(n=>af310TankQA.steps(n),count-90));
    }else trace.push(...await page.evaluate(n=>af310TankQA.steps(n),count));
    results.push({team,mode,card,width,lane,trace,init});
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results));
    console.log(card,team,lane,trace.at(-1).draw.hits);
  }
  assert.deepEqual(errors,[]);fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results));
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
