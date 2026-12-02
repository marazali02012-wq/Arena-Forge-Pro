'use strict';
// CI-only instrumentation. Never distribute this APK or ship its probe.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..');
const app='com.arenaforgepro.game.m01instrumented';
const out=path.join(root,'native-combat-results');
const htmlPath=path.join(root,'app/src/main/assets/www/index.html');
const javaPath=path.join(root,'app/src/main/java/com/arenaforgepro/game/GameActivity.java');
const exact=(s,a,b)=>{assert.equal(s.split(a).length,2,'anchor mismatch: '+a.slice(0,120));return s.replace(a,b);};
if(process.argv.includes('--prepare')){
  // Reuse the proven desktop fixture, including real movement and ability instrumentation.
  const source=fs.readFileSync(path.join(__dirname,'v310-m01-opposed.cjs'),'utf8');
  const start='const probe = '+String.fromCharCode(96)+'\n';
  const end='\n'+String.fromCharCode(96)+';\nconst html=base.replace(marker,probe+marker);';
  assert.equal(source.split(start).length,2);
  const remainder=source.split(start)[1];
  assert.equal(remainder.split(end).length,2);
  const probe=remainder.split(end)[0];
  assert.ok(probe.includes('duelSetup(lane)')&&probe.includes('duelStep()'));
  const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
  let html=fs.readFileSync(htmlPath,'utf8');
  assert.ok(!html.includes('window.af310AbilityAudit='));
  // Ensure tutorial is bypassed before game initialization; no live-account operations.
  html=exact(html,marker,probe+'\n'+marker);
  fs.writeFileSync(htmlPath,html);
  let java=fs.readFileSync(javaPath,'utf8');
  java=exact(java,'game = new WebView(this);','if (BuildConfig.DEBUG && getPackageName().equals("'+app+'")) WebView.setWebContentsDebuggingEnabled(true);\n        game = new WebView(this);');
  fs.writeFileSync(javaPath,java);
  console.log('Instrumented CI-only WebView fixture prepared');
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
      try{bootReady=await page.evaluate(()=>window.afp309BootReady===true&&!!window.af310AbilityAudit);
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
    snap('guest-after');
    stage('guest entered');
    await bounded('begin fixture',()=>page.evaluate(()=>window.af310AbilityAudit.begin()));
    await page.waitForFunction(()=>window.af310AbilityAudit.sceneReady(),{},{timeout:60000});
    for(const width of [800,740]){
      adb('shell','wm','size','360x'+width);
      await page.waitForFunction(w=>Math.abs(innerWidth-w)<=2&&Math.abs(innerHeight-360)<=2,width,{timeout:30000});
      for(const lane of [0,1,2]){
        const label=width+'-'+lane;
        stage('scenario '+label);
        const initial=await bounded(label+' setup',()=>page.evaluate(l=>window.af310AbilityAudit.duelSetup(l),lane));
        assert.equal(initial.length,4);
        await page.waitForFunction(()=>window.af310AbilityAudit.sceneReady(),{},{timeout:60000});
        const trace=[];let priorFx=0,priorFallen=0,finishedAt=-1;
        for(let i=0;i<600;i++){
          const v=await bounded(label+' frame '+i,()=>page.evaluate(()=>window.af310AbilityAudit.duelStep()),15000);trace.push(v);
          if(i%50===0)stage(label+' frame '+i+' fx='+v.fx+' fallen='+v.fallen);
          if(i===0||i===40||v.fx!==priorFx||v.fallen!==priorFallen||v.diag.hpWrites.some(w=>w.after>w.before)){await sleep(120);snap(label+'-'+String(i).padStart(3,'0'));}
          priorFx=v.fx;priorFallen=v.fallen;
          if(finishedAt<0&&Object.values(v.rows).some(rows=>rows.every(u=>!u.alive)))finishedAt=i;
          if(finishedAt>=0&&i-finishedAt>=30)break;
        }
        const result=await bounded(label+' result',()=>page.evaluate(()=>window.af310AbilityAudit.duelResult()));
        const start=trace[0];
        const moved=Object.fromEntries(['ally','enemy'].map(team=>[team,trace.some(v=>v.rows[team].some((u,i)=>Math.abs(u.x-start.rows[team][i].x)>.05))]));
        const damage=Object.fromEntries(['ally','enemy'].map(team=>[team,Math.max(...trace.map(v=>v.rows[team].reduce((sum,u)=>sum+Math.max(0,56-u.hp),0)))]));
        const gaps=trace.flatMap(v=>Object.values(v.rows).filter(rows=>rows.length===2&&rows.every(u=>u.alive&&u.rig&&u.vis&&Number.isFinite(u.vis.y))).map(rows=>Math.abs(rows[0].vis.y-rows[1].vis.y)));
        const stat={label,moved,damage,minDepthGap:gaps.length?Math.min(...gaps):null,depthSamples:gaps.length,deathObserved:trace.some(v=>v.fallen>0),elimination:finishedAt>=0,fx:result.fx,frames:trace.length,opposedMoves:Object.values(result.movement).reduce((sum,v)=>sum+v.opposed,0),crossings:Object.values(result.movement).flatMap(v=>v.crossings),errors:result.errors};
        cases.push({stat,trace});fs.writeFileSync(path.join(out,'m01-native-combat.json'),JSON.stringify(cases,null,2));console.log('M01 native '+JSON.stringify(stat));
        assert.ok(gaps.length>=100);assert.ok(stat.minDepthGap>=24);
        assert.ok(moved.ally&&moved.enemy);assert.deepEqual(damage,{ally:100,enemy:112});
        assert.ok(stat.fx.some(f=>f.a===0)&&stat.fx.some(f=>f.a===1));
        assert.ok(stat.deathObserved&&stat.elimination&&stat.opposedMoves>0);
        assert.equal(stat.crossings.length,0);assert.equal(stat.errors,0);
      }
    }
    assert.equal(cases.length,6);assert.deepEqual(errors,[]);
  }finally{
    fs.writeFileSync(path.join(out,'page-errors.json'),JSON.stringify(errors));
    fs.writeFileSync(path.join(out,'android-runtime.txt'),adb('logcat','-d','-s','AndroidRuntime:F'));
    try{await bounded('disconnect CDP',()=>browser?.close(),5000);}catch{}
    try{adb('forward','--remove','tcp:'+port);}catch{}
  }
}
main().catch(e=>{console.error(e);try{stage('FAIL '+String(e));fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));snap('failure');}catch{}process.exit(1);});
