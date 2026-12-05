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
  let rendered=[],basicArt=[],slashArt=[],afxKeys=null;
  const paint=CanvasRenderingContext2D.prototype.drawImage;
  CanvasRenderingContext2D.prototype.drawImage=function(...a){
    if(g&&this===ctx&&a.length===9){
      const m=ctx.getTransform(),img=a[0];
      if(img.naturalWidth===640&&img.naturalHeight===80&&a[3]===80&&a[4]===80)
        basicArt.push({frame:a[1]/80,alpha:ctx.globalAlpha,dir:Math.sign(m.a),x:m.e,y:m.f,px:a[7]});
      if(img.naturalWidth===384&&img.naturalHeight===384&&a[3]===96&&a[4]===96&&typeof afM01ThreeAtlas!=='undefined'&&img===afM01ThreeAtlas)
        rendered.push({row:a[2]>=192?1:0,frame:a[1]/96+4*(Math.floor(a[2]/96)%2),alpha:ctx.globalAlpha,dir:Math.sign(m.a),x:m.e,y:m.f,px:a[7]});
      if(afxKeys?.has(img.src)&&a[2]===0)slashArt.push({key:afxKeys.get(img.src),frame:a[1],px:a[7]});
    }
    return paint.apply(this,a);
  };
  function loadAfx(){
    const entry=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
    const lookup=k=>entry[k]?.src?.startsWith('@')?entry[entry[k].src.slice(1)]?.src:entry[k]?.src;
    return new Map(['slash_arc','slash_arc_red','heavy_impact','punch_shock'].flatMap(k=>lookup(k)?[[lookup(k),k]]:[]));
  }
  const stroke=CanvasRenderingContext2D.prototype.stroke;
  CanvasRenderingContext2D.prototype.stroke=function(...args){
    const result=stroke.apply(this,args);
    if(g&&this.strokeStyle==='#ffb23b')g.goldStrokes++;
    return result;
  };
  const originalDmg=af285Dmg,originalHit=af323ApplyHit;
  af285Dmg=function(u,v,amount,...args){
    if(g?.mode==='kill'&&g.squad.includes(u)&&g.target===v&&v.hp>0){v.hp=1;}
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
    setup(team,lane,mode="normal"){
      stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
      enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;
      let q=0x310001;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};af330State=0x310001;af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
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
      afxKeys=afxKeys||loadAfx();
      if(mode==='blocked'){target.absorb=9999;target.absorbUntil=50;}
      if(mode==='other'){squad.forEach(u=>{u.heroType='af37_agir_zirhli';u._af285R=Infinity;});}
      g={squad,target,mode,hits:[],events:[],goldStrokes:0,errors:window.__arenaForgeTickErrors||0};
      last=performance.now();lastPresentedFrame=last;
      return {xs,stats:{hp:s.hp,atk:s.atk},squad:squad.map(u=>({hp:u.hp,atk:u.atk,x:u.x})),target:target.x};
    },
    step(){
      stop();enemyClock=0;eventClock=0;
      if(g.hits.some(v=>v.kind==='basic')&&g.squad[0]._af285S===1&&!g.primed){
        if(g.mode==='shield'){g.target.absorb=10000;g.target.absorbUntil=300;}
        if(g.mode==='cancel'){g.squad[0].stunUntil=elapsed+12;g.squad[0]._af285R=Infinity;}
        g.primed=true;
      }
      rendered=[];basicArt=[];slashArt=[];tick(last+40);stop();
      for(const f of af285Fx.filter(f=>f.card===id&&f.k==='bone_wall'))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,t:f.t0,life:f.life,x:f.x0});
      return {paint:rendered.slice(),basic:basicArt.slice(),original:slashArt.slice(),t:elapsed,hp:g.target.hp,targetX:g.target.x,reaction:g.target._af321?.P?.m01React??null,ch:g.target._af321?.P?.ch??null,head:g.target._af321?.P?.hd??null,fallen:fallenUnits.some(f=>f.u===g.target||f.ref===g.target||f.heroType===g.target.heroType),positions:g.squad.map(u=>u.x),hits:g.hits.slice(),events:g.events.slice(),goldStrokes:g.goldStrokes,
        phases:g.squad.map(u=>u._af285S||0),
        grips:g.squad.map(u=>{const st=u._af321,p=st?.P?.m01Grip;if(!p)return null;const {M,K}=st;
          const a=K.rig.hL,b=K.rig.hR;
          const bone=(i,v)=>[M[i]*v[0]+M[i+2]*v[1]+M[i+4],M[i+1]*v[0]+M[i+3]*v[1]+M[i+5]];
          const r=bone(11*6,a),l=bone(4*6,a),y=bone(6*6,b),theta=st.P.phi[0]*Math.PI/180;
          return {weight:p[6],gap:Math.hypot(y[0]-l[0]+10*Math.cos(theta),y[1]-l[1]+10*Math.sin(theta)),theta,x:l[0],y:l[1],lean:st.P.ch};}),
        vis:g.squad.map(u=>u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null),
        errors:(window.__arenaForgeTickErrors||0)-g.errors};
    },
    steps(n){return Array.from({length:n},()=>this.step());},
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
    fastExtra(){const old=draw;draw=()=>{};try{return [this.extra('repeat'),this.extra('solo')];}finally{draw=old;}},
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
  for(const variant of [process.env.VARIANT]){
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
   for(const [width,lane,team,mode] of [[740,1,'ally','normal'],[740,0,'enemy','normal'],[800,2,'ally','normal'],[800,1,'enemy','normal'],[740,1,'ally','blocked'],[740,1,'ally','other']]){
    await page.setViewportSize({width,height:360});
    const label=width+'-'+team+'-'+lane+'-'+mode;
    const init=await page.evaluate(([team,lane,mode])=>window.af310SwordQA.setup(team,lane,mode),[team,lane,mode]);
    const trace=await page.evaluate(()=>window.af310SwordQA.steps(70));
    for(let i=70;i<86;i++){
      trace.push(await page.evaluate(()=>window.af310SwordQA.step()));
      if((label==='740-ally-1-normal'||label==='800-enemy-1-normal')&&i>=71&&i<=80)
        await page.screenshot({path:path.join(out,label+'-'+i+'.png'),clip:{x:234,y:53,width:308,height:140}});
    }
    trace.push(...await page.evaluate(()=>window.af310SwordQA.steps(18)));
    results[variant].push({label,init,trace,errors:errors.slice()});
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    console.log(label, trace.flatMap(r=>r.basic).length,trace.flatMap(r=>r.original).length,trace.flatMap(r=>r.paint).length);
   }
   assert.deepEqual(errors,[]);
   await page.close();
  }
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
