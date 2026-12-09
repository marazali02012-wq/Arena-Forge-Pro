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
assert sha=={'stock':'256c06a6432622f8907e89c71876974b161c770eae0b22eb26a2b2bcee98350e','fixed':'39812a75e3e29872d3347bebea28284954babbf9a4c046c988e06e6e165c5895'}[variant]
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
    b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'])
    clients=[];errors=[]
    for label,width in [('A',740),('B',800)]:
        cx=b.new_context(viewport={'width':width,'height':360})
        cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) or r.request.url.startswith('data:') else r.abort())
        cx.add_init_script("""(()=>{
         localStorage.setItem('afpFtueOffV1','1');
         window.__qaWsEvents=[];
         window.WebSocket=new Proxy(WebSocket,{construct(Target,args){
           const wanted=new URL(args[0]);
           __qaWsEvents.push('construct');
           if(wanted.origin!=='wss://arena-forge-online-server.onrender.com'||wanted.pathname!=='/ws')throw new Error('Only the local QA WebSocket is reachable');
           if(window.__qaLinkBlocked)throw new TypeError('local QA link offline');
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
        read=p.evaluate('''()=>({queue:typeof window.AFPModeQueueV2?.startModeQueue,online:window.AFPModeNetworkV1?.getReadiness?.(),isGuest:window.AFPModeNetworkV1?.isGuest?.()})''')
        print(label,read,flush=True)
        clients.append((p,label,width))
    for p,label,width in clients:
        print(label,p.evaluate("()=>window.AFPModeQueueV2.startModeQueue('arena','arena')"),flush=True)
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
    def cast_card(p,lane):
        card=p.locator('#battleRoster .battlePick.energy-ready:visible').first
        if not card.count():return False
        rect=card.bounding_box(timeout=1500)
        if not rect:return False
        b=board(p);w=p.viewport_size['width'];y=b['snap']['lanes'][lane]
        if not isinstance(y,(int,float)):return False
        x0,y0=rect['x']+rect['width']/2,rect['y']+rect['height']/2
        p.mouse.move(x0,y0);p.mouse.down();p.mouse.move(w*.37,y,steps=10);p.mouse.up()
        return True
    ended=False
    t=time.monotonic()
    times=[]
    last=-15
    # One normal meteor near the enemy portal creates a controlled, nonlethal lead.
    host.wait_for_timeout(6800)
    tap(host,host.locator('#skill'))
    game=host.locator('#game').bounding_box()
    assert game
    lane=board(host)['snap']['lanes'][1]
    host.mouse.click(game['x']+game['width']*.91,lane)
    host.wait_for_function("""()=>+document.querySelector('#enemyTowerScore').textContent<39819""",timeout=5000)
    first=board(host)
    assert 0<int(first['right'])<int(first['left'])==39819,first
    away.wait_for_function("""()=>+document.querySelector('#homeTowerScore').textContent<39819""",timeout=4000)
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-ISABET.png')
    # Exercise normal loss of transport on a disposable local peer, then the real UI.
    away.evaluate("()=>{window.__qaGameConnection=window.__AFPOnlineMatchConnection; window.__qaLinkBlocked=true; __qaCurrentLocalSocket.close(4001,'local connection QA')}")
    away.wait_for_function("document.querySelector('#afpModeOnlineQueueOverlay')?.dataset.stage==='reconnect'",timeout=12000)
    assert not away.locator('#afpMOQCancel').is_visible()
    away.screenshot(path=out/'B-RECONNECT.png')
    tap(away,away.locator('#afpMOQClose'))
    assert away.evaluate("window.__qaGameConnection===window.__AFPOnlineMatchConnection")
    away.evaluate("window.__qaLinkBlocked=false")
    away.wait_for_function("__qaWsEvents.includes('rejoin_ok') && __qaCurrentLocalSocket.readyState===1",timeout=15000)
    host.wait_for_function("__qaWsEvents.includes('peer_rejoined')",timeout=8000)
    resumed=[state(p) for p,_,_ in clients]
    assert all(x['room']==y['room'] and x['seat']==y['seat'] and x['trophies']==100 and x['settled']==0 and not x['resultApplied'] for x,y in zip(resumed,start)),resumed
    print('rejoined; no early result',flush=True)
    while time.monotonic()-t<230:
        v=state(host)
        if v['resultApplied']:
            ended=True
            break
        took=time.monotonic()-t
        if took-last>=14:
            hp=board(host)
            row=[round(took,2),v['elapsed'],hp['left'],hp['right'],state(away)['elapsed']]
            times.append(row);print('clock',row,flush=True)
            last=took
        if v['elapsed']=='00:05':
            for p,l,_ in clients:
                f=out/f'{l}-00-05.png'
                if not f.exists():p.screenshot(path=f)
        host.wait_for_timeout(400)
    assert ended,('timeout did not finish',state(host),state(away),times,errors)
    host.wait_for_timeout(1600)
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-NORMAL-RESULT.png')
    end=[state(p) for p,_,_ in clients]
    print('normal result',end,'errors',errors,flush=True)
    assert not errors,errors
    assert all(x['resultApplied'] and not x['conceded'] for x in end),end
    (out/'result.json').write_text(json.dumps({'sha256':sha,'start':start,'rejoined':resumed,'result':end,'errors':errors,'clocks':times,'initialPortalDamage':39819-int(first['right']),'real_seconds':round(time.monotonic()-t,2)},indent=2)+'\n')
    assert all(x['final']==1 and x['reason']=='timeout' for x in end),end
    assert sorted(x['consensus'] for x in end)==['loss','win'],end
    assert all(0<int(r[3])<int(r[2]) for r in times),times
    assert all(not r[1].startswith('UZ ') and not r[4].startswith('UZ ') for r in times),times
    assert sorted(x['trophies'] for x in end)==[80,125] and all(x['settled']==1 for x in end),end
    b.close()
sv.shutdown()
