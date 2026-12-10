'use strict';
// Actual engine controlled M01 combat capture. Does not change the input HTML on disk.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {createServer}=require('node:http');
const allowed=new Set(['e36a3a2f0f3ef1cd61ee77fb4e55a0458fdb5247f5bc44881b366cec51a03be2','c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c','d413d237e402b7567c3390716b25d78325555582e3688f238a2665d23ffa4447']);
const [html,out='battle-evidence',mode='smoke']=process.argv.slice(2);
const raw=fs.readFileSync(html),sha=crypto.createHash('sha256').update(raw).digest('hex');assert(allowed.has(sha),'unknown source hash');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afM01RemoteQA=(()=>{
 const id='af37_kilicli_asker';let actors=[],hits=[],hpWrites=[],dotAdds=[],damageCalls=[],xWrites=[],baseErrors=0,neutral=false,variant='base',stepNumber=0,orders=[];
 const original=af323ApplyHit;
 af323ApplyHit=function(u,v,...args){const before=v.hp,ret=original.call(this,u,v,...args);if(actors.includes(u)&&actors.includes(v)&&before>v.hp)hits.push({t:elapsed,from:actors.indexOf(u),to:actors.indexOf(v),before,after:v.hp});return ret;};
 const origin=()=>String(new Error().stack||'').split(String.fromCharCode(10)).slice(2,8);
 const srcRef=u=>u?{index:actors.indexOf(u),heroType:u.heroType||null,team:u.team||null}:null;
 const snapDot=d=>d?{dps:d.dps,until:d.until,team:d.team,key:d.key||null,source:srcRef(d.source),acc:d.acc,tick:d.tick}:null;
 const add=af327AddDot;af327AddDot=function(t,dps,dur,kind,team,key,source){const tracked=actors.includes(t),before=tracked?snapDot(t.dots?.[kind]):null;const ret=add.apply(this,arguments);if(tracked)dotAdds.push({t:elapsed,target:actors.indexOf(t),dps,dur,kind,team:team||null,key:key||null,source:srcRef(source),before,after:snapDot(t.dots?.[kind]),stack:origin()});return ret;};
 const deal=af327DealDamage;af327DealDamage=function(t,amount,o){const before=t?.hp;const ret=deal.apply(this,arguments);if(actors.includes(t))damageCalls.push({t:elapsed,target:actors.indexOf(t),amount,before,after:t.hp,kind:o?.kind||null,key:o?.key||null,team:o?.team||null,source:srcRef(o?.source),stack:origin()});return ret;};
 const ai=af327AIStep;af327AIStep=function(...a){if(!neutral)return ai.apply(this,a);};
 const react=af332ReactiveDefense;af332ReactiveDefense=function(...a){if(!neutral)return react.apply(this,a);};
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 return {
 begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('engine not playing');},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 setup(lane,neutralCase=false,testVariant='base'){stop();neutral=neutralCase;variant=testVariant;stepNumber=0;orders=[];playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;af330SeedRng(0x310001);let seed=0x310001;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];actors=[];hits=[];hpWrites=[];dotAdds=[];damageCalls=[];xWrites=[];baseErrors=window.__arenaForgeTickErrors||0;
 if(neutral){for(const side of [af327S,af327E])if(side){side.events=[];side.zones=[];}for(const b of [af332B.ally,af332B.enemy]){b.hero='valen';b.minionAtk=0;b.minionAbil=0;b.siege=0;}}
 const stats=heroStats(id);for(const team of ['ally','enemy']){const xs=af214SquadPlacement(id,lane,team==='ally'?.25:.75,team);if(!xs||xs.length!==2)throw Error('real group placement failed');const group=af214SpawnSquad(id,team,lane,xs,stats,stats.level);for(const u of group)u._af285R=Infinity;actors.push(...group);}if(variant==='phase-match'){actors[2].phase=actors[0].phase;actors[3].phase=actors[1].phase;}for(const [index,u] of actors.entries()){ 
 const descriptor=Object.getOwnPropertyDescriptor(u,'hp');if(!descriptor||!descriptor.configurable||!descriptor.writable||!Object.prototype.hasOwnProperty.call(descriptor,'value'))throw Error('unexpected HP descriptor');let hp=u.hp;
 Object.defineProperty(u,'hp',{enumerable:descriptor.enumerable,configurable:descriptor.configurable,get(){return hp;},set(next){const before=hp;hp=next;if(!Object.is(before,next))hpWrites.push({t:elapsed,index,before,after:next,stack:String(new Error().stack||'').split(String.fromCharCode(10)).slice(2,7)});}});
 const xd=Object.getOwnPropertyDescriptor(u,'x');if(!xd||!xd.configurable||!xd.writable||!Object.prototype.hasOwnProperty.call(xd,'value'))throw Error('unexpected x descriptor');let xpos=u.x;
 Object.defineProperty(u,'x',{enumerable:xd.enumerable,configurable:xd.configurable,get(){return xpos;},set(next){const before=xpos;xpos=next;if(!Object.is(before,next))xWrites.push({t:elapsed,index,before,after:next,phase:u.phase,hp:u.hp,cd:u.cd,flank:u._afMeleeFlankSide??null,crowd:u._afCrowdPassSide??null,stack:origin()});}});
 }last=performance.now();lastPresentedFrame=last;draw(.016);return this.status();},
 status(){return {t:elapsed,actors:actors.map(u=>({team:u.team,x:u.x,hp:u.hp,live:units.includes(u),vis:u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null})),hits:hits.slice(),hpWrites:hpWrites.slice(),dotAdds:dotAdds.slice(),damageCalls:damageCalls.slice(),xWrites:xWrites.slice(),orders:orders.slice(),fixture:{neutral,variant,phases:actors.map(u=>u.phase),heroes:[af332B?.ally?.hero,af332B?.enemy?.hero]},errors:(window.__arenaForgeTickErrors||0)-baseErrors};},
 step(){stop();enemyClock=0;eventClock=0;stepNumber++;if(variant==='reverse70'&&stepNumber===70)units.reverse();orders.push({step:stepNumber,order:units.map(u=>actors.indexOf(u))});tick(last+40);stop();return this.status();},
 end(){stop();playing=false;}
 };
})();
`;
const source=raw.toString('utf8');assert.equal(source.split(marker).length,2);const pageHtml=source.replace(marker,probe+marker);
for(const symbol of ['af214SquadPlacement','af214SpawnSquad','af323ApplyHit','af330SeedRng','afp309BootReady'])assert(source.includes(symbol),symbol);
new (require('node:vm').Script)(probe);
if(mode==='static'){console.log(JSON.stringify({sha,marker:1,probeSyntax:'PASS',scope:'static input check only'}));process.exit(0);}
assert(['smoke','full'].includes(mode));const {chromium}=require('playwright');fs.mkdirSync(out,{recursive:true});
const server=createServer((req,res)=>{if(req.url!=='/'){res.writeHead(404);return res.end();}res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(pageHtml);});
(async()=>{await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;const report={sha,scope:'public V310 controlled equal commander M01 fixture: reverse unit order only at step 70 or mirror phases at setup; no production change',cases:[]};
 try{browser=await chromium.launch();for(const [width,lane,neutralCase,variant] of [[800,1,true,'base'],[800,1,true,'reverse70'],[800,1,true,'phase-match']]){
 const label=width+'-lane'+lane+(neutralCase?'-neutral':'-original')+'-'+variant,dir=path.join(out,label);fs.mkdirSync(dir,{recursive:true});const page=await browser.newPage({viewport:{width,height:360},serviceWorkers:'block'}),errors=[];page.on('pageerror',e=>errors.push(String(e)));await page.route('**/*',r=>{const u=new URL(r.request().url());return u.hostname==='127.0.0.1'?r.continue():r.abort();});await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 try{await page.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'load',timeout:120000});await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.afM01RemoteQA,{},{timeout:90000});const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});await page.evaluate(()=>window.afM01RemoteQA.begin());await page.waitForFunction(()=>window.afM01RemoteQA.ready(),{},{timeout:60000});
 const initial=await page.evaluate(([l,n,v])=>window.afM01RemoteQA.setup(l,n,v),[lane,neutralCase,variant]);const trace=[initial];await page.screenshot({path:path.join(dir,'0000.png')});for(let i=1;i<=150;i++){const state=await page.evaluate(()=>window.afM01RemoteQA.step());trace.push(state);await page.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:88,timeout:20000});if(state.hits.length>=2&&state.t>=state.hits[0].t+.6)break;}
 const final=trace.at(-1);report.cases.push({label,initial,trace,errors});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));assert.equal(initial.actors.length,4);
 const replay=initial.actors.map(a=>a.hp);assert.equal(initial.hpWrites.length,0);let cursor=0;for(const row of trace){for(const event of row.hpWrites.slice(cursor)){assert.equal(replay[event.index],event.before);assert(event.stack.length>0);replay[event.index]=event.after;}cursor=row.hpWrites.length;assert.deepEqual(row.actors.map(a=>a.hp),replay);}
 const xReplay=initial.actors.map(a=>a.x);assert.equal(initial.xWrites.length,0);let xCursor=0;for(const row of trace){for(const event of row.xWrites.slice(xCursor)){assert.equal(xReplay[event.index],event.before);assert(event.stack.length>0);xReplay[event.index]=event.after;}xCursor=row.xWrites.length;assert.deepEqual(row.actors.map(a=>a.x),xReplay);}if(neutralCase){assert.deepEqual(initial.fixture.heroes,['valen','valen']);assert.equal(final.dotAdds.length,0);}
 console.log('HP_WRITES',JSON.stringify(final.hpWrites));console.log('DOT_ADDS',JSON.stringify(final.dotAdds));console.log('DAMAGE_CALLS',JSON.stringify(final.damageCalls));assert(final.hits.length>0,label+' no actual HP loss');assert(trace.some(x=>x.actors.some(a=>a.vis&&a.vis.px>0)));assert(trace.every(x=>x.errors===0));assert.deepEqual(errors,[]);console.log('REAL_ENGINE_HIT',label,JSON.stringify(final.hits));await page.evaluate(()=>window.afM01RemoteQA.end());
 }finally{await page.close();}}
 const [base,reverse,phase]=report.cases;const project=r=>({t:r.t,actors:r.actors.map(a=>({x:a.x,hp:a.hp,team:a.team,live:a.live})),hits:r.hits});assert(base.trace.length>=71&&reverse.trace.length>=71&&phase.trace.length>=71);assert.deepEqual(base.trace.slice(0,70).map(project),reverse.trace.slice(0,70).map(project));assert.deepEqual(reverse.trace[70].orders.at(-1).order,base.trace[70].orders.at(-1).order.slice().reverse());assert.equal(phase.initial.fixture.phases[0],phase.initial.fixture.phases[2]);assert.equal(phase.initial.fixture.phases[1],phase.initial.fixture.phases[3]);
 console.log('CAPTURE_COMPLETE',sha,report.cases.length);
 }catch(e){fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));throw e;}finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
