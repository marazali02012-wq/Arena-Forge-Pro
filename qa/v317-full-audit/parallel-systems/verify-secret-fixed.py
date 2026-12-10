"""Two independent Chromium contexts use the game queue adapter and actual battle controls against a loopback server only."""
import os,json,hashlib,sys,time
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha256(src).hexdigest()
mode=os.environ['QA_MODE'];assert mode=='secret'
port=int(os.environ['QA_PORT']);assert port==27943
lane={'dark':1,'secret':2,'flag':1}[mode]
variant='fixed'
assert variant=='fixed'
assert sha==os.environ.get('QA_SHA','585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777')
m=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(m)==1
src=src.replace(m,Path(__file__).with_name('monitor.js').read_bytes()+m)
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
def capture(*args,**kwargs): pass  # screenshots are not on the settlement/reload critical path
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
           const x=new Target('ws://127.0.0.1:__PORT__/ws',...args.slice(1));
           window.__qaCurrentLocalSocket=x;
           for(const n of ['open','error','close'])x.addEventListener(n,e=>__qaWsEvents.push(n+(e.code?':'+e.code:'')));
           x.addEventListener('message',e=>{try{const j=JSON.parse(e.data);if(!['battle_state','pong','peer_presence'].includes(j.type)&&__qaWsEvents.length<100)__qaWsEvents.push(j.type);}catch(_){}});
           return x;
         }});
        })()""".replace('__PORT__',str(port)))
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
        print(label,p.evaluate("m=>window.AFPModeQueueV2.startModeQueue(m,m)",mode),flush=True)
    for p,label,width in clients:
        try:p.wait_for_function('window.__AFPOnlineContext?.active && !__AFPOnlineContext.localBot && document.querySelector("#hud.battle-live:not(.hide)")',timeout=18000)
        except Exception:
            capture(p,path=out/f'{label}-RED.png')
            print(label,state(p),p.locator('body').inner_text()[:1200],flush=True);raise
    start=[state(p) for p,_,_ in clients]
    print('start',json.dumps(start),flush=True)
    assert start[0]['room'] and start[0]['room']==start[1]['room'] and {x['seat'] for x in start}=={1,2} and sum(x['authority'] for x in start)==1
    assert all(x['ready'] and x['timerVisible']=='visible' and 'match_found' in x['net'] for x in start)
    reported=[p.evaluate("()=>({mode:window.__AF39.mode(),matchMode:window.__AFPOnlineContext.modeId,visible:document.querySelector('#matchTime').textContent})") for p,_,_ in clients]
    print('mode',mode,reported,flush=True)
    assert all(x['matchMode']==mode and x['mode']==('flag' if mode=='flag' else 'duel') for x in reported),reported
    for p,l,_ in clients:capture(p,path=out/f'{l}-BATTLE.png')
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
    moves=0;away_moves=0
    ended=False
    t=time.monotonic();last=-20; peak=0; index=0; placements=[]
    for p,l,_ in clients:capture(p,path=out/f'{l}-START.png')
    while time.monotonic()-t<275:
        read=state(host)
        if read['resultApplied']:
            ended=True
            break
        took=time.monotonic()-t
        if took<160 and cast_card(away,1 if mode=='flag' and away_moves%2==0 else (2 if mode=='flag' else lane)):away_moves+=1
        if took<175 and cast_card(host,moves%3 if mode=='flag' else lane):moves+=1
        pop=host.evaluate('__qaNatural().peak')
        if pop>peak:
            peak=pop;index+=1
            for p,l,_ in clients:capture(p,path=out/f'{l}-peak-{index}-{peak}.png')
        if took-last>=17:
            dbg=[p.evaluate('__qaNatural()') for p,_,_ in clients]
            (out/'progress.json').write_text(json.dumps({'seconds':round(took,1),'placements':[moves,away_moves],'measure':dbg},indent=2))
        if took-last>=17:
            q=board(host);print('play',round(took),moves,away_moves,q['left'],q['right'],q['energy'],flush=True);last=took
        if took>=12 and moves>0 and not (out/'A-LIVE.png').exists():
            for p,l,_ in clients:capture(p,path=out/f'{l}-LIVE.png')
        host.wait_for_timeout(625)
    assert ended and moves>0 and away_moves>0,('normal match did not finish',moves,away_moves,state(host),errors)
    host.wait_for_timeout(1600)
    for p,l,_ in clients:capture(p,path=out/f'{l}-NORMAL-RESULT.png')
    end=[state(p) for p,_,_ in clients]
    print('normal result',end,'errors',errors,flush=True)
    (out/'terminal-observed.json').write_text(json.dumps({'result':end,'errors':errors},indent=2))
    assert not errors,errors
    assert all(x['resultApplied'] and not x['conceded'] for x in end),end
    assert end[0]['final']==end[1]['final'] and end[0]['final'] in (0,1,2),end
    assert sorted(x['consensus'] for x in end)==(['draw','draw'] if end[0]['final']==0 else ['loss','win']),end
    meters=[p.evaluate('__qaNatural()') for p,_,_ in clients]
    (out/'metrics.json').write_text(json.dumps(meters,indent=2))
    assert all(v['peak']>=3 and v['damage']>0 and v['lanes'][lane]>0 and v['hud']==0 for v in meters),meters
    assert all(v['localPaidPlays']>5 and v['cardDraws']>=5 for v in meters),('Players did not play beyond their original hand',meters)
    assert all(z['settled']==1 for z in end),end
    for x,z in zip(start,end):assert z['wins']-x['wins'] in (0,1) and z['losses']-x['losses'] in (0,1),end
    saved_js="""room=>{const p=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');
      return {receipt:(p.afpSettledOnlineMatchesV1||[]).filter(id=>id===room).length,
        trophies:p.trophies,wins:p.wins||0,losses:p.af328?.stats?.losses||0,
        credits:p.credits,history:p.af328?.history?.[0]||null};}"""
    saved=[p.evaluate(saved_js,start[0]['room']) for p,_,_ in clients]
    assert all(q['receipt']==1 for q in saved),saved
    assert all(v['trophies']==z['trophies'] and (v['wins'],v['losses'])==(z['wins'],z['losses']) for v,z in zip(saved,end)),(saved,end)
    proof={'sha256':sha,'mode':mode,'reported_mode':reported,'main_lane':lane,'start':start,'result':end,'persisted':saved,'after_reload':[],'errors':errors,'drag_attempts':[moves,away_moves],'real_seconds':round(time.monotonic()-t,2)}
    (out/'result.json').write_text(json.dumps(proof,indent=2)+'\n')
    for idx,(p,l,_) in enumerate(clients):
        for n in range(2):
            p.reload(wait_until='load',timeout=90000)
            p.wait_for_function('window.afp309BootReady===true')
            restored=p.evaluate(saved_js,start[0]['room'])
            proof['after_reload'].append(dict(label=l,number=n+1,record=restored))
            (out/'result.json').write_text(json.dumps(proof,indent=2)+'\n')
            assert restored==saved[idx],(l,n,restored,saved[idx])
    assert not errors,errors
    proof['pass']=True
    (out/'result.json').write_text(json.dumps(proof,indent=2)+'\n')
    b.close()
sv.shutdown()
