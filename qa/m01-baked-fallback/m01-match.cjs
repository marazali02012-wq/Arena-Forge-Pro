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
  let rendered=[], mesh=[],labels=[],numbers=[];
  const ft=ctx.fillText;
  ctx.fillText=function(t,x,y,...args){
    if(g&&this.globalAlpha>.18&&(t==='YAN YANA'||/^[+−-][0-9]{1,5}$/.test(String(t)))){
      const m=this.measureText(t),p=t==='YAN YANA'?6:3;
      const q={t,x,y,l:x-m.width*.5-p,r:x+m.width*.5+p,b:y+(m.actualBoundingBoxDescent||0)+2,top:y-m.actualBoundingBoxAscent-2};
      (t==='YAN YANA'?labels:numbers).push(q);
    }
    return ft.call(this,t,x,y,...args);
  };
  const cols=new Map([['#7298af',0],['#d5edf3',0],['#497285',0],['#a9d7e3',0],['#466eb2',1],['#c1e6fc',1],['#577fa6',1],['#89bde1',1]]);
  const path=[], begin=ctx.beginPath, move=ctx.moveTo, line=ctx.lineTo, fill=ctx.fill;
  ctx.beginPath=function(){path.length=0;return begin.apply(this,arguments)};
  ctx.moveTo=function(x,y){path.push([+x.toFixed(3),+y.toFixed(3)]);return move.apply(this,arguments)};
  ctx.lineTo=function(x,y){path.push([+x.toFixed(3),+y.toFixed(3)]);return line.apply(this,arguments)};
  ctx.fill=function(){if(g&&cols.has(this.fillStyle)&&path.length===4){
    const m=ctx.getTransform();mesh.push({row:cols.get(this.fillStyle),dir:Math.sign(m.a),x:m.e,y:m.f,alpha:this.globalAlpha,color:this.fillStyle,path:path.slice()});}
    return fill.apply(this,arguments);
  };
  const paint=CanvasRenderingContext2D.prototype.drawImage;
  CanvasRenderingContext2D.prototype.drawImage=function(...a){
    if(g&&this===ctx&&typeof afM01Baked!=='undefined'&&a[0]===afM01Baked){
      const m=ctx.getTransform();
      rendered.push({col:a[1]/a[3],row:a[2]/a[4],dir:Math.sign(m.a),x:m.e,y:m.f});
    }
    return paint.apply(this,a);
  };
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
      window.__AF321_FORCE_2D=true;window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
      try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
      stop();if(!playing)throw Error('no engine');
    },
    ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
    setup(team,lane,mode="normal"){
      stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;profile.battles=0;profile.worldLevel=team==='enemy'?4:1;af274Settings.reduceFx=${process.env.LOW==='1'};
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
      rendered=[];mesh=[];labels=[];numbers=[];tick(last+40);stop();
      for(const f of af285Fx.filter(f=>f.card===id&&f.k==='bone_wall'))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,t:f.t0,life:f.life,x:f.x0});
      return {labels:labels.slice(),numbers:numbers.slice(),overlap:labels.filter(a=>numbers.some(b=>a.l<b.r&&a.r>b.l&&a.top<b.b&&a.b>b.top)).length,paint:rendered.slice(),mesh:mesh.slice(),t:elapsed,hp:g.target.hp,targetX:g.target.x,reaction:g.target._af321?.P?.m01React??null,ch:g.target._af321?.P?.ch??null,head:g.target._af321?.P?.hd??null,fallen:fallenUnits.some(f=>f.u===g.target||f.ref===g.target||f.heroType===g.target.heroType),positions:g.squad.map(u=>u.x),hits:g.hits.slice(),events:g.events.slice(),goldStrokes:g.goldStrokes,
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
  browser=await chromium.launch({executablePath: process.env.B, args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
  for(const variant of (process.env.VARIANT?[process.env.VARIANT]:['base','candidate'])){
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
   for(const [width,lane] of [[740,1],[800,1]]){
    await page.setViewportSize({width,height:360});
    for(const team of ['ally','enemy']){
     const label=variant+'-'+width+'-'+team+'-'+lane;
     const init=await page.evaluate(({team,lane})=>window.af310SwordQA.setup(team,lane),{team,lane});
     const trace=[],motion=width===740&&process.env.CAPTURE!=='0',motionDir=path.join(out,'motion',variant,team);
     if(motion)fs.mkdirSync(motionDir,{recursive:true});
     for(let i=0;i<120;){
      const block=motion&&i>=0?1:Math.min(16,motion?Math.max(1,63-i):120-i);
      const rows=await page.evaluate(n=>af310SwordQA.steps(n),block);
      for(const row of rows){
       trace.push(row);
       if(motion&&i%3===0) {
        const encoded=await page.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.94).split(',')[1]);
        fs.writeFileSync(path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),Buffer.from(encoded,'base64'));
       }
       i++;
       if(i>=120||row.events.length>=2&&row.hits.some(h=>h.kind==='basic'&&h.after<h.before)&&row.t>row.events.at(-1).t+.42)break;
      }
      const row=trace.at(-1);if(i>=120||row.events.length>=2&&row.hits.some(h=>h.kind==='basic'&&h.after<h.before)&&row.t>row.events.at(-1).t+.42)break;
     }
     const rec={label,init,trace,errors:errors.slice()};results[variant].push(rec);
     fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
     console.log(label,trace.filter(z=>z.overlap).length,trace.filter(z=>z.labels.length).length,errors);
    }
   }
   const neg=[];
   for(const mode of ['kill','shield','cancel']){
     await page.evaluate(m=>window.af310SwordQA.setup('ally',1,m),mode);
     const trace=await page.evaluate(()=>window.af310SwordQA.steps(120));
     neg.push({mode,trace,errors:errors.slice()});
   }
   fs.writeFileSync(path.join(out,variant+'-negative.json'),JSON.stringify(neg));
   const repeat=await page.evaluate(()=>window.af310SwordQA.fastExtra());
   fs.writeFileSync(path.join(out,variant+'-repeat.json'),JSON.stringify(repeat,null,2));
   
   
   
   
   assert.ok(repeat.every(r=>r.errors===0));
   await page.evaluate(()=>window.af310SwordQA.end());await page.close();
  }
   for(let j=0;j<results.base.length;j++){
    const a=results.base[j],c=results.candidate[j],m=r=>r.trace.map(({t,hp,phases,targetX,hits,events,errors})=>({t,hp,phases,targetX,hits,events,errors}));
    assert.deepEqual(m(a),m(c),a.label);
    assert.ok(c.trace.at(-1).hits.some(x=>x.kind==='basic'&&x.before>x.after));
    assert.ok(!a.errors.length&&!c.errors.length);
    assert.ok(!a.trace.some(x=>x.paint.length));
    assert.ok(new Set(c.trace.flatMap(x=>x.paint.map(p=>p.row*4+p.col))).size>=5,c.label);
  }
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
