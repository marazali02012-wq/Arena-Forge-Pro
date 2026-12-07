'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
const [which,out]=process.argv.slice(2),low=which!=='normal',classic=which==='classic-low',pause=ms=>new Promise(r=>setTimeout(r,ms));
const base='http://127.0.0.1:9222',root='https://appassets.androidplatform.net/assets/www/index.html';
async function getTarget(){
 for(let i=0;i<60;i++){
  try{const a=await(await fetch(base+'/json/list',{signal:AbortSignal.timeout(900)})).json();const p=a.find(x=>x.type==='page'&&x.url.startsWith(root)&&x.webSocketDebuggerUrl);if(p)return p;}catch(_){}
  await pause(550);
 }
 throw Error('Android WebView local target missing');
}
(async()=>{
 const p=await getTarget(),ws=new WebSocket(p.webSocketDebuggerUrl),pending=new Map(),errors=[];
 let id=0;
 await new Promise((yes,no)=>{ws.addEventListener('open',yes,{once:true});ws.addEventListener('error',no,{once:true});});
 ws.addEventListener('message',({data})=>{const m=JSON.parse(data);if(m.id&&pending.has(m.id)){const f=pending.get(m.id);pending.delete(m.id);m.error?f.reject(Error(JSON.stringify(m.error))):f.resolve(m.result);}
 if(m.method==='Runtime.exceptionThrown')errors.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text);});
 const send=(method,params={})=>new Promise((resolve,reject)=>{const n=++id;const t=setTimeout(()=>{pending.delete(n);reject(Error('CDP timeout '+method));},35000);
 pending.set(n,{resolve:v=>{clearTimeout(t);resolve(v);},reject:e=>{clearTimeout(t);reject(e);}});ws.send(JSON.stringify({id:n,method,params}));});
 const ev=async expression=>{const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
 if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);return r.result?.value;};
 const wait=async (expr,n=90)=>{for(let i=0;i<n;i++){const r=await ev(expr);if(r)return r;await pause(350);}throw Error('state did not arrive: '+expr+'; page exceptions: '+JSON.stringify(errors.slice(-6)));};
 try{
  await send('Runtime.enable');
  await wait('!!(window.afp309BootReady&&window.afNativeBattleQA)');
  await ev('localStorage.setItem("afpFtueOffV1","1");true');
  if(low){
   await ev('localStorage.setItem("arenaForgeProSettingsV274",JSON.stringify({lowGraphics:true,sound:false,music:false}));true');
   await send('Page.reload',{ignoreCache:true});
   await pause(900);
  }
  const guest=await wait(`(()=>{const b=document.getElementById('afqEntry')?.shadowRoot?.querySelector('button[data-act="guest"]');
   if(!window.afp309BootReady||!window.afNativeBattleQA||!b||b.hidden||b.disabled)return null;
   const r=b.getBoundingClientRect();return r.width>0&&r.height>0?{x:r.x+r.width/2,y:r.y+r.height/2}:null;})()`);
  const marks={readyAt:Date.now()};
  fs.writeFileSync(out+'/record-ready',String(marks.readyAt));
  for(let i=0;!fs.existsSync(out+'/record-running');i++){if(i>120)throw Error('screen recorder not armed');await pause(100);}
  await pause(1200);
  marks.guestTapAt=Date.now();fs.writeFileSync(out+'/transition-marks.json',JSON.stringify(marks));
  await send('Input.dispatchMouseEvent',{type:'mousePressed',x:guest.x,y:guest.y,button:'left',clickCount:1});
  await send('Input.dispatchMouseEvent',{type:'mouseReleased',x:guest.x,y:guest.y,button:'left',clickCount:1});
  await wait("!document.getElementById('afqEntry')");
  marks.guestClosedAt=Date.now();fs.writeFileSync(out+'/transition-marks.json',JSON.stringify(marks));
  const idle=await ev('afNativeBattleQA.idleControl(12000)');
  fs.writeFileSync(out+'/idle-control.json',JSON.stringify(idle,null,2));
  assert(!idle.hidden&&!idle.playing&&!idle.drawErrors&&idle.raf.n>40&&idle.timers.n>25,JSON.stringify(idle));
  // System tracing only; do not start the CDP sampling profiler in this run.
  marks.matchRequestAt=Date.now();fs.writeFileSync(out+'/transition-marks.json',JSON.stringify(marks));
  const started=await ev(`(()=>{profile.trophies=0;profile.battles=0;
    const r=afNativeBattleQA.start(${low},${classic});
    return {...r, map:af349ArenaKeyForCurrentMode(), trophies:profile.trophies, battles:profile.battles, seed:window.__afSeed};})()`);
  assert.equal(started.trophies,0);assert.equal(started.battles,0);assert.equal(started.seed,51150);
  assert.equal(started.map,"aftower0");

  marks.matchResponseAt=Date.now();fs.writeFileSync(out+'/transition-marks.json',JSON.stringify(marks));
  assert(started.mode===(classic?'arena':'duel')&&(classic||started.kind==='ranked'),JSON.stringify(started));if(low)assert.equal(started.low,true);
  const samples=[];
  for(let i=0;i<20;i++){await pause(1050);const s=await ev('({...afNativeBattleQA.snapshot(),map:af349ArenaKeyForCurrentMode(),ready:!!window.__AFPBattleSceneFrameReady})');samples.push(s);if(i%4===0)fs.writeFileSync(out+'/partial.json',JSON.stringify({which,started,summary:s,errors}));if(!s.playing&&s.contacts>0)break;}
  const live=samples.filter(s=>s.playing&&s.ready);
  assert(live.length>=3 && live.every(s=>s.map===started.map),JSON.stringify(live));
  const end=await ev('({playing, map:af349ArenaKeyForCurrentMode(), ready:!!window.__AFPBattleSceneFrameReady})');
  const result={which,started,idle,samples,errors,end,summary:samples.at(-1)};
  if(end.playing){ assert.equal(end.map,started.map);assert(end.ready); }
  fs.writeFileSync(out+'/battle.json',JSON.stringify(result,null,2)+'\n');
  const s=result.summary;
  assert(!errors.length&&!s.drawErrors&&!s.engineErrors&&!s.paused,JSON.stringify(result));
  assert(Number.isFinite(s.firstGameDrawMs)&&s.draw.n>=24&&s.elapsed>=7&&s.deploys>=2&&(classic?s.firstEnemyAt!==null:s.firstBotAt!==null)&&s.contacts>=1,JSON.stringify(s));
  assert(s.renderer==='2d'||s.renderer==='gl',JSON.stringify(s));
  if(low)assert.equal(s.renderer,'2d',JSON.stringify(s));
  if(classic)assert(started.trophyTint&&s.outline?.hits>0,JSON.stringify(s));
  console.log(JSON.stringify(s));
 }finally{ws.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
