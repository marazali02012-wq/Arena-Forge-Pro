'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};


 let g,mesh,rings,layer,atlas,failCount;
 const pack=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
 const tex=k=>{let x=pack[k]?.src;return x?.[0]==='@'?pack[x.slice(1)].src:x;};
 const castTex=tex('afnew_va_wind');
 if(typeof afV310ArmorDraw==='function'){
  const orig=afV310ArmorDraw;
  afV310ArmorDraw=function(u0,v,t){
   const yes=orig(u0,v,t);
   if(yes&&g){
    const s=afV310RealSpellSurface,{gl,u}=s,m=afV310ArmorMeshes.get(s);
    mesh.push([u0.uid,v.x,v.y,...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center),m.count/3]);
   }
   return yes;
  };
 }
 const image=ctx.drawImage,ring=af327Ring,drawGame=draw;
 ctx.drawImage=function(...a){
  if(g&&a[0]===afV310RealSpellSurface?.canvas){
   if(g.fault){failCount++;throw Error('injected composite failure');}
   layer++;
  }else if(g&&a[0]?.src===castTex)atlas.push([a[1],...a.slice(-4)]);
  return image.apply(this,a);
 };
 af327Ring=function(...a){
  if(g&&a[4]==='#8fe3ff'&&a[6]===2){
   const u=units.find(u=>u._vis?.x===a[0]&&u._vis.y-u._vis.top*.5===a[1]&&u._vis.px*.42===a[2]&&u._vis.top*.62===a[3]);
   if(u)rings.push(u.uid);
  }
  return ring(...a);
 };
 draw=function(...a){if(!g||g.render)return drawGame(...a);};
 function unit(uid,team,lane,x,hp){
  const type='af37_kilicli_asker',h=heroStats(type);
  return {uid,team,heroType:type,lane,x,hp,maxHp:700,level:1,isRoster:true,speed:0,cd:1e5,attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:10,showLabelUntil:0,facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 return {
  layoutWidth(){resize(true);return W;},
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady;},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   for(let i=0;i<3;i++){allyTowerHP[i]=allyTowerMax;enemyHP[i]=TOWER_MAX_HP;}
   const foe=team==='ally'?'enemy':'ally';
   const make=(t,id)=>af332MakeSide(t,'valen',12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:lv});
   const side=make(team,'va_wind'),other=make(foe,mode==='mixed'?'va_chain':'va_wind');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d;
   const main=unit(1,team,lane,at(.48),700),near=unit(2,team,lane,at(.618),700),far=unit(3,team,lane,at(.622),700),
    flank=unit(4,team,lane,at(.22),700), cross=unit(5,team,(lane+2)%3,at(.48),700),enemy=unit(6,foe,lane,at(.40),700),
    removed=unit(7,team,lane,at(.54),0);
   const tracked=[main,near,far,flank,cross,enemy,removed];
   if(mode==='cap')tracked.push(...Array.from({length:5},(_,i)=>unit(10+i,team,lane,at(.30+i*.12),700)));
   units=mode==='empty'?[cross,enemy]:tracked.slice();
   if(mode==='immune')main.immuneUntil=23;
   af327Shield(cross,65,20);
   if(mode==='own-long')af327Shield(main,9,14);
   if(mode==='prior-short')af327Shield(main,110,4);
   if(mode==='prior-long')af327Shield(main,110,14);
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=3;
   const errors=window.__arenaForgeTickErrors||0,at1=.50;
   if(mode==='mixed'){const ok=af327Cast(0,lane,.5,other);if(!ok)throw Error('chain cast failed');}
   const cast=af327Cast(0,lane,at1,side),event=side.events.filter(x=>x.sp).at(-1);
   g={foe,team,lane,mode,side,other,tracked,errors,i:0,render:true,event,mixedEvent:other.events.find(x=>x.sp)};
   mesh=[];rings=[];layer=failCount=0;atlas=[];draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310ArmorDraw==='function',m:af327SpellMul(side.type,0,side)*af332Mods(side).sup,sp:side.abil[0].sp.id};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=25||i%11===0;
   mesh=[];rings=[];layer=failCount=0;atlas=[];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   const u=g.tracked[0];
   if(i===28&&['drain','immune','kill','recast','preview'].includes(g.mode))af327DealDamage(u,13,{team:g.foe,key:'QA'});
   if(i===44&&['drain','immune','preview','kill'].includes(g.mode))af327DealDamage(u,g.mode==='kill'?2000:90,{team:g.foe,key:'QA'});
   if(i===40&&g.mode==='recast'){g.side.abil[0].cd=0;g.recast=af327Cast(0,g.lane,.5,g.side);g.mixedEvent=g.side.events.filter(x=>x.sp).at(-1);}
   if(i===32&&g.mode==='replace')af327Shield(u,130,12);
   if(i===32&&g.mode==='extend')af327Shield(u,9,20);
   if(i===32&&g.mode==='nochange')af327Shield(u,9,2);
   if(i===23&&g.mode==='walk')u.x+=g.team==='ally'?.056:-.056;
   tick(last+40);stop();
   const ev=x=>x?[x.sp.id,x.side.team,x.x,x.sp.r,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0,x._afxUnits?.map(u=>u.uid)??[]]:null;
   const receipt=g.tracked.map(u=>typeof afV310ArmorReceipts==='undefined'?null:afV310ArmorReceipts.get(u)??null);
   const visible=units.filter(u=>u.hp>0&&u._vis&&u.absorb>0&&u.absorbUntil>elapsed).map(u=>u.uid);
   return {now:elapsed,render:g.render,mesh,rings,layer,atlas,failCount,receipt,visible,recast:!!g.recast,casts:[ev(g.event),ev(g.mixedEvent)],
    hp:g.tracked.map(u=>u.hp),shield:g.tracked.map(u=>[u.absorb||0,u.absorbUntil||0,u.hasteUntil||0]),
    pos:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0,u.stunUntil||0,u.slowUntil||0]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,all,shot){return Array.from({length:n},(_,i)=>this.step(all||(shot&&i===n-1)));},
  frame(){return ctx.canvas.toDataURL('image/png').split(',')[1];},
  lose(){this.ref=afV310RealSpellSurface;this.ext=this.ref.gl.getExtension('WEBGL_lose_context');if(!this.ext)return false;this.ext.loseContext();return true;},
  gone(){return !!this.ref?.lost();},restore(){this.ext.restoreContext();},restored(){return afV310RealSpellSurface===undefined;},
  copyFail(){g.fault=true;}
 };
})();
`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const page=src.replace(marker,probe+marker),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  p.setDefaultTimeout(120000);
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  if(process.env.NOGL==='1')await p.addInitScript(()=>{const real=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(type,...r){return /^webgl/.test(type)?null:real.call(this,type,...r);};});
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());


const cases=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
cases.push(['ally',1,1,740,'preview'],['enemy',2,7,800,'preview'],['enemy',1,7,800,'cap'],['enemy',0,1,740,'empty'],
 ['ally',1,1,740,'drain'],['enemy',1,1,800,'immune'],['ally',2,1,740,'kill'],['ally',0,7,800,'blocked'],
 ['enemy',2,7,740,'mixed'],['ally',2,4,740,'own-long'],['enemy',2,1,800,'prior-short'],['ally',0,7,740,'prior-long'],
 ['ally',1,1,740,'recast'],['enemy',1,7,800,'replace'],['ally',1,1,800,'extend'],['enemy',2,7,740,'nochange'],['ally',0,1,740,'walk']);
cases.sort((a,b)=>a[3]-b[3]);const rows=[];
for(const [team,lane,lv,width,mode] of cases){
 const key=[team,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
 const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);
 assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,mode!=='blocked');assert.equal(pre.real,changed);
 const shots=record&&mode==='preview'?Array.from({length:31},(_,i)=>i*2):[];
 const n=process.env.QUICK?45:mode==='recast'?253:229,LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1';
 const indices=[...new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[23,25,30]:[]),...(FAIL?[22,23]:[])])].sort((a,b)=>a-b);
 let tr=[],idx=0;
 for(const i of indices){
  tr.push(...await p.evaluate(([n,d,s])=>dotQA.steps(n,d,s),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
  if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(LOSS&&i===23){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(LOSS&&i===25){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(FAIL&&i===22)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=tr.at(-1),first=tr.find(t=>t.casts[0]?.[7]),e=first?.casts[0];
 assert.ok(tr.every(r=>!r.errors&&r.layer<=1),key);
 assert.deepEqual(last.portal,tr[0].portal,key+' portal totals');
 if(mode==='blocked')assert.ok(!first);
 else{
  assert.ok(first.now>=e[6]-1e-8&&first.now-e[6]<.081,JSON.stringify({key,first:first.now,e}));
  const picked=mode==='empty'?[]:lv===1?[1,2]:[1,2,3,4,...(mode==='cap'?[10,11,12,13,14]:[])];
  assert.deepEqual([...e[11]].sort((a,b)=>a-b),picked,key+' actual recipients');
  for(const [i,id] of (mode==='cap'?[1,2,3,4,5,6,7,10,11,12,13,14]:[1,2,3,4,5,6,7]).entries()){
   if(!picked.includes(id)){assert.equal(first.shield[i][0],id===5?65:0,key);continue;}
   const prior=id===1&&mode.startsWith('prior-'),long=id===1&&['own-long','prior-long'].includes(mode);
   assert.deepEqual(first.shield[i],[prior?110:45*pre.m,long?24:first.now+8,lv>=7?first.now+6:0],key);
  }
  if(mode==='kill'&&!process.env.QUICK)assert.equal(last.hp[0],0,key);
  if(mode==='drain'&&!process.env.QUICK){assert.equal(tr[28].hp[0],700);assert.ok(tr[28].shield[0][0]>0&&tr[28].shield[0][0]<first.shield[0][0]);assert.ok(last.hp[0]<700);assert.equal(last.shield[0][0],0);}
  if(mode==='immune')assert.equal(last.hp[0],700,key);
 }
 if(changed&&first&&e[11].length&&!process.env.NOGL){
  assert.ok(tr.some(r=>r.mesh.length),key+' no real drawn state');
  if(['prior-short','prior-long'].includes(mode))assert.ok(!tr.some(r=>r.mesh.some(m=>m[0]===1)),key+' foreign shield falsely attributed');
  if(['replace','extend'].includes(mode))assert.ok(!tr.slice(32).some(r=>r.mesh.some(m=>m[0]===1)),key+' foreign replacement');
  if(mode==='own-long'&&!process.env.QUICK){
   const t=tr.find(r=>r.render&&r.now>first.now+8.03);
   assert.ok(t.visible.includes(1)&&t.rings.includes(1)&&!t.mesh.some(m=>m[0]===1),key+' no extending Gok appearance past own deadline');
  }
 }
 for(const [i,t] of tr.entries())if(t.render){
  const bad=!!process.env.NOGL||(LOSS&&i>23&&i<=25)||(FAIL&&i>22);
  const drawn=t.mesh.map(m=>m[0]);
  assert.ok(drawn.length<=(low?3:6),key);
  if(drawn.length&&!bad)assert.equal(t.layer,1,key);
  if(!FAIL&&bad)assert.equal(drawn.length,0,key);
  for(const [id,x,y,X,Y,N] of t.mesh)assert.ok(t.visible.includes(id)&&Math.abs(x-X)<.001&&Y>=y&&N===(low?240:424),JSON.stringify({key,i,x,X,y,Y,N}));
  assert.deepEqual([...t.rings].sort((a,b)=>a-b),t.visible.filter(id=>bad||!drawn.includes(id)).sort((a,b)=>a-b),JSON.stringify({key,i,bad,t}));
 }
 if(FAIL){const t=tr[23];assert.ok(t.failCount===1&&t.mesh.length>=1&&t.layer===0,JSON.stringify(t));}
 rows.push({key,pre,trace:tr});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({shield:first?.shield,mesh:tr.reduce((s,x)=>s+x.mesh.length,0),atlas:tr.reduce((s,x)=>s+x.atlas.length,0)}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
