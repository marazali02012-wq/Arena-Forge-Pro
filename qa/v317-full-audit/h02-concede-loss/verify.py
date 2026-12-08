"""Two independent Chromium contexts use the game queue adapter and actual battle controls against a loopback server only."""
import os,json,hashlib,sys
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha256(src).hexdigest()
variant=os.environ.get('QA_VARIANT','fixed')
assert variant in ('stock','fixed')
assert sha=={'stock':'54025e57e5bb647e29f7d74cfe2e37bba028cfa68120193c437afae3aac438e4','fixed':'256c06a6432622f8907e89c71876974b161c770eae0b22eb26a2b2bcee98350e'}[variant]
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
    return p.evaluate("""()=>{const c=window.__AFPOnlineContext||{},p=__AFP171Bridge.getProfile();return {active:!!c.active,localBot:!!c.localBot,room:c.matchId||null,seat:c.seat||null,authority:!!c.authority,trophies:p.trophies||0,wins:p.wins||0,losses:p.af328?.stats?.losses||0,credits:p.credits||0,settled:(p.afpSettledOnlineMatchesV1||[]).filter(id=>id===c.matchId).length,conceded:!!c.conceded,concedePaid:!!c.concedeTrophyApplied,elapsed:document.querySelector('#matchTime')?.textContent,timerVisible:getComputedStyle(document.querySelector('#matchTime')).visibility,ready:!!window.__AFPBattleSceneArtReady,net:window.__qaWsEvents||[],final:c.final?.winnerSeat??null,resultApplied:!!c.resultApplied,consensus:c.confirmedOutcome?.out||null,homeReceipt:window.__qaHomeReceipt||[],history:p.af328?.history?.slice(0,1).map(h=>({result:h.res,forfeit:!!h.forfeit,cups:h.cups}))||[],dailyBattles:p.battles||0,weekBattles:p.af328?.weekly?.progress?.battles||0,persistedLosses:JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}').af328?.stats?.losses||0};}""")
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
    loser=next((p,l) for (p,l,_),x in zip(clients,start) if x['seat']==2)
    winner=next(p for (p,_,_),x in zip(clients,start) if x['seat']==1)
    loser[0].evaluate("window.__qaCurrentLocalSocket.close(4001,'local QA disconnect')")
    winner.wait_for_function("__qaWsEvents.includes('peer_rejoined')",timeout=18000)
    resume=state(loser[0])
    assert resume['room']==start[0]['room'] and resume['seat']==2 and resume['active'],resume
    loser[0].screenshot(path=out/'B-REJOIN.png')
    print('rejoin',resume,flush=True)
    tap(loser[0],loser[0].locator('#exitBattle'))
    tap(loser[0],loser[0].locator('#af274ExitYes'))
    winner=next(p for (p,_,_),x in zip(clients,start) if x['seat']==1)
    winner.wait_for_function('window.__AFPOnlineContext?.resultApplied',timeout=15000)
    winner.wait_for_timeout(1250)
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-RESULT.png')
    end=[state(p) for p,_,_ in clients]
    print('result',json.dumps(end),'errors',errors,flush=True)
    assert not errors,errors
    assert all(x['resultApplied'] for x in end) and all(x['final']==1 for x in end)
    a,bx=sorted(end,key=lambda r:r['seat'])
    base={r['seat']:r for r in start}
    assert a['trophies']-base[1]['trophies']==25 and bx['trophies']-base[2]['trophies']==-20,end
    assert a['wins']==base[1]['wins']+1 and bx['wins']==base[2]['wins'] and bx['conceded'] and bx['concedePaid'],end
    assert a['settled']==bx['settled']==1 and bx['credits']==base[2]['credits'],end
    assert bx['losses']==base[2]['losses']+1 and bx['persistedLosses']==bx['losses'],end
    assert bx['history']==[{'result':'L','forfeit':True,'cups':-20}],end
    assert bx['dailyBattles']==base[2]['dailyBattles'] and bx['weekBattles']==base[2]['weekBattles'],end
    assert bx['homeReceipt'],end
    instant=bx['homeReceipt'][-1]
    if variant=='stock': assert instant=={'saved':80,'visible':100},instant
    else: assert instant=={'saved':80,'visible':80},instant
    tab=loser[0]
    tab.get_by_role('button',name='Oyuncu profili',exact=True).click(timeout=8000)
    tab.get_by_role('button',name='Son savaşlar',exact=True).first.click(timeout=8000)
    row=tab.locator('#af328Profile .af328-hist .r-L').first
    row.wait_for(state='visible',timeout=6000)
    history_ui=row.inner_text()
    assert 'YENİLGİ' in history_ui and '-20 kupa' in history_ui,history_ui
    tab.screenshot(path=out/'B-HISTORY.png')
    (out/'result.json').write_text(json.dumps({'sha256':sha,'start':start,'resumed':resume,'result':end,'errors':errors,'historyUI':history_ui},indent=2)+'\n')
    b.close()
sv.shutdown()
