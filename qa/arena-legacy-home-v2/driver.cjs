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
  await send('Page.addScriptToEvaluateOnNewDocument',{source:`window.__guestHomeErrors=[];window.addEventListener('error',function(e){if(e.message)window.__guestHomeErrors.push({message:e.message,line:e.lineno,col:e.colno});});window.addEventListener('unhandledrejection',function(e){window.__guestHomeErrors.push({message:String(e.reason)});});`});
  await ev(low?'localStorage.setItem("afpFtueOffV1","1");true':'localStorage.removeItem("afpFtueOffV1");true');
  await send('Page.reload',{ignoreCache:true});
  await wait('!!(window.afp309BootReady&&window.afNativeBattleQA)');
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

  const inspect=`(function(){
   var w=document.getElementById('afwmWorldScreen'),m=document.getElementById('af207Mount'),stage=document.getElementById('stage');
   var f=m&&m.shadowRoot&&m.shadowRoot.querySelector('.frame'),pic=f&&f.querySelector('.backdrop'),style=function(n){if(!n)return null;var s=getComputedStyle(n),r=n.getBoundingClientRect();return {display:s.display,visibility:s.visibility,opacity:s.opacity,width:r.width,height:r.height,hidden:n.hidden,background:s.backgroundColor,zIndex:s.zIndex};};
   var top=document.elementsFromPoint(innerWidth/2,innerHeight/2).slice(0,8).map(function(e){return {id:e.id,tag:e.tagName,style:style(e)};});
   var rect=function(sel){var e=m&&m.shadowRoot&&m.shadowRoot.querySelector(sel);if(!e)return null;var r=e.getBoundingClientRect();return {x:r.left,y:r.top,right:r.right,bottom:r.bottom,width:r.width,height:r.height};};
   var bars={top:rect('.top'),modes:rect('.mode-panel'),dock:rect('.dock'),arena:rect('.dock .arena')};
   if(bars.arena&&m.shadowRoot.elementFromPoint){var e=m.shadowRoot.elementFromPoint((bars.arena.x+bars.arena.right)/2,(bars.arena.y+bars.arena.bottom)/2);bars.arenaHit=!!(e&&e.closest('[data-home-action="mode:arena"]'));}
   return {bars:bars,browser:navigator.userAgent,inset:CSS.supports('inset','0px'),cqw:CSS.supports('width','1cqw'),dvh:CSS.supports('height','100dvh'),hasOwn:typeof Object.hasOwn,hostReady:m&&m.dataset.ready||null,world:style(w),mount:style(m),frame:style(f),stage:style(stage),backdrop:pic&&{complete:pic.complete,width:pic.naturalWidth},homeBridge:!!window.AFPHomeV207,screen:document.documentElement.className,top:top,errors:window.__guestHomeErrors||[]};
  })()`;
  const results=[];
  for(const delay of [0,250,1000,2000,3000]){
    if(delay)await pause(delay);
    results.push({at:Date.now()-marks.guestClosedAt,dom:await ev(inspect)});
  }
  const capture=await send('Page.captureScreenshot',{format:'png',fromSurface:true});
  fs.writeFileSync(out+'/webview-home.png',Buffer.from(capture.data,'base64'));
  fs.writeFileSync(out+'/home-probe.json',JSON.stringify({marks,ftue:low?'off':'stock',results,errors},null,2));
  const m=results[results.length-1].dom;
  const visible=m.mount.width>=730&&m.mount.height>=350&&m.frame.width>=730&&m.frame.height>=350;
  if(process.env.AF_HOME_VARIANT==='candidate'){
    const b=m.bars, inside=a=>a&&a.width>10&&a.height>10&&a.x>=-1&&a.y>=-1&&a.right<=m.world.width+1&&a.bottom<=m.world.height+1;
    assert(visible&&!errors.length&&!m.errors.length,'Legacy home candidate did not fill the viewport without errors');
    assert([b.top,b.modes,b.dock,b.arena].every(inside)&&b.top.bottom<=b.modes.y&&b.modes.bottom<=b.dock.y,'Home bars overlap or leave visible viewport: '+JSON.stringify(b));
    if(low)assert(b.arenaHit===true,'Arena button not hittable: '+JSON.stringify(b));
  }
  else assert(!visible,'Expected to reproduce the collapsed baseline on WebView 83');
 }finally{ws.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
