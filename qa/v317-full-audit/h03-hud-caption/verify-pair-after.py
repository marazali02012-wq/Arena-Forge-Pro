"""Two independent Chromium contexts use the game queue adapter and actual battle controls against a loopback server only."""
import os,json,hashlib,sys,time
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha256(src).hexdigest()
variant=os.environ.get('QA_VARIANT','fixed')
assert variant in ('stock','fixed')
assert sha=={'stock':'256c06a6432622f8907e89c71876974b161c770eae0b22eb26a2b2bcee98350e','fixed':'78a6de2eec1b5c4e489b9fd66efd2bb2116541e0fd9e8907afddb58aef7daf2c'}[variant]
gate=b"if(software){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}"
assert src.count(gate)==1
src=src.replace(gate,b"if(software&&!window.__qaOnlySoftwareGL){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}")
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(marker)==1
src=src.replace(marker,b"afp36086OnlineArenaKey=()=>AF349_ARENA_ROTATION[0]; window.__qaDepthMode=()=>af321Mode; window.__qaFullEnergy=()=>{energyCap=enemyEnergyCap=10;gold=enemyEnergy=10;updateHUD();renderBattleRoster();};\nwindow.__qaDepthSetup=()=>{const targets=['af37_tas_devi','afn_zincir_kiran'];for(const x of targets)profile.unlocked[x]=true;\n        const old=preparedDeckTypes.filter(t=>!targets.includes(t));preparedDeckTypes=[...targets,...old].slice(0,12);\n        if(!targets.every(isUnlocked)||preparedDeckTypes.length!==12)throw Error('Local test deck unavailable');\n        persistPreparedDeck(); const origBuild=buildBattleDeck; buildBattleDeck=function(...args){for(const x of targets)profile.unlocked[x]=true;preparedDeckTypes=[...targets,...preparedDeckTypes.filter(t=>!targets.includes(t))].slice(0,12); const k=origBuild.apply(this,args);for(let i=0;i<targets.length;i++){const j=battleDeckQueue.findIndex(id=>battleCardMap[id]?.type===targets[i]);if(j>=0){const slot=battleHandSlots.length-1-i;const tmp=battleHandSlots[slot];battleHandSlots[slot]=battleDeckQueue[j];battleDeckQueue[j]=tmp;}}window.__qaInDeck=Object.values(battleCardMap).map(c=>c.type);return k;}; window.__qaDepthLog=[];const oldCuts=af316DepthCuts;\n        af316DepthCuts=function(order){const c=oldCuts(order);if(c&&__qaDepthLog.length<220){const tracked=order.filter(u=>targets.includes(u.heroType)); if(tracked.some(u=>u.heroType===targets[0]))__qaDepthLog.push({c,time:elapsed,mode:af321Mode,units:tracked.map(u=>({type:u.heroType,team:u.team,lane:u.lane,x:u.x,hp:u.hp}))});}return c;};\n        };\n"+marker)
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*_): pass
    def do_GET(self):
        if self.path!='/':self.send_error(404);return
        self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
        try:self.wfile.write(src)
        except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=sv.serve_forever,daemon=True).start()
origin=f'http://127.0.0.1:{sv.server_port}/'
out=Path('proof-'+variant);out.mkdir(exist_ok=True)
def tap(p,target):
    target.wait_for(state='visible',timeout=7000)
    b=target.bounding_box()
    assert b and target.is_enabled()
    p.mouse.click(b['x']+b['width']/2,b['y']+b['height']/2)
def state(p):
    return p.evaluate("""()=>{const c=window.__AFPOnlineContext||{},p=__AFP171Bridge.getProfile();return {active:!!c.active,localBot:!!c.localBot,room:c.matchId||null,seat:c.seat||null,authority:!!c.authority,trophies:p.trophies||0,wins:p.wins||0,losses:p.af328?.stats?.losses||0,credits:p.credits||0,settled:(p.afpSettledOnlineMatchesV1||[]).filter(id=>id===c.matchId).length,conceded:!!c.conceded,concedePaid:!!c.concedeTrophyApplied,elapsed:document.querySelector('#matchTime')?.textContent,timerVisible:getComputedStyle(document.querySelector('#matchTime')).visibility,ready:!!window.__AFPBattleSceneArtReady,net:window.__qaWsEvents||[],final:c.final?.winnerSeat??null,resultApplied:!!c.resultApplied,consensus:c.confirmedOutcome?.out||null,reason:c.final?.resultReason||null,homeReceipt:window.__qaHomeReceipt||[],history:p.af328?.history?.slice(0,1).map(h=>({result:h.res,forfeit:!!h.forfeit,cups:h.cups}))||[],dailyBattles:p.battles||0,weekBattles:p.af328?.weekly?.progress?.battles||0,persistedLosses:JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}').af328?.stats?.losses||0};}""")
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'])
    clients=[];errors=[]
    for label,width in [('A',740),('B',800)]:
        cx=b.new_context(viewport={'width':width,'height':360})
        cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) or r.request.url.startswith('data:') else r.abort())
        cx.add_init_script("""(()=>{
         localStorage.setItem('afpFtueOffV1','1');window.__qaOnlySoftwareGL=true;
         window.__qaWsEvents=[];
         window.WebSocket=new Proxy(WebSocket,{construct(Target,args){
           const wanted=new URL(args[0]);
           __qaWsEvents.push('construct');
           if(wanted.origin!=='wss://arena-forge-online-server.onrender.com'||wanted.pathname!=='/ws')throw new Error('Only the local QA WebSocket is reachable');
           const x=new Target('ws://127.0.0.1:27861/ws',...args.slice(1));
           window.__qaCurrentLocalSocket=x;
           for(const n of ['open','error','close'])x.addEventListener(n,e=>__qaWsEvents.push(n+(e.code?':'+e.code:'')));
           x.addEventListener('message',e=>{try{const j=JSON.parse(e.data);if(!['battle_state','pong','peer_presence'].includes(j.type)&&__qaWsEvents.length<100)__qaWsEvents.push(j.type);}catch(_){}});
           return x;
         }});
        })()""")
        p=cx.new_page();p.on('pageerror',lambda err:errors.append(str(err)))
        p.on('console',lambda msg:print('CONSOLE',msg.text[:400],flush=True) if 'WebSocket' in msg.text or '[AFP eşleşme]' in msg.text else None)
        p.goto(origin,wait_until='load',timeout=90000)
        p.wait_for_function('window.afp309BootReady===true')
        tap(p,p.locator('button[data-act=guest]').first)
        p.wait_for_function('window.AFPHomeV207.state().visible')
        p.evaluate("""l=>{profile.trophies=100;saveProfile();AFPHomeV207.refresh();window.__qaHomeReceipt=[];window.addEventListener('afp:trophies-changed',()=>{const home=AFPHomeV207; if(home.state().visible){__qaHomeReceipt.push({saved:profile.trophies, visible:Number(home.root.querySelector('[data-value=trophies]').textContent)});}});localStorage.setItem('afpSupabaseSessionV1',JSON.stringify({access_token:l.repeat(36),expires_at:Math.floor(Date.now()/1000)+3600}));}""",label)
        p.evaluate("()=>window.__qaDepthSetup()")
        read=p.evaluate('''()=>({queue:typeof window.AFPModeQueueV2?.startModeQueue,online:window.AFPModeNetworkV1?.getReadiness?.(),isGuest:window.AFPModeNetworkV1?.isGuest?.()})''')
        print(label,read,flush=True)
        clients.append((p,label,width))
    for p,label,width in clients:
        print(label,p.evaluate("()=>window.AFPModeQueueV2.startModeQueue('arena','arena')"),flush=True)
        if label=='A':p.wait_for_function("__qaWsEvents.includes('queue_waiting')",timeout=10000)
    for p,label,width in clients:
        try:p.wait_for_function('window.__AFPOnlineContext?.active && !__AFPOnlineContext.localBot && document.querySelector("#hud.battle-live:not(.hide)")',timeout=18000)
        except Exception:
            p.screenshot(path=out/f'{label}-RED.png')
            print(label,state(p),p.locator('body').inner_text()[:1200],flush=True);raise
    start=[state(p) for p,_,_ in clients]
    print('start',json.dumps(start),flush=True)
    assert start[0]['room'] and start[0]['room']==start[1]['room'] and {x['seat'] for x in start}=={1,2} and sum(x['authority'] for x in start)==1
    assert all(x['ready'] and x['timerVisible']=='visible' and 'match_found' in x['net'] for x in start)
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-BATTLE.png')
    host=next(p for (p,_,_),x in zip(clients,start) if x['seat']==1)
    away=next(p for (p,_,_),x in zip(clients,start) if x['seat']==2)
    def board(p):
        return p.evaluate("""()=>({snap:window.__AFP295Debug.snap(),left:document.querySelector('#homeTowerScore').textContent,right:document.querySelector('#enemyTowerScore').textContent,energy:document.querySelector('#gold').textContent})""")
    def cast_card(p,lane,selector=""):
        card=p.locator('#battleRoster .battlePick.energy-ready'+selector+':visible').first
        if not card.count():return False
        rect=card.bounding_box(timeout=1500)
        if not rect:return False
        b=board(p);w=p.viewport_size['width'];y=b['snap']['lanes'][lane]
        if not isinstance(y,(int,float)):return False
        x0,y0=rect['x']+rect['width']/2,rect['y']+rect['height']/2
        p.mouse.move(x0,y0);p.mouse.down();p.mouse.move(w*.37,y,steps=10);p.mouse.up()
        return True

    targets={host:'af37_tas_devi',away:'afn_zincir_kiran'}
    used={host:0,away:0}
    host.evaluate("__qaFullEnergy()");away.evaluate("__qaFullEnergy()");
    t=time.monotonic();last=-8
    def peek(p):return p.evaluate("""()=>({m:__qaDepthMode(), log:__qaDepthLog.length, deck:window.__qaInDeck, hand:[...document.querySelectorAll('#battleRoster .battlePick')].map(x=>[x.dataset.heroType,x.title]),hp:__AFP295Debug.snap().units})""")
    while time.monotonic()-t < 25:
      logs=[p.evaluate('__qaDepthLog.length') for p in (host,away)]
      if used[host] and used[away] and any(p.evaluate("__qaDepthLog.some(r=>r.units.some(u=>u.type==='af37_tas_devi')&&r.units.some(u=>u.type==='afn_zincir_kiran'))") for p in (host,away)): 
        for p,l,_ in clients:p.screenshot(path=out/f'{l}-OVERLAP.png')
        break
      a,bread=peek(host),peek(away)
      giant=next((x for x in a['hp'] if x['t']==targets[host]),None)
      if not used[host] and away.locator('#battleRoster .battlePick.energy-ready[data-hero-type="afn_zincir_kiran"]:visible').count():
        if cast_card(host,0,'[data-hero-type="'+targets[host]+'"]'):used[host]+=1
        elif not any(x[0]==targets[host] for x in a['hand']):cast_card(host,0)
      if not used[away]:
        if giant and cast_card(away,1,'[data-hero-type="'+targets[away]+'"]'):used[away]+=1
        elif not any(x[0]==targets[away] for x in bread['hand']):cast_card(away,0)
      if time.monotonic()-t-last>=5:
        print('probe',round(time.monotonic()-t),used[host],used[away],a,bread,flush=True);last=time.monotonic()-t
      host.wait_for_timeout(150)
    proof=[p.evaluate('__qaDepthLog') for p,_,_ in clients]

    bounds=lambda p:p.evaluate("""()=>{const read=id=>{const e=document.getElementById(id),r=e.getBoundingClientRect(),v=getComputedStyle(e);return {name:e.textContent,rect:[r.x,r.y,r.width,r.height],opacity:+v.opacity,vis:v.visibility,display:v.display};};
      return {arena:__AFP295Debug.snap().key, timer:read('matchTime'),mode:read('battleProMode'),event:read('battleProEvent'),notice:document.querySelector('#battleProStrip').classList.contains('notice-active'),units:__AFP295Debug.snap().units};}""")
    readings=[]
    for stage,delay in [('cross',0),('after',6500),('late',6500)]:
      host.wait_for_timeout(delay)
      row=[bounds(p) for p,l,w in clients]
      readings.append({'stage':stage,'client':row})
      if stage=='late':
        for p,l,w in clients:p.screenshot(path=out/f'{l}-LATE.png')
    (out/'HUD.json').write_text(json.dumps(readings,indent=2)+'\n')
    assert not errors and all(used.values()) and any(proof), (used,errors,proof)
    b.close()
sv.shutdown()
