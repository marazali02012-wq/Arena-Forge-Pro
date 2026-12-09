"""Two independent Chromium contexts use the game queue adapter and actual battle controls against a loopback server only."""
import os,json,hashlib,sys,time
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha256(src).hexdigest()
variant=os.environ['QA_VARIANT']
action=os.environ.get('QA_ACTION','close')
assert sha==os.environ['QA_HASH']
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
    sizes=(800,740) if os.environ.get('QA_SWAP')=='1' else (740,800)
    for label,width in zip(('A','B'),sizes):
        cx=b.new_context(viewport={'width':width,'height':360})
        cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) or r.request.url.startswith('data:') else r.abort())
        cx.add_init_script("""(()=>{
         localStorage.setItem('afpFtueOffV1','1');
         window.__qaWsEvents=[];
         window.WebSocket=new Proxy(WebSocket,{construct(Target,args){
           const wanted=new URL(args[0]);
           __qaWsEvents.push('construct');
           if(wanted.origin!=='wss://arena-forge-online-server.onrender.com'||wanted.pathname!=='/ws')throw new Error('Only the local QA WebSocket is reachable');
           if(window.__qaLinkBlocked){__qaWsEvents.push('link-blocked'); throw new TypeError('QA connection held offline');}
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
    # True matchmaking queue still has a working Cancel button.
    q=clients[0][0]
    q.evaluate("window.AFPModeQueueV2.startModeQueue('arena','arena')")
    q.wait_for_function("document.querySelector('#afpModeOnlineQueueOverlay')?.dataset.stage==='queue'")
    assert q.locator('.afpmoq-stage').is_visible()
    tap(q,q.locator('#afpMOQCancel'))
    q.wait_for_function("!document.querySelector('#afpModeOnlineQueueOverlay') && !window.__AFPOnlineMatchConnection")
    assert not state(q)['active'] and state(q)['trophies']==100
    q.wait_for_timeout(500)
    for p,label,width in clients:
        p.evaluate("window.__qaWsEvents=[]")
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
    for p,l,_ in clients:p.evaluate('window.__qaGameConnection=window.__AFPOnlineMatchConnection')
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
    def screen(p):
        return p.evaluate("""()=>{const q=document.querySelector('#afpModeOnlineQueueOverlay'),b=q?.querySelector('#afpMOQCancel'),steps=q?.querySelector('.afpmoq-stage');return {stage:q?.dataset.stage||null,title:q?.querySelector('h2')?.textContent||null,connected:!!window.__AFPOnlineMatchConnection,sameConnection:!!window.__qaGameConnection&&window.__qaGameConnection===window.__AFPOnlineMatchConnection,cancelVisible:!!b?.getClientRects().length,cancelDisabled:!!b?.disabled,stepsVisible:!!steps?.getClientRects().length,socket:window.__qaCurrentLocalSocket?.readyState,room:window.__AFPOnlineContext?.matchId}}""")
    away.evaluate("()=>{window.__qaLinkBlocked=true;__qaCurrentLocalSocket.close(4001,'local QA UI interruption')}")
    for p,_,_ in clients:p.wait_for_function("document.querySelector('#afpModeOnlineQueueOverlay')?.dataset.stage==='reconnect'",timeout=7500)
    during=[screen(p) for p,_,_ in clients]
    assert all(v['sameConnection'] for v in during),during
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-WAIT.png')
    if variant=='red':
        p=host if action!='close' else away
        if action=='back':
            assert p.evaluate("history.state?.afBackGuard===1")
            p.evaluate('history.back()')
        else:tap(p,p.locator('#afpMOQClose' if action=='close' else '#afpMOQCancel'))
        p.wait_for_function("!document.querySelector('#afpModeOnlineQueueOverlay')")
        after=[screen(x) for x,_,_ in clients]
        print('RED',action,during,after,flush=True)
        assert all(v['cancelVisible'] and not v['cancelDisabled'] and v['stepsVisible'] for v in during),during
        assert not screen(p)['connected'] and not screen(p)['sameConnection'],after
        (out/'result.json').write_text(json.dumps({'action':action,'during':during,'after':after,'errors':errors},indent=2))
    else:
        assert all(not v['cancelVisible'] and v['cancelDisabled'] and not v['stepsVisible'] for v in during),during
        for p,_,_ in clients:p.evaluate("document.querySelector('#afpMOQCancel').click()")
        assert all(screen(p)['sameConnection'] and screen(p)['stage']=='reconnect' for p,_,_ in clients)
        tap(away,away.locator('#afpMOQClose'))
        assert host.evaluate("history.state?.afBackGuard===1")
        host.evaluate('history.back()')
        for p,_,_ in clients:p.wait_for_function("!document.querySelector('#afpModeOnlineQueueOverlay')")
        dismissed=[screen(p) for p,_,_ in clients]
        assert all(v['sameConnection'] for v in dismissed) and screen(host)['socket']==1,dismissed
        held=[state(p) for p,_,_ in clients]
        assert all(x['active'] and not x['resultApplied'] and not x['localBot'] for x in held),held
        away.evaluate("window.__qaLinkBlocked=false")
        host.wait_for_function("__qaWsEvents.includes('peer_rejoined')",timeout=15000)
        away.wait_for_function("__qaWsEvents.includes('rejoin_ok') && __qaCurrentLocalSocket.readyState===1",timeout=12000)
        after=[state(p) for p,_,_ in clients]
        assert all(x['room']==y['room'] and x['seat']==y['seat'] and x['authority']==y['authority'] and x['active'] and not x['localBot'] and not x['resultApplied'] and x['trophies']==100 and x['credits']==250 and x['settled']==0 and x['net'].count('match_found')==1 for x,y in zip(after,start)),after
        # Real card drag from the returning seat must travel over the rejoined WS.
        host.evaluate("""()=>{window.__qaPostAction=0;__qaCurrentLocalSocket.addEventListener('message',e=>{try{if(JSON.parse(e.data).type==='battle_action')window.__qaPostAction++}catch(_){}})}""")
        away.locator('#battleRoster .battlePick.energy-ready:visible').first.wait_for(timeout=5000)
        assert cast_card(away,2)
        host.wait_for_function("__qaPostAction>0",timeout=4000)
        for p,l,_ in clients:p.screenshot(path=out/f'{l}-SAME-MATCH.png')
        assert not errors,errors
        (out/'result.json').write_text(json.dumps({'sha256':sha,'start':start,'during':during,'dismissed':dismissed,'after':after,'peerCardReceived':True,'sizes':sizes,'errors':errors},indent=2))
    b.close()
sv.shutdown()
