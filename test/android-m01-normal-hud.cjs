'use strict';
// CI-only normal UI path: isolated offline guest, no injected combat probe.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..');
const app='com.arenaforgepro.game.m01hudqa';
const out=path.join(root,'native-hud-results');
const htmlPath=path.join(root,'app/src/main/assets/www/index.html');
const javaPath=path.join(root,'app/src/main/java/com/arenaforgepro/game/GameActivity.java');
const exact=(s,a,b)=>{assert.equal(s.split(a).length,2,'anchor mismatch: '+a.slice(0,120));return s.replace(a,b);};
if(process.argv.includes('--prepare')){
  // Preserve the normal R3 game bytes. Only the isolated DEBUG Activity gets CDP.
  const html=fs.readFileSync(htmlPath,'utf8');
  assert.ok(!html.includes('window.af310AbilityAudit='),'combat probe leaked into normal HUD test');
  let java=fs.readFileSync(javaPath,'utf8');
  java=exact(java,'game = new WebView(this);','if (BuildConfig.DEBUG && getPackageName().equals("'+app+'")) WebView.setWebContentsDebuggingEnabled(true);\n        game = new WebView(this);');
  fs.writeFileSync(javaPath,java);
  console.log('Normal HUD QA: unchanged HTML, isolated debug WebView prepared');
  process.exit(0);
}
const {connectWebView}=require('./webview-cdp-qa.cjs');
const adb=(...args)=>execFileSync('adb',args,{encoding:'utf8',timeout:30000}).trim();
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const stage=(name)=>{const line=new Date().toISOString()+' '+name;console.log(line);fs.appendFileSync(path.join(out,'stages.log'),line+'\n');};
async function bounded(name,operation,ms=30000){
  let timer;
  try{return await Promise.race([Promise.resolve().then(operation),new Promise((_,reject)=>{timer=setTimeout(()=>reject(Error('QA deadline: '+name+' ('+ms+'ms)')),ms);})]);}
  finally{clearTimeout(timer);}
}
const snap=(name)=>{fs.writeFileSync(path.join(out,name+'.png'),execFileSync('adb',['exec-out','screencap','-p'],{timeout:30000,maxBuffer:8*1024*1024}));};
async function main(){
  fs.mkdirSync(out,{recursive:true});
  stage('install APK');
  adb('install',path.join(root,'app/build/outputs/apk/debug/app-debug.apk'));
  adb('shell','wm','density','160');
  adb('shell','wm','size','360x800');
  adb('shell','svc','wifi','disable');
  adb('shell','svc','data','disable');
  adb('logcat','-c');
  adb('shell','am','start','-W','-n',app+'/com.arenaforgepro.game.GameActivity');
  let pid='';
  for(let i=0;i<60;i++){try{pid=adb('shell','pidof',app).split(/\s+/)[0];if(/^\d+$/.test(pid))break;}catch{}await sleep(500);}
  assert.match(pid,/^\d+$/);
  stage('ADB CDP socket pid='+pid);
  const port=adb('forward','tcp:0','localabstract:webview_devtools_remote_'+pid);
  try{fs.writeFileSync(path.join(out,'unix-sockets.txt'),adb('shell','cat','/proc/net/unix'));}catch(e){stage('socket listing unavailable '+e.message);}
  assert.match(port,/^\d+$/);
  let browser;
  const cases=[],errors=[];
  try{
    const endpoint='http://127.0.0.1:'+port;
    browser=await connectWebView(endpoint,{stage,sleep,accept:t=>t.type==='page'&&t.url.includes('appassets.androidplatform.net')&&t.url.includes('/assets/www/index.html')});
    const page=browser;
    stage('direct WebView page CDP connected');
    page.on('pageerror',e=>errors.push(String(e)));
    page.on('console',m=>{if(/\[AF285\].*(etki|hata)|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text());});
    // Cold boot parses ~69 MB of inline assets/scripts. Retry read-only readiness,
    // never retry state-changing battle actions on a transport timeout.
    const bootDeadline=Date.now()+120000;
    let bootReady=false,bootLast='';
    while(Date.now()<bootDeadline){
      try{bootReady=await page.evaluate(()=>window.afp309BootReady===true&&typeof window.__AFP171Bridge?.isPlaying==='function');
          if(bootReady)break;bootLast='game not ready';}
      catch(e){if(!String(e).includes('CDP timeout: Runtime.evaluate'))throw e;bootLast=String(e);}
      stage('boot probe: '+bootLast);
      await sleep(500);
    }
    assert.ok(bootReady,'native cold boot deadline: '+bootLast);
    stage('game boot ready');
    await bounded('tutorial flag',()=>page.evaluate(()=>localStorage.setItem('afpFtueOffV1','1')));
    // Locate the actual Android accessibility button; do not rely on a stale DOM
    // node or assume fixed coordinates. Earlier native boot XML exposes this node.
    function guestNode(xml){
      const nodes=xml.match(/<node\b[^>]*>/g)||[];
      return nodes.find(n=>/text="Misafir olarak oyna[^"]*"/.test(n)&&n.includes('class="android.widget.Button"')&&n.includes('clickable="true"')&&n.includes('enabled="true"'));
    }
    const guestDeadline=Date.now()+45000;
    let tap=null;
    while(Date.now()<guestDeadline){
      try{
        adb('shell','uiautomator','dump','/sdcard/m01-guest.xml');
        const xml=adb('shell','cat','/sdcard/m01-guest.xml');
        fs.writeFileSync(path.join(out,'guest-before.xml'),xml);
        const node=guestNode(xml),bounds=node?.match(/bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"/);
        if(bounds){const [,l,t,r,b]=bounds.map(Number);if(r>l&&b>t){tap={x:Math.round((l+r)/2),y:Math.round((t+b)/2)};break;}}
      }catch(e){stage('guest accessibility probe '+String(e));}
      await sleep(500);
    }
    assert.ok(tap,'Android accessibility guest button missing');
    stage('guest accessibility tap '+JSON.stringify(tap));snap('guest-before');
    adb('shell','input','tap',String(tap.x),String(tap.y));
    let guestGone=false;
    const exitDeadline=Date.now()+45000;
    while(Date.now()<exitDeadline){
      try{
        adb('shell','uiautomator','dump','/sdcard/m01-guest.xml');
        const xml=adb('shell','cat','/sdcard/m01-guest.xml');
        fs.writeFileSync(path.join(out,'guest-after.xml'),xml);
        if(!guestNode(xml)){guestGone=true;break;}
      }catch(e){stage('guest exit probe '+String(e));}
      await sleep(500);
    }
    assert.ok(guestGone,'guest login remains visible after actual tap');
    snap('guest-accessibility-gone');
    // An inaccessible/disabled guest button is NOT proof that the entry curtain
    // was removed. Require the actual DOM host to disappear, then use real taps.
    function uiRead(selector){
      // The current AF207 home is in an open ShadowRoot. Resolve the real
      // public control, not the obsolete legacy map selector.
      const parts=selector.split(' >>> ');
      let el=document.querySelector(parts[0]);
      for(const part of parts.slice(1))el=el?.shadowRoot?.querySelector(part);

      if(!el)return {selector,exists:false,visible:false,hit:false};
      const r=el.getBoundingClientRect(),anc=[];
      let visible=r.width>0&&r.height>0;
      for(let p=el;p;p=p.parentElement||p.getRootNode()?.host||null){
        const c=getComputedStyle(p);
        if(c.display==='none'||c.visibility!=='visible'||Number(c.opacity)<=.01)visible=false;
        anc.push({id:p.id||'',tag:p.tagName,classes:String(p.className||'').slice(0,240),
          hidden:p.hidden===true,display:c.display,visibility:c.visibility,opacity:c.opacity,
          z:c.zIndex,pointer:c.pointerEvents});
      }
      const x=r.left+r.width/2,y=r.top+r.height/2;
      let top=document.elementFromPoint(x,y);
      // Preserve overlay occlusion. Descend only the actually hit shadow host.
      for(let i=0;i<8&&top?.shadowRoot;i++){
        const next=top.shadowRoot.elementFromPoint(x,y);
        if(!next||next===top)break;
        top=next;
      }
      const hit=!!top&&(top===el||el.contains(top));
      return {selector,exists:true,visible,hit,disabled:el.disabled===true,
        ariaDisabled:el.getAttribute('aria-disabled'),text:el.textContent.trim().slice(0,100),
        rect:{x:r.left,y:r.top,w:r.width,h:r.height},center:{x,y},
        top:top?{id:top.id||'',tag:top.tagName,classes:String(top.className||'').slice(0,180)}:null,anc};
    }
    // CDP serializes function source, so the selector helper must be self-contained.
    async function target(selector){
      return page.evaluate(uiRead,selector);
    }
    async function record(label){
      const state=await page.evaluate(()=>{
        const h=document.getElementById('hud'),c=document.getElementById('game');
        return {width:innerWidth,height:innerHeight,dpr:devicePixelRatio,entry:!!document.getElementById('afqEntry'),
          ready:window.__AFPBattleSceneFrameReady===true,playing:window.__AFP171Bridge.isPlaying()===true,
          htmlClass:document.documentElement.className,bodyClass:document.body.className,
          hudClass:h?.className,stageClass:document.getElementById('stage')?.className,
          webview:navigator.userAgent,homeReady:document.getElementById('af207Mount')?.dataset.ready,
          homeRoot:!!document.getElementById('af207Mount')?.shadowRoot,
          homeApi:!!window.AFPHomeV207,
          homeButtons:document.getElementById('af207Mount')?.shadowRoot?.querySelectorAll('button').length||0,
          canvas:{w:c?.width,h:c?.height},hand:document.querySelectorAll('#battleRoster .battlePick').length,
          timers:document.getElementById('matchTime')?.textContent};
      });
      const controls={};
      for(const sel of ['#afqEntry','#afwmWorldScreen','#af207Mount','#af207Mount >>> .frame','#af207Mount >>> .dock [data-home-action="mode:arena"]','#afxModeScreen','#battlePrepOverlay','#game','#hud','#duelHeader','#homeTowerScore','#enemyTowerScore','#matchTime','#gold','#battleRoster','#skill','#skill2','#battleRoster .battlePick','#afpMOQCancel','#rotatePrompt']){
        controls[sel]=await target(sel);
      }
      const row={label,state,controls};cases.push(row);
      fs.writeFileSync(path.join(out,'normal-hud.json'),JSON.stringify(cases,null,2));
      snap(label);
      stage('HUD '+label+' '+JSON.stringify({state,hud:controls['#hud'],skill:controls['#skill']}));
      return row;
    }
    async function tapVisible(selector,label){
      const until=Date.now()+60000;
      let v;
      while(Date.now()<until){
        v=await target(selector);
        if(v.visible&&v.hit&&!v.disabled&&v.ariaDisabled!=='true')break;
        await sleep(300);
      }
      assert.ok(v?.visible&&v.hit&&!v.disabled&&v.ariaDisabled!=='true','not actionable '+selector+' '+JSON.stringify(v));
      fs.writeFileSync(path.join(out,label+'-target.json'),JSON.stringify(v,null,2));
      const size=await page.evaluate(()=>({w:innerWidth,h:innerHeight}));
      // The emulator uses density 160 and full landscape viewport. Refuse an
      // offset or scaling mismatch instead of tapping an unrelated control.
      assert.ok(Math.abs(size.w-800)<=2&&Math.abs(size.h-360)<=2,'unexpected touch viewport '+JSON.stringify(size));
      adb('shell','input','tap',String(Math.round(v.center.x)),String(Math.round(v.center.y)));
      stage('physical tap '+label+' '+JSON.stringify(v.center));
    }
    await page.waitForFunction(()=>!document.getElementById('afqEntry'),undefined,{timeout:120000});
    await record('guest-dom-removed');
    await tapVisible('#af207Mount >>> .dock [data-home-action="mode:arena"]','arena-home');
    await record('arena-map-tapped');
    await tapVisible('#afxModeScreen [data-afx-ms="start"]','arena-start');
    await record('arena-start-tapped');
    await tapVisible('#hmdStartBattle','deck-start');
    await record('deck-start-tapped');
    // Guest offline matchmaking follows the game's own fallback. No direct
    // startGame(), no queue bypass, no fabricated result or HP writes.
    await page.waitForFunction(()=>window.__AFP171Bridge.isPlaying()===true,undefined,{timeout:170000});
    await page.waitForFunction(()=>window.__AFPBattleSceneFrameReady===true,undefined,{timeout:60000});
    await sleep(500);
    const live800=await record('live-800');
    await sleep(1500);
    const stable800=await record('live-800-stable');
    adb('shell','wm','size','360x740');
    await page.waitForFunction(()=>Math.abs(innerWidth-740)<=2&&Math.abs(innerHeight-360)<=2,undefined,{timeout:30000});
    await sleep(1000);
    const live740=await record('live-740');
    for(const row of [live800,stable800,live740]){
      assert.ok(row.state.playing&&row.state.ready&&!row.state.entry,row.label+' no live normal game');
      assert.equal(row.state.hand,5,row.label+' initial hand not five cards');
      for(const sel of ['#hud','#duelHeader','#homeTowerScore','#enemyTowerScore','#matchTime','#gold','#battleRoster','#skill','#skill2','#battleRoster .battlePick']){
        const v=row.controls[sel],r=v.rect;
        assert.ok(v.visible&&r,row.label+' hidden '+sel);
        assert.ok(r.x>=-2&&r.y>=-2&&r.x+r.w<=row.state.width+2&&r.y+r.h<=row.state.height+2,row.label+' outside viewport '+sel);
      }
      // Spell controls must be visible; hit-test is recorded independently of cooldown.
    }
    assert.deepEqual(errors,[]);
    stage('NORMAL_HUD_VISIBLE_DOM_GATE_PASSED');

  }finally{
    if(browser){try{const state=await browser.evaluate(()=>({entry:!!document.getElementById('afqEntry'),body:document.body.className,html:document.documentElement.className,hud:document.getElementById('hud')?.className,playing:window.__AFP171Bridge?.isPlaying?.(),ready:window.__AFPBattleSceneFrameReady,homeReady:document.getElementById('af207Mount')?.dataset.ready,homeRoot:!!document.getElementById('af207Mount')?.shadowRoot,homeApi:!!window.AFPHomeV207,homeButtonCount:document.getElementById('af207Mount')?.shadowRoot?.querySelectorAll('button').length||0,webview:navigator.userAgent,visibleButtons:[...document.querySelectorAll('button'),...(document.getElementById('af207Mount')?.shadowRoot?.querySelectorAll('button')||[])].filter(e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>0&&r.height>0&&c.visibility==='visible'&&c.display!=='none';}).slice(0,80).map(e=>({id:e.id,text:e.textContent.trim().slice(0,80)}))}));fs.writeFileSync(path.join(out,'last-ui.json'),JSON.stringify(state,null,2));}catch(e){stage('last UI capture '+String(e));}}
    fs.writeFileSync(path.join(out,'page-errors.json'),JSON.stringify(errors));
    fs.writeFileSync(path.join(out,'android-runtime.txt'),adb('logcat','-d','-s','AndroidRuntime:F'));
    try{await bounded('disconnect CDP',()=>browser?.close(),5000);}catch{}
    try{adb('forward','--remove','tcp:'+port);}catch{}
  }
}
main().catch(e=>{console.error(e);try{stage('FAIL '+String(e));fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));snap('failure');}catch{}process.exit(1);});
