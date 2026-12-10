'use strict';
// Actual engine controlled M01 combat capture. Does not change the input HTML on disk.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {createServer}=require('node:http');
const allowed=new Set([
 'e36a3a2f0f3ef1cd61ee77fb4e55a0458fdb5247f5bc44881b366cec51a03be2',
 'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c',
 'd413d237e402b7567c3390716b25d78325555582e3688f238a2665d23ffa4447',
 '933c503121fca1a266200c14ed9b232448230d1c0f5e9f530eb064ba2951d3fc',
 'db41dbbb9f4637693b247d11419787dcd392b63cd0496f98ea267ced9749f91e'
]);
const [html,out='battle-evidence',mode='smoke']=process.argv.slice(2);
const raw=fs.readFileSync(html),sha=crypto.createHash('sha256').update(raw).digest('hex');assert(allowed.has(sha),'unknown source hash');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afM01RemoteQA=(()=>{
 const id='af37_kilicli_asker';let actors=[],hits=[],baseErrors=0;
 ${process.env.ARENA_TRACE_DRAW_ORDER === '1' ? `
 let renderChangesOrder;
 const checkDraw=()=>{
   const before=units.slice();
   draw(.016);
   renderChangesOrder=before.some((u,i)=>units[i]!==u);
 };` : ''}
 ${mode === 'edge' ? `
 let specialHits=[];
 const originalSpecial=af285Dmg;
 af285Dmg=function(u,v,...args){
   const before=v.hp,ret=originalSpecial.call(this,u,v,...args);
   if(actors.includes(u)&&actors.includes(v)&&before>v.hp)specialHits.push({t:elapsed,from:actors.indexOf(u),to:actors.indexOf(v),before,after:v.hp});
   return ret;
 };` : ''}
 ${process.env.ARENA_TRACE_POSE === '1' ? `
 const pose=u=>{
   const st=u._af321;
   if(!st?.K||!st.V)return null;
   const {K,M,V}=st;
   return {phase:st.p,stance:st.sf,weight:st.wW,tau:st.tau,stride:st.S*V[3],
     feet:AF321.BONES.SH.map((bone,i)=>{
       const foot=K.rig[i?'fR':'fL'];
       const [x,y]=AF321.apply(M,bone*6,foot[0],foot[1]);
       return [V[0]*x+V[4],V[3]*y+V[5]];
     })};
 };` : 'const pose=()=>null;'}
 const original=af323ApplyHit;
 af323ApplyHit=function(u,v,...args){const before=v.hp,ret=original.call(this,u,v,...args);if(actors.includes(u)&&actors.includes(v)&&before>v.hp)hits.push({t:elapsed,from:actors.indexOf(u),to:actors.indexOf(v),before,after:v.hp});return ret;};
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 return {
 begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('engine not playing');},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 setup(lane,scenario){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;af330SeedRng(0x310001);let seed=0x310001;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];actors=[];hits=[];baseErrors=window.__arenaForgeTickErrors||0;
 const stats=heroStats(id);for(const team of ['ally','enemy']){const xs=af214SquadPlacement(id,lane,team==='ally'?.25:.75,team);if(!xs||xs.length!==2)throw Error('real group placement failed');const group=af214SpawnSquad(id,team,lane,xs,stats,stats.level);if(scenario!=='special')for(const u of group)u._af285R=Infinity;actors.push(...group);}
 if(scenario==='grave')actors[2].hp=1;
 ${mode === 'edge' ? 'specialHits=[];' : ''}
 last=performance.now();lastPresentedFrame=last;${process.env.ARENA_TRACE_DRAW_ORDER === '1' ? 'checkDraw()' : 'draw(.016)'};return this.status();},
 status(){return {t:elapsed,actors:actors.map(u=>({team:u.team,x:u.x,hp:u.hp,live:units.includes(u),vis:u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null${process.env.ARENA_TRACE_POSE === '1' ? ',pose:pose(u)' : ''}})),hits:hits.slice(),errors:(window.__arenaForgeTickErrors||0)-baseErrors${mode === 'edge' ? ',specialHits:specialHits.slice(),graves:fallenUnits.filter(f=>f.grave).length' : ''}${process.env.ARENA_TRACE_DRAW_ORDER === '1' ? ',renderChangesOrder' : ''}};},
 step(){stop();enemyClock=0;eventClock=0;tick(last+40);stop();return this.status();},
 end(){stop();playing=false;}
 };
})();
`;
const source=raw.toString('utf8');assert.equal(source.split(marker).length,2);const pageHtml=source.replace(marker,probe+marker);
for(const symbol of ['af214SquadPlacement','af214SpawnSquad','af323ApplyHit','af330SeedRng','afp309BootReady'])assert(source.includes(symbol),symbol);
new (require('node:vm').Script)(probe);
if(mode==='static'){console.log(JSON.stringify({sha,marker:1,probeSyntax:'PASS',scope:'static input check only'}));process.exit(0);}
assert(['smoke','full','edge'].includes(mode));const {chromium}=require('playwright');fs.mkdirSync(out,{recursive:true});
const server=createServer((req,res)=>{if(req.url!=='/'){res.writeHead(404);return res.end();}res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(pageHtml);});
(async()=>{await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 const report={sha,scope:mode==='edge'?'controlled M01 special and lethal combat fixtures':'real engine controlled offline normal attack; special disabled in fixture; not natural match or visual acceptance',cases:[]};
 const cases=mode==='smoke'?[[800,1]]:mode==='edge'?[[740,0,'grave'],[800,2,'special']]:[[740,0],[740,1],[740,2],[800,0],[800,1],[800,2]];
 try{browser=await chromium.launch({executablePath:process.env.ARENA_CHROMIUM});for(const [width,lane,scenario] of cases){
 const label=width+'-lane'+lane+(scenario?'-'+scenario:''),dir=path.join(out,label);fs.mkdirSync(dir,{recursive:true});const page=await browser.newPage({viewport:{width,height:360},serviceWorkers:'block'}),errors=[];page.on('pageerror',e=>errors.push(String(e)));await page.route('**/*',r=>{const u=new URL(r.request().url());return u.hostname==='127.0.0.1'?r.continue():r.abort();});await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 try{await page.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'load',timeout:120000});await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.afM01RemoteQA,{},{timeout:90000});const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});await page.evaluate(()=>window.afM01RemoteQA.begin());await page.waitForFunction(()=>window.afM01RemoteQA.ready(),{},{timeout:60000});
 const initial=await page.evaluate(([l,s])=>window.afM01RemoteQA.setup(l,s),[lane,scenario]);const trace=[initial];await page.screenshot({path:path.join(dir,'0000.png')});for(let i=1;i<=(scenario?100:150);i++){const state=await page.evaluate(()=>window.afM01RemoteQA.step());trace.push(state);await page.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:88,timeout:20000});if(!scenario&&state.hits.length>=2&&state.t>=state.hits[0].t+.6)break;}
 const final=trace.at(-1);report.cases.push({label,initial,trace,errors});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));assert.equal(initial.actors.length,4);assert(final.hits.length>0,label+' no actual HP loss');assert(trace.some(x=>x.actors.some(a=>a.vis&&a.vis.px>0)));assert(trace.every(x=>x.errors===0));assert.deepEqual(errors,[]);console.log('REAL_ENGINE_HIT',label,JSON.stringify(final.hits));await page.evaluate(()=>window.afM01RemoteQA.end());
 if(scenario==='grave')assert(trace.some(row=>row.graves===1&&!row.actors[2].live),label+' no grave after lethal hit');
 if(scenario==='special')assert(final.specialHits.length>=2,label+' missing Yan Yana damage');
 }finally{await page.close();}}
 console.log('CAPTURE_COMPLETE',sha,report.cases.length);
 }catch(e){fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));throw e;}finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
