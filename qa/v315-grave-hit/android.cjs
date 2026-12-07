'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
const [out]=process.argv.slice(2),pause=ms=>new Promise(r=>setTimeout(r,ms));
const variant=process.env.VARIANT||"baseline";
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
  await wait('!!(window.afp309BootReady&&window.qaReaction)');
  await ev('localStorage.setItem("afpFtueOffV1","1");true');
  const guest=await wait(`(()=>{const b=document.getElementById('afqEntry')?.shadowRoot?.querySelector('button[data-act="guest"]'); if(!b||b.hidden||b.disabled)return null; const r=b.getBoundingClientRect();return r.width>0&&r.height>0?{x:r.x+r.width/2,y:r.y+r.height/2}:null;})()`);
  await send('Input.dispatchMouseEvent',{type:'mousePressed',x:guest.x,y:guest.y,button:'left',clickCount:1});
  await send('Input.dispatchMouseEvent',{type:'mouseReleased',x:guest.x,y:guest.y,button:'left',clickCount:1});
  await wait("!document.getElementById('afqEntry')");
  await ev('qaReaction.begin()');
  await wait('qaReaction.ready()');
  const results=[];
  for(const [i,type,team,lane] of [[0,'af37_kilicli_asker','ally',1],[1,'af37_agir_zirhli','enemy',1],[2,'afn_alize_bicakli','ally',2]]){
    await ev('qaReaction.setup('+JSON.stringify(type)+','+JSON.stringify(team)+','+lane+',true)');
    await wait('(()=>{qaReaction.ready();return qaReaction.pose().rig||qaReaction.pose().assets})()');
    const hit=await ev('(()=>{const damage=qaReaction.use(100);return {damage,points:Array.from({length:5},()=>qaReaction.step().pose)};})()');
    assert(hit.damage>0 && hit.points.every(p=>p.hp===10000-hit.damage));
    if(i<2){
      const max=Math.max(...hit.points.map(p=>p.hurt));
      assert(variant==='candidate'?(max>0&&max<.19):(max>.28));
    }
    const death=await ev('(()=>{qaReaction.use(100000);return {first:qaReaction.step(),pixels:qaReaction.pixels()};})()');
    assert(!death.first.error && death.first.victims===0 && death.first.body===0 && death.first.frames.length===1);
    assert(death.first.graves.length===1&&death.first.graves[0].id===type);
    assert(death.pixels.colored>0);
    const png=require('node:child_process').execFileSync('adb',['exec-out','screencap','-p']);
    fs.writeFileSync(out+'/'+i+'-death.png',png);
    const expires=await ev('(()=>{let a;for(let i=0;i<46;i++){a=qaReaction.step();}return a.graves.length;})()');
    assert.equal(expires,variant==='candidate'?1:0);
    results.push({type,team,lane,hit,death,expires});
    fs.writeFileSync(out+'/result.json',JSON.stringify({variant,viewport:await ev('[innerWidth,innerHeight]'),errors,results},null,2)+'\n');
  }
  assert.deepEqual(errors,[]);
  await ev('qaReaction.stop()');
 }finally{ws.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
