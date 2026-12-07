'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
const [which,out]=process.argv.slice(2),pause=ms=>new Promise(r=>setTimeout(r,ms));
assert(['tap','auto'].includes(which));
const variant=process.env.AFP_VS_VARIANT||"baseline";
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
  await wait('!!(window.afp309BootReady&&window.afEntryWatch)');
  await ev('localStorage.setItem("afpFtueOffV1","1");true');
  const guest=await wait(`(()=>{const b=document.getElementById('afqEntry')?.shadowRoot?.querySelector('button[data-act="guest"]');
   if(!window.afp309BootReady||!window.afEntryWatch||!b||b.hidden||b.disabled)return null;
   const r=b.getBoundingClientRect();return r.width>0&&r.height>0?{x:r.x+r.width/2,y:r.y+r.height/2}:null;})()`);
  await send('Input.dispatchMouseEvent',{type:'mousePressed',x:guest.x,y:guest.y,button:'left',clickCount:1});
  await send('Input.dispatchMouseEvent',{type:'mouseReleased',x:guest.x,y:guest.y,button:'left',clickCount:1});
  await wait("!document.getElementById('afqEntry')");
  await pause(1700);
  assert(!await ev('afEntryWatch.state().playing'));
  fs.writeFileSync(out+'/home-ready','1');
  for(let i=0;!fs.existsSync(out+'/record-running');i++){if(i>150)throw Error('screen recorder not armed');await pause(100);}
  await pause(550);
  const host={entryRequestMs:Date.now()};
  await ev('afEntryWatch.start()'); host.entryReplyMs=Date.now();
  const vs=await wait(`(()=>{const v=document.getElementById('af332Vs');if(!v)return null;
    const r=v.getBoundingClientRect();return r.width>0&&r.height>0?{x:r.x+r.width/2,y:r.y+r.height/2,edges:[r.left,r.top,innerWidth-r.right,innerHeight-r.bottom]}:null;})()`,8);
  if(which==='tap'){
    host.vsTapMs=Date.now();
    await send('Input.dispatchMouseEvent',{type:'mousePressed',x:vs.x,y:vs.y,button:'left',clickCount:1});
    await send('Input.dispatchMouseEvent',{type:'mouseReleased',x:vs.x,y:vs.y,button:'left',clickCount:1});
  }
  await wait('afEntryWatch.state().playing&&afEntryWatch.state().artSeen',18);
  await wait("!document.getElementById('af332Vs')",18);
  const state=await ev('afEntryWatch.state()');
  const hud=await ev(`(()=>{
    function box(el){if(!el)return null;const r=el.getBoundingClientRect(),s=getComputedStyle(el);
      return {left:r.left,top:r.top,right:r.right,bottom:r.bottom,width:r.width,height:r.height,display:s.display,visibility:s.visibility};}
    const cards=Array.from(document.querySelectorAll('#battleRoster .battlePick[data-card-id]'));
    const ready=cards.map(el=>{const b=box(el),hit=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);return {b,hit:!!hit&&el.contains(hit)};});
    return {inset:CSS.supports('inset','0px'),viewport:[innerWidth,innerHeight],hud:box(document.getElementById('hud')),
      header:box(document.getElementById('duelHeader')),skill:box(document.getElementById('skill')),cards:ready};
  })()`);

  const result={variant,which,host,vs,state,hud,errors};
  fs.writeFileSync(out+'/entry.json',JSON.stringify(result,null,2)+'\n');
  assert(!errors.length&&!state.drawErrors&&!state.engineErrors&&state.artSeen&&state.playing&&state.eventMap==='aftower0'&&state.paintedMap==='aftower0');
  if(variant==='candidate'){
    assert(vs.edges.every(d=>Math.abs(d)<2), 'VS failed to cover all viewport edges');
    const {realArenaArt,vsRemoved,fadeObserved}=state.events;
    assert(Number.isFinite(vsRemoved)&&vsRemoved>=realArenaArt&&!fadeObserved,'VS removal was ahead of art or still faded');
    const [w,h]=hud.viewport;
    const visible=b=>!!b&&b.width>8&&b.height>8&&b.left>=-1&&b.top>=-1&&b.right<=w+1&&b.bottom<=h+1&&b.display!=='none'&&b.visibility==='visible';
    assert(visible(hud.hud)&&hud.hud.width>=w-2&&hud.hud.height>=h-2,'Battle HUD collapsed');
    assert(visible(hud.header)&&visible(hud.skill)&&hud.cards.length===5&&hud.cards.every(c=>visible(c.b)&&c.hit),'Battle HUD, spell or cards not visible/hit-testable');

  }
  console.log('V315_ENTRY_SUMMARY '+JSON.stringify(result));
 }finally{ws.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
