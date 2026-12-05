'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [base,candidate,out='sword-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});

const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310SwordQA=(()=>{
  const id='af37_kilicli_asker';
  let g=null;
  const stroke=CanvasRenderingContext2D.prototype.stroke;
  CanvasRenderingContext2D.prototype.stroke=function(...args){
    const result=stroke.apply(this,args);
    if(g&&this.strokeStyle==='#ffb23b')g.goldStrokes++;
    return result;
  };
  const originalDmg=af285Dmg,originalHit=af323ApplyHit;
  af285Dmg=function(u,v,amount,...args){
    const before=v.hp,ret=originalDmg.call(this,u,v,amount,...args);
    if(g&&g.squad.includes(u))g.hits.push({kind:'skill',actor:g.squad.indexOf(u),time:elapsed,before,after:v.hp});
    return ret;
  };
  af323ApplyHit=function(u,v,...args){
    const before=v.hp,ret=originalHit.call(this,u,v,...args);
    if(g&&g.squad.includes(u))g.hits.push({kind:'basic',actor:g.squad.indexOf(u),time:elapsed,before,after:v.hp});
    return ret;
  };
  const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
  return {
    begin(){
      window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
      try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
      stop();if(!playing)throw Error('no engine');
    },
    ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
    setup(team,lane){
      stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
      enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;
      af330State=0x310001;af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
      const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally';
      const xs=af214SquadPlacement(id,lane,team==='ally'?.25:.75,team);
      if(!xs||xs.length!==2)throw Error('real sword squad placement failed');
      const s=heroStats(id),squad=af214SpawnSquad(id,team,lane,xs,s,s.level);
      // Keep the real squad and normal attack logic. Only the target is a durable dummy.
      const t=heroStats('af37_agir_zirhli'),target={uid:900,team:foe,lane,x:team==='ally'?.58:.42,hp:10000,maxHp:10000,
        speed:0,atk:t.atk,mass:t.mass,power:t.power,cd:1e6,attackPeriod:t.period,phase:0,
        heroType:'af37_agir_zirhli',level:t.level,isRoster:true,isHero:false,dots:{},_af285R:Infinity};
      units.push(target);
      squad[0]._af285R=10;squad[1]._af285R=Infinity;
      g={squad,target,hits:[],events:[],goldStrokes:0,errors:window.__arenaForgeTickErrors||0};
      last=performance.now();lastPresentedFrame=last;
      return {xs,stats:{hp:s.hp,atk:s.atk},squad:squad.map(u=>({hp:u.hp,atk:u.atk,x:u.x})),target:target.x};
    },
    step(){
      stop();enemyClock=0;eventClock=0;tick(last+40);stop();
      for(const f of af285Fx.filter(f=>f.card===id&&f.k==='bone_wall'))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,t:f.t0,life:f.life,x:f.x0});
      return {t:elapsed,hp:g.target.hp,positions:g.squad.map(u=>u.x),hits:g.hits.slice(),events:g.events.slice(),goldStrokes:g.goldStrokes,
        phases:g.squad.map(u=>u._af285S||0),
        grips:g.squad.map(u=>{const st=u._af321,p=st?.P?.m01Grip;if(!p)return null;const {M,K}=st;
          const a=K.rig.hL,b=K.rig.hR;
          const bone=(i,v)=>[M[i]*v[0]+M[i+2]*v[1]+M[i+4],M[i+1]*v[0]+M[i+3]*v[1]+M[i+5]];
          const r=bone(11*6,a),l=bone(4*6,a),y=bone(6*6,b),theta=st.P.phi[0]*Math.PI/180;
          return {weight:p[6],gap:Math.hypot(y[0]-l[0]+10*Math.cos(theta),y[1]-l[1]+10*Math.sin(theta)),theta,lean:st.P.ch};}),
        vis:g.squad.map(u=>u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null),
        errors:(window.__arenaForgeTickErrors||0)-g.errors};
    },
    ticks(n){let row;while(n-->0)row=this.step();return row;},
    extra(kind){
      const setup=this.setup('ally',1);
      if(kind==='solo'){
        units=units.filter(u=>u!==g.squad[1]);g.squad.length=1;
      }
      const phases=[],ids=[];let last=0,lastCount=0;
      for(let i=0;i<430;i++){
        const s=this.step(),owner=g.squad[0],count=owner._af285N||0;
        if(count>lastCount){ids.push(s.t);lastCount=count;}
        const f=s.phases[0];if(f!==last)phases.push(f);last=f;
      }
      return {starts:ids, phases, hits:g.hits.filter(h=>h.kind==='skill'&&h.after<h.before),errors:(window.__arenaForgeTickErrors||0)-g.errors};
    },
    end(){stop();g=null;playing=false;}
  };
})();
`;
function prepare(p){const s=fs.readFileSync(p,'utf8');assert.equal(s.split(marker).length,2);return s.replace(marker,probe+marker);}
async function main(){
 const variants={base:prepare(base),candidate:prepare(candidate)};
 const server=createServer((req,res)=>{const s=variants[req.url.slice(1)];if(!s){res.writeHead(404);return res.end();}res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(s);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;const results={};
 try{
  browser=await chromium.launch({executablePath: process.env.B, args:['--no-sandbox','--disable-dev-shm-usage']});
  for(const variant of ['base','candidate']){
   const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
   page.on('pageerror',e=>errors.push(String(e)));
   page.on('console',m=>{if(/\[AF285\].*(etki|hata)|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text());});
   await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
   await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
   await page.goto('http://127.0.0.1:'+server.address().port+'/'+variant,{waitUntil:'load',timeout:120000});
   await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310SwordQA,{},{timeout:90000});
   const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
   await page.evaluate(()=>window.af310SwordQA.begin());await page.waitForFunction(()=>window.af310SwordQA.ready(),{},{timeout:60000});
   results[variant]=[];
   for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
    await page.setViewportSize({width,height:360});
    for(const team of ['ally','enemy']){
     const label=variant+'-'+width+'-'+team+'-'+lane;
     const init=await page.evaluate(({team,lane})=>window.af310SwordQA.setup(team,lane),{team,lane});
     const trace=[];let lastHits=0,lastEvents=0,firstWind=false;
     const motion=width===740&&lane===1;
     const motionDir=path.join(out,'motion',variant,team);
     if(motion)fs.mkdirSync(motionDir,{recursive:true});
     for(let i=0;i<280;i++){
      const row=await page.evaluate(()=>window.af310SwordQA.step());trace.push(row);
      if(motion&&(row.phases[0]||row.phases[1]||row.events.length&&row.t<row.events.at(-1).t+.24))
       await page.screenshot({path:path.join(motionDir,String(i).padStart(4,'0')+'.png'),timeout:20000,clip:{x:260,y:66,width:220,height:108}});

      let name=null;
      if(i===0)name='start';
      else if(row.events.length>lastEvents)name='skill-'+row.events.length;
      else if(row.hits.length>lastHits&&lastHits===0)name='first-hit';
      else if(!firstWind&&row.phases.some(x=>x===1)){firstWind=true;name='wind';}
      if(name)await page.screenshot({path:path.join(out,label+'-'+name+'.png'),timeout:20000});
      lastEvents=row.events.length;lastHits=row.hits.length;
      if(lastEvents>=2&&row.hits.some(h=>h.kind==='basic'&&h.after<h.before)&&row.t>row.events.at(-1).t+.36)break;
     }
     const rec={label,init,trace,errors:errors.slice()};results[variant].push(rec);
     fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
     console.log(label,JSON.stringify({hits:trace.at(-1).hits,events:trace.at(-1).events,errors}));
    }
   }
   const repeat=await page.evaluate(()=>[window.af310SwordQA.extra('repeat'),window.af310SwordQA.extra('solo')]);
   fs.writeFileSync(path.join(out,variant+'-repeat.json'),JSON.stringify(repeat,null,2));
   assert.ok(repeat[0].starts.length>=2,JSON.stringify(repeat[0]));
   assert.ok(repeat[0].starts.every((t,i,a)=>!i||t-a[i-1]>=4.699));
   assert.equal(repeat[1].starts.length,0,'solo must not cast');
   assert.equal(repeat[1].hits.length,0);
   assert.ok(repeat.every(r=>r.errors===0));
   await page.evaluate(()=>window.af310SwordQA.end());await page.close();
  }
  assert.equal(results.base.length,8);assert.equal(results.candidate.length,8);
  for(let i=0;i<8;i++){
   const a=results.base[i],b=results.candidate[i],x=a.trace.at(-1),y=b.trace.at(-1);
   assert.equal(b.init.squad.length,2);
   assert.ok(y.hits.some(h=>h.kind==='basic'&&h.after<h.before),b.label+' no basic damage');
   assert.ok(y.hits.filter(h=>h.kind==='skill'&&h.after<h.before).length>=2,b.label+' missing skill pair');
   assert.ok(y.events.length>=2,b.label+' missing skill FX');
   assert.equal(x.goldStrokes,0,a.label+' unexpected candidate stroke in baseline');
   assert.equal(y.goldStrokes,0,b.label+' rejected gold blade stroke rendered');
   assert.deepEqual(y.hits,x.hits,b.label+' damage parity');
   assert.deepEqual(b.trace.map(t=>[t.t,t.hp,t.positions,t.phases,t.events]),a.trace.map(t=>[t.t,t.hp,t.positions,t.phases,t.events]),b.label+' mechanics parity');
   const grips=[0,1].map(j=>b.trace.map(t=>t.grips[j]).filter(g=>g&&g.weight>.96));
   assert.ok(grips.every(v=>v.length>0&&v.every(g=>Number.isFinite(g.gap)&&g.gap<5.5)),b.label+' both actors must play grip');
   console.log(b.label,'Grip gaps',JSON.stringify(grips.map(gs=>gs.map(x=>+x.gap.toFixed(2)))));
   assert.ok(b.trace.some(t=>t.vis.every(v=>v&&v.px>0)),b.label+' no sprite footprint');
   assert.ok(b.trace.every(t=>t.errors===0));assert.deepEqual(a.errors,[]);assert.deepEqual(b.errors,[]);
  }
  console.log('M01_DUAL_GRIP_CONTROLLED_BATTLE_PASS; human motion review required');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
