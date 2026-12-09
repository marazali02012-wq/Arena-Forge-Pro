import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {writeFile} from 'node:fs/promises';
import {join} from 'node:path';
import {setTimeout as sleep} from 'node:timers/promises';

const deltas = {battles:1,wins:1,credits:50,xp:50};
function validate(before,after) {
  for(const [key,gain] of Object.entries(deltas)){
    assert(Number.isInteger(before[key]) && Number.isInteger(after[key]), key+' not an integer');
    assert.equal(after[key]-before[key],gain,key+' wrong tutorial delta');
  }
}
if(process.argv[2]==='--self-test'){
  const b={battles:0,wins:0,credits:250,xp:0};
  validate(b,{battles:1,wins:1,credits:300,xp:50});
  assert.throws(()=>validate(b,{battles:1,wins:1,credits:350,xp:50}));
  assert.throws(()=>validate(b,{battles:1,wins:0,credits:300,xp:50}));
  assert.throws(()=>validate(b,{battles:1,wins:1,credits:null,xp:50}));
  process.exit(0);
}
const [port,out,width,variant]=process.argv.slice(2);
assert(['exact','fallback'].includes(variant));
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
  const state=()=>read(`(() => {
    const shown=e=>{if(!e?.getClientRects().length)return false;const s=getComputedStyle(e);return s.display!=='none'&&s.visibility!=='hidden';};
    const at=q=>document.querySelector(q);
    const center=e=>{if(!shown(e))return null;const r=e.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2};};
    const text=document.body.innerText;
    const go=at('#afpFtue [data-f="go"]');
    const overlay=at('#afpFtue');
    const bounds=e=>{const r=e?.getBoundingClientRect();return r?[r.x,r.y,r.width,r.height]:null;};
    const hit=(e,p)=>!!(p&&e?.contains(document.elementFromPoint(p.x,p.y)));
    const g=center(go);
    const skip=at('#afpFtue [data-f="skip"]');
    const cardEl=at('#battleRoster .battlePick[data-hero-type="afn_alize_bicakli"].energy-ready') ?? at('#battleRoster .battlePick.energy-ready');
    const card=center(cardEl);
    const zone=at('#afpGuideRing2');
    const drop=center(zone);
    return {
      intro:shown(skip),
      introHit:hit(skip,center(skip)),giftHit:hit(go,g),
      insetSupported:CSS.supports('inset','0'),overlay:bounds(overlay),giftLayer:bounds(at('#afpFtue .f-gift')),
      topAtGift:g?document.elementFromPoint(g.x,g.y)?.id:null,
      userAgent:navigator.userAgent,
      gift:shown(go)&&go.innerText.includes('SAVAŞA BAŞLA')?center(go):null,
      playing:window.__AF39?.playing?.()===true,
      clock:at('#matchTime')?.textContent?.trim(),
      enemyHp:at('#enemyTowerScore')?.textContent?.trim(),portalPercent:at('#wave')?.textContent?.trim(),
      deployed:window.AFPGuideHost?.battle?.()?.deployed,
      stage1:text.includes('İLK SAVAŞ · 1/2'),stage2:text.includes('İLK SAVAŞ · 2/2'),
      won:(()=>{const img=at('#end .afqv[data-kind="win"] .afqv-emb img[alt="ZAFER"]');const legacy=at("#endTitle");return (shown(img)&&img.complete&&img.naturalWidth>0)||(shown(legacy)&&legacy.innerText.trim()==="ZAFER!");})(),
      card,cardHit:hit(cardEl,card),guideDrop:drop,guideBounds:bounds(zone),
      resultPanel:bounds(at('#end .afqv[data-kind="win"]')),
      resultContinueHit:hit(at('#end .afqv [data-afqv-act="go"]'),center(at('#end .afqv [data-afqv-act="go"]'))),
      viewport:[innerWidth,innerHeight],
      pixelRatio:devicePixelRatio,
      visualViewport:visualViewport?[visualViewport.scale,visualViewport.offsetLeft,visualViewport.offsetTop]:null
    };
  })()`);
  const poll=async(label,ms,predicate)=>{
    const end=Date.now()+ms;let x;
    while(Date.now()<end){
      x=await state();if(predicate(x))return x;
      await sleep(250);
    }
    throw Error(label+' not observed; last='+JSON.stringify(x));
  };
  const frame=()=>{
    const data=execFileSync('adb',['exec-out','screencap','-p'],{timeout:10000,maxBuffer:16*1024*1024});
    assert.equal(data.subarray(1,4).toString(),'PNG');
    return data;
  };
  const screenshot=async(name)=>writeFile(join(out,name+'-'+width+'.png'),frame());
  const point=(p,v)=>{
    const image=frame();
    assert.equal(image.readUInt32BE(16),+width);
    assert.equal(image.readUInt32BE(20),360);
    assert.equal(v.pixelRatio,1,'native input needs one-to-one density');
    assert.deepEqual(v.viewport,[+width,360]);
    assert.deepEqual(v.visualViewport,[1,0,0]);
    assert(p&&p.x>0&&p.y>0&&p.x<v.viewport[0]&&p.y<v.viewport[1],'point outside the visible viewport');
    return [String(Math.round(p.x)),String(Math.round(p.y))];
  };
  const native=(...args)=>execFileSync('adb',['shell','input',...args],{timeout:12000});
  const counts=()=>read(`(() => {
    const p=window.__AFP171Bridge?.getProfile?.();
    return p?{battles:p.battles,wins:p.wins,credits:p.credits,xp:p.xp}:null;
  })()`);
  // Read-only diagnostics. Never store image data, access tokens or profile contents.
  const cardArt=()=>read(`(() => {
    const brief=(v)=>{
      if(typeof v!=='string'||!v)return null;
      let h=2166136261;
      for(let i=0;i<v.length;i++) h=Math.imul(h^v.charCodeAt(i),16777619);
      const kind=v.startsWith('data:')?(v.slice(5,v.indexOf(';')).slice(0,35)||'data'):v.startsWith('blob:')?'blob':v.startsWith('http')?'http':'relative';
      return {kind,len:v.length,hash:(h>>>0).toString(16)};
    };
    const clip=(x)=>{const r=x.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(n=>Math.round(n*10)/10);};
    return [...document.querySelectorAll('#battleRoster .battlePick')].map(b=>{
      const type=b.dataset.heroType, img=b.querySelector('img'), a=typeof afHeroArtSource==='function'?afHeroArtSource(type):type;
      const cs=img?getComputedStyle(img):null, c=getComputedStyle(b);
      const g=b.querySelector('.af215-group-art'), gs=g?getComputedStyle(g):null;
      const sources={
        minionCards:brief(window.AFP94_MINION_CARDS?.[type]),
        shell:brief(typeof AF324!=='undefined'&&AF324&&typeof AF324.portrait==='function'?AF324.portrait(type):''),
        portraits:brief(typeof HERO_PORTRAITS!=='undefined'&&HERO_PORTRAITS[a]),
        af37Img:brief(window.AF37_IMG?.[a]),
        af37Full:brief(window.AF37_FULL?.[a])
      };
      const effective=brief(img?.currentSrc||img?.src),match=Object.entries(sources).filter(([,v])=>v&&effective&&v.len===effective.len&&v.hash===effective.hash).map(([k])=>k);
      return {type,aria:b.getAttribute('aria-label'),button:clip(b),buttonStyle:{backgroundSize:c.backgroundSize,backgroundPosition:c.backgroundPosition,background:brief(c.backgroundImage)},
        group:g?{rect:clip(g),background:gs.backgroundImage!=='none',fit:gs.backgroundSize,display:gs.display}:null,img:img?{source:effective,match,loaded:img.complete,natural:[img.naturalWidth,img.naturalHeight],rect:clip(img),fit:cs.objectFit,position:cs.objectPosition,opacity:cs.opacity,display:cs.display,clip:cs.clipPath,filter:cs.filter}:null,sources};
    });
  })()`);
  const requireFit=(cards)=>{
    let images=0;
    for(const c of cards){
      if(c.group){
        const [gx,gy,gw,gh]=c.group.rect,[bx,by,bw,bh]=c.button;
        assert(c.group.background&&c.group.display!=='none'&&gw>=bw*.65&&gh>=bh*.65&&
          gx>=bx-2&&gy>=by-2&&gx+gw<=bx+bw+2&&gy+gh<=by+bh+2,
          'group portrait not contained: '+JSON.stringify({t:c.type,group:c.group,button:c.button}));
      }
      if(!c.img)continue;
      images++;
      const [x,y,w,h]=c.img.rect,[X,Y,W,H]=c.button;
      assert(c.img.loaded&&c.img.natural[0]>0&&c.img.natural[1]>0,'missing image: '+c.type);
      assert(w>=W*.65&&h>=H*.65&&x>=X-2&&y>=Y-2&&x+w<=X+W+2&&y+h<=Y+H+2,
        'portrait not contained: '+JSON.stringify({t:c.type,rect:c.img.rect,button:c.button}));
    }
    assert(images>0,'no direct portraits sampled');
  };
  const evidence={variant};
  const save=()=>writeFile(join(out,'training-'+width+'.json'),JSON.stringify(evidence,null,2)+'\n');
  evidence.intro=await poll('opening story DOM',30000,s=>s.intro);await save();
  await sleep(1450);
  await screenshot('tutorial-story');
  const gift=await poll('gift screen',30000,s=>s.gift);
  evidence.gift=gift;
  evidence.before=await counts();await save();
  assert(evidence.before&&evidence.before.battles===0&&evidence.before.wins===0,'not a fresh guest');
  await sleep(2000); // allow the emulator compositor to present the gift screen
  await screenshot('tutorial-gift');
  if(!gift.giftHit || !evidence.intro.introHit){
    if(variant==='exact' && !gift.insetSupported && !gift.giftHit){
      evidence.outcome='legacy-inset-visibility-red';await save();
      console.log('Exact source RED: inset unsupported and gift not hit-testable');process.exit(0);
    }
    throw Error('FTUE control is behind another element: '+JSON.stringify(gift));
  }
  native('tap',...point(gift.gift,gift));
  const s=await poll('training, deploy step',35000,s=>s.playing&&s.stage1&&s.card&&s.cardHit&&s.guideDrop);
  await sleep(1300);
  await screenshot('tutorial-training');
  evidence.cardArtBefore=await cardArt();await save();requireFit(evidence.cardArtBefore);
  assert.match(s.clock,/^\d{2}:\d{2}$/);
  assert.notEqual(s.clock,'00:00');
  assert.deepEqual([s.enemyHp,s.portalPercent],['10186','26%'],'first visible training portal does not reflect its initialized HP');
  evidence.idle=[];
  for(let sample=0;sample<6;sample++){
    await sleep(2000);
    const now=await state();
    const counters=await counts();
    evidence.idle.push({clock:now.clock,enemyHp:now.enemyHp,portalPercent:now.portalPercent,deployed:now.deployed,playing:now.playing,stage1:now.stage1,counters});await save();
    assert(now.playing&&now.stage1&&!now.won&&now.deployed===0,'tutorial left deployment before input');
    assert.equal(now.clock,s.clock,'idle match clock advanced before the first card');
    assert.deepEqual([now.enemyHp,now.portalPercent],[s.enemyHp,s.portalPercent],'waiting alone changed portal HUD');
    assert.deepEqual(counters,evidence.before,'idle changed reward counters');
  }
  await screenshot('tutorial-idle-stable');
  const target=await poll('visible card and highlighted drop zone',10000,s=>s.playing&&s.stage1&&s.card&&s.cardHit&&s.guideDrop);
  const from=point(target.card,target),to=point(target.guideDrop,target);
  evidence.touch={source:'Android input',from,to,guideBounds:target.guideBounds,viewport:target.viewport};await save();
  native('swipe',...from,...to,'450');
  await poll('training, unit deployed',15000,s=>s.playing&&s.stage2);
  await screenshot('tutorial-deployed');
  evidence.resumed=await poll('clock resumed after real deployment',10000,x=>x.playing&&x.clock!==s.clock&&x.deployed>0);
  await save();
  await screenshot('tutorial-clock-resumed');
  evidence.cardArtAfter=await cardArt();await save();requireFit(evidence.cardArtAfter);
  await poll('natural tutorial victory',120000,s=>!s.playing&&s.won);
  evidence.victory=await poll('full visible results and hittable Continue',12000,s=>!s.playing&&s.won&&s.resultContinueHit&&
    s.resultPanel?.every((n,i)=>Math.abs(n-[0,0,s.viewport[0],s.viewport[1]][i])<=1));
  await save();
  await sleep(2500);
  await screenshot('tutorial-victory');
  await sleep(1400);
  await screenshot('tutorial-victory-late');
  const end=Date.now()+8000;
  let verdict;
  do{
    evidence.after=await counts();await save();
    try{validate(evidence.before,evidence.after);verdict=null;break;}catch(e){verdict=e;}
    await sleep(250);
  }while(Date.now()<end);
  if(verdict)throw verdict;
  evidence.outcome='natural-win';await save();
  console.log('Natural training and earned progress verified at '+width);
}finally{ws.close();}
