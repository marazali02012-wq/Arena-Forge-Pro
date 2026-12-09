import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {writeFile} from 'node:fs/promises';
import {readFileSync,writeFileSync,unlinkSync} from 'node:fs';
import {join} from 'node:path';
import {setTimeout as sleep} from 'node:timers/promises';

const [port,out,width,pid]=process.argv.slice(2);
assert(/^\d+$/.test(pid));
assert(/^\d+$/.test(port)&&out&&/^(740|800)$/.test(width));
const deadline=Date.now()+30000;
let target;
while(!target&&Date.now()<deadline){
  try{
    const r=await fetch('http://127.0.0.1:'+port+'/json/list',{signal:AbortSignal.timeout(2000)});
    if(r.ok)target=(await r.json()).find(x=>x.type==='page'&&x.url.endsWith('/assets/www/index.html'));
  }catch{}
  if(!target)await sleep(350);
}
assert(target?.webSocketDebuggerUrl,'Game WebView unavailable');
const url=new URL(target.webSocketDebuggerUrl);
assert.equal(url.protocol,'ws:');
assert.equal(url.hostname,'127.0.0.1');
assert.equal(url.port,port);
const ws=new WebSocket(url);
let seq=0;
const waiting=new Map();
ws.addEventListener('message',e=>{
  const m=JSON.parse(e.data);
  const handle=waiting.get(m.id);
  if(handle)handle(m.error?Error(m.error.message):null,m.result);
});
try{
  await new Promise((yes,no)=>{
    const alarm=setTimeout(()=>no(Error('debugger connection timed out')),5000);
    ws.addEventListener('open',()=>{clearTimeout(alarm);yes()},{once:true});
    ws.addEventListener('error',()=>{clearTimeout(alarm);no(Error('debugger connection refused'))},{once:true});
  });
  const call=(method,params={})=>new Promise((resolve,reject)=>{
    const id=++seq;
    const timer=setTimeout(()=>{waiting.delete(id);reject(Error('CDP timeout: '+method))},6500);
    waiting.set(id,(e,v)=>{clearTimeout(timer);waiting.delete(id);if(e)reject(e);else resolve(v);});
    ws.send(JSON.stringify({id,method,params}));
  });
  const read=async(expression)=>{
    const r=await call('Runtime.evaluate',{expression,returnByValue:true});
    assert(!r.exceptionDetails,'read-only WebView probe failed: '+r.exceptionDetails?.text);
    return r.result.value;
  };
  const pkg='com.arenaforgepro.game.v317test';
  const samplePy='qa/v317-full-audit/b07-android-meminfo/sample.py';
  const adb=(...args)=>execFileSync('adb',args,{timeout:14000,maxBuffer:16*1024*1024});
  const capture=async name=>{
    const b=adb('exec-out','screencap','-p');
    assert.equal(b.subarray(1,4).toString(),'PNG');
    assert.equal(b.readUInt32BE(16),+width);assert.equal(b.readUInt32BE(20),360);
    await writeFile(join(out,name+'.png'),b);
  };
  const shot=()=>read(`(() => {
    const $=q=>document.querySelector(q),pt=e=>{
      if(!e?.getClientRects().length)return null;
      const c=getComputedStyle(e),b=e.getBoundingClientRect(),x=Math.round(b.left+b.width/2),y=Math.round(b.top+b.height/2);
      if(c.visibility==='hidden'||(!e.contains(document.elementFromPoint(x,y))))return null;
      return [x,y];
    };
    const p=window.__AFP171Bridge?.getProfile?.();
    const d=window.__AFP295Debug?.snap?.();
    const gs=window.AFPGuideHost?.battle?.();
    const e=$('#end .afqv[data-kind]');
    const rendered=e&&!$('#end').classList.contains('hide')&&getComputedStyle(e).display!=='none';
    return {frame:[innerWidth,innerHeight,devicePixelRatio,visualViewport?.scale,visualViewport?.offsetLeft,visualViewport?.offsetTop],
      playing:window.__AF39?.playing?.()===true, mode:window.__AF39?.mode?.(),
      floor:p?.towerFloor??null, battles:p?.battles??null, wins:p?.wins??null, losses:p?.losses??null,
      deployed:gs?.deployed??0, result:rendered?e.dataset.kind:null,
      again:pt($('#end [data-afqv-act="again"]')), go:pt($('#end [data-afqv-act="go"]')),
      card:pt($('#battleRoster .battlePick.energy-ready')), drop:[Math.round(innerWidth*.29),Math.round(d?.lanes?.[1])],
      errors:window.__arenaForgeTickErrors||0, href:location.href};
  })()`);
  const equalPid=()=>assert.equal(adb('shell','pidof',pkg).toString().trim(),pid,'app process changed');
  const startedUrl=(await shot()).href;
  const enforce=(s)=>{
    assert.deepEqual(s.frame,[+width,360,1,1,0,0]);
    assert.equal(s.href,startedUrl);
    assert.equal(s.errors,0,'battle loop error');
  };
  const touch=(type,a,b)=>{
    for(const raw of [a,...(b?[b]:[])])assert(raw.every(Number.isInteger)&&raw[0]>0&&raw[0]<+width&&raw[1]>0&&raw[1]<360);
    adb('shell','input',type,...a.map(String),...(b?[...b.map(String),'380']:[]));
  };
  const wait=async (name,ms,accept)=>{
    const deadline=Date.now()+ms;let s;
    while(Date.now()<deadline){s=await shot();enforce(s);if(accept(s))return s;await sleep(300);}
    throw Error(name+' timed out: '+JSON.stringify(s));
  };
  const mem=(phase,n)=>{
    equalPid();
    const actual=phase==='result'?'home-return':phase==='result-idle'?'home-idle':phase;
    // The legacy sampler has only 'home-return/home-idle' labels; relabel both
    // at collection so the evidence never names a result screen a home screen.
    const raw=join(out,'sample-'+String(n).padStart(2,'0')+'-'+phase+'.sampler-tmp');
    execFileSync('python3',[samplePy,'--package',pkg,'--phase',actual,'--match',String(n),'--expect-pid',pid,'--out',raw],{timeout:35000});
    const data=JSON.parse(readFileSync(raw,'utf8'));
    data.phase=phase;
    const path=raw.replace(/\.sampler-tmp$/,'.json');
    writeFileSync(path,JSON.stringify(data,null,2)+'\n',{flag:'wx'});
    unlinkSync(raw);
    const source='qa/v317-full-audit/b07-current-android/renderer.py';
    const r=JSON.parse(execFileSync('python3',[source,pid,pkg],{timeout:32000,encoding:'utf8'}));
    equalPid();
    const gap=Date.parse(r.observed_utc??'')-Date.parse(data.utc);
    const renderer=r.pid&&gap>=0&&gap<=8000?{...r,app_to_renderer_ms:gap}:
      {reason:r.reason??'renderer sample more than 8 seconds after app sample'};
    return {path,phase,n,renderer};
  };
  const initial=await wait('post-boot stable profile',12000,s=>!s.playing&&Number.isInteger(s.battles)&&Number.isInteger(s.floor));
  const rows=[], metrics=[mem('home-cold',0)];
  const save=()=>writeFile(join(out,'MATCHES.json'),JSON.stringify({scope:'Android KVM app process plus separately attributed WebView renderer if proven',width:Number(width),initial,rows,metrics},null,2)+'\n');
  await save();
  // QA only initial mode-selection fixture, not gameplay; all later replays
  // and all placements use native ADB input. No clock/health/deck changes.
  await read(`(() => {window.__afVsPass=true;try{window.__AFP171Bridge.startGame('tower');return true;}finally{window.__afVsPass=false;}})()`);
  for(let n=1;n<=10;n++){
    const entry=await wait('active Doruk '+n,26000,s=>s.playing&&s.mode==='tower'&&!s.result);
    const deadline=Date.now()+235000;let attempts=0,maxDeployed=0,result;
    while(Date.now()<deadline){
      const x=await shot();enforce(x);maxDeployed=Math.max(maxDeployed,x.deployed);
      if(!x.playing&&x.result){result=x;break;}
      if(x.playing&&x.card&&x.drop.every(Number.isInteger)){
        touch('swipe',x.card,x.drop);attempts++;
      }
      await sleep(570);
    }
    assert(result&&['win','loss'].includes(result.result),'missing natural Doruk result '+n);
    assert(attempts>0&&maxDeployed>0,'no actual card deployed '+n);
    assert.equal(result.battles,initial.battles+n,'expected exactly one terminal result per round');
    if(result.result==='win')assert.equal(result.floor,entry.floor+1,'wrong winning floor progression');
    await sleep(3000);
    const settled=await shot();enforce(settled);assert.equal(settled.result,result.result);
    metrics.push(mem('result',n));
    rows.push({round:n,attempts,maxDeployed,floorBefore:entry.floor,floorAfter:result.floor,result:result.result,battles:result.battles});
    await save();
    if(n===1||n===10)await capture('doruk-result-'+n);
    if(n<10){
      const x=await wait('native replay button '+n,20000,s=>!s.playing&&s.result&&s.again);
      touch('tap',x.again);
    }
  }
  await sleep(61000);
  const idle=await shot();enforce(idle);
  assert(!idle.playing&&idle.result&&idle.battles===initial.battles+10);
  metrics.push(mem('result-idle',10));
  await save();
  await capture('doruk-result-idle');
} finally { ws.close(); }
