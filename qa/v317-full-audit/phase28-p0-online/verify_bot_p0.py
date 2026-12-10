"""Two independent Chromium contexts use the game queue adapter and actual battle controls against a loopback server only."""
import os,json,hashlib,sys,time
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1])
with src.open('rb') as fh:sha=hashlib.file_digest(fh,'sha256').hexdigest()
assert sha=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
mode='arena'
port=int(os.environ['QA_PORT']);assert port==28627
variant='p0-bot-natural'
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*_): pass
    def do_GET(self):
        if self.path!='/':self.send_error(404);return
        self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(src.stat().st_size));self.end_headers()
        try:
            with src.open('rb') as fh:
                for b in iter(lambda:fh.read(262144),b''):self.wfile.write(b)
        except (BrokenPipeError,ConnectionResetError):pass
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
    for label,width in [('A',740)]:
        cx=b.new_context(viewport={'width':width,'height':360})
        cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) or r.request.url.startswith('data:') else r.abort())
        cx.add_init_script("""(()=>{
         localStorage.setItem('afpFtueOffV1','1');
         window.__qaWsEvents=[];window.__qaWire=[];
         window.WebSocket=new Proxy(WebSocket,{construct(Target,args){
           const wanted=new URL(args[0]);
           __qaWsEvents.push('construct');
           if(wanted.origin!=='wss://arena-forge-online-server.onrender.com'||wanted.pathname!=='/ws')throw new Error('Only the local QA WebSocket is reachable');
           const x=new Target('ws://127.0.0.1:__PORT__/ws',...args.slice(1));
           window.__qaCurrentLocalSocket=x;
           for(const n of ['open','error','close'])x.addEventListener(n,e=>{__qaWsEvents.push(n+(e.code?':'+e.code:''));__qaWire.push({what:n,code:e.code||null,t:performance.now()});});
           x.addEventListener('message',e=>{try{const j=JSON.parse(e.data);if(['queue_waiting','match_found','battle_start','battle_result','trophy_update'].includes(j.type))__qaWire.push({what:j.type,ttl:j.queueTimeoutMs||null,queueSize:j.queueSize||null,t:performance.now()});if(!['battle_state','pong','peer_presence'].includes(j.type)&&__qaWsEvents.length<100)__qaWsEvents.push(j.type);}catch(_){}});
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
    p,_,_=clients[0]
    p.evaluate("()=>{const hook=window.__AF39OnEnd;window.__qaNaturalEnds=[];window.__AF39OnEnd=function(...args){window.__qaNaturalEnds.push(args[0]);return hook?.apply(this,args)}}")
    cover=p.locator('nav button[data-home-action="mode:arena"]:visible').first
    cover.scroll_into_view_if_needed(timeout=10000)
    cover.click(timeout=12000)
    p.screenshot(path=out/'arena-mode-control.png')
    modeStart=p.locator('#afxModeScreen[data-mode=arena]:not([hidden]) [data-afx-ms=start]')
    modeStart.click(timeout=10000)
    deckStart=p.locator('#hmdStartBattle:visible')
    deckStart.wait_for()
    p.screenshot(path=out/'deck-start.png')
    p.evaluate("""()=>{
     window.__qaQueueTimeline=[];window.__qaClickAt=null;
     function snap(){
      const q=document.querySelector('#afpModeOnlineQueueOverlay');
      if(!q || !q.isConnected)return;
      const vals={stage:q.dataset.stage||'',title:q.querySelector('#afpMOQTitle')?.textContent||'',status:q.querySelector('#afpMOQStatus')?.textContent||'',clock:q.querySelector('#afpMOQClock')?.textContent||'',net:q.querySelector('#afpMOQNet')?.textContent||''};
      const last=__qaQueueTimeline.at(-1);if(!last||last.stage!==vals.stage||last.title!==vals.title||last.status!==vals.status||last.clock!==vals.clock||last.net!==vals.net)__qaQueueTimeline.push({...vals,t:performance.now()});
     }
     document.addEventListener('click',e=>{if(e.target.closest('#hmdStartBattle'))window.__qaClickAt=performance.now();},true);
     window.__qaQueueObs=new MutationObserver(snap);__qaQueueObs.observe(document.body,{subtree:true,childList:true,attributes:true,characterData:true});
    }""")
    before=state(p)
    t=time.monotonic()
    deckStart.click(timeout=10000)
    p.wait_for_function("__qaWire.some(x=>x.what==='queue_waiting')",timeout=5000)
    p.locator('#afpModeOnlineQueueOverlay:visible').wait_for(timeout=5000)
    p.screenshot(path=out/'queue.png')
    p.wait_for_function("window.__AFPDisguisedMatchActive && !document.querySelector('#hud').classList.contains('hide') && document.querySelector('#hud').classList.contains('battle-live') && document.querySelector('#enemyPlayerName')?.textContent.includes('BOT')",timeout=24000)
    seconds=round(time.monotonic()-t,2)
    network=p.evaluate("""()=>{__qaQueueObs.disconnect();return {readyAt:performance.now(),clickAt:__qaClickAt,wire:__qaWire,ui:__qaQueueTimeline,arena:!!window.__AFPDisguisedArena,useModeNetwork:!!window.__AFPUseModeNetworkV1,label:document.querySelector('#enemyPlayerName').textContent,kind:window.__AFPMatchOpponent||null};}""")
    p.screenshot(path=out/'bot-match.png')
    queue=next(x for x in network['wire'] if x['what']=='queue_waiting')
    gone=next(x for x in network['wire'] if x['what']=='close')
    found=next(x for x in network['ui'] if x['stage']=='matched')
    assert network['clickAt'] and queue['ttl']==60000 and queue['queueSize']==1 and network['arena'] and not network['useModeNetwork'] and network['kind']=='bot',network
    assert not any(x['what'] in ('match_found','battle_start','battle_result','trophy_update') for x in network['wire']),network
    assert p.locator('#enemyPlayerName').is_visible() and network['label'].startswith('BOT ·'),network
    assert not state(p)['room'] and not errors,errors
    clock={'serverWaitFromQueueSeconds':round((gone['t']-queue['t'])/1000,3),'clickToFallbackUiSeconds':round((found['t']-network['clickAt'])/1000,3),'clickToBattleSeconds':round((network['readyAt']-network['clickAt'])/1000,3),'serverQueueTtlSeconds':queue['ttl']/1000}
    (out/'fallback.json').write_text(json.dumps({'sha256':sha,'mode':mode,'seconds':seconds,'network':network,'timing':clock,'errors':errors},ensure_ascii=False,indent=2))
    print('bot visible',network['label'],clock,flush=True)
    battle_t=time.monotonic()
    attempts=0
    while time.monotonic()-battle_t<240 and not p.evaluate('__qaNaturalEnds.length'):
        card=p.locator('#battleRoster .battlePick.energy-ready:visible').first
        if card.count() and (rect:=card.bounding_box(timeout=1500)):
            width=p.viewport_size['width']
            y=p.evaluate('window.__AFP295Debug.snap().lanes[0]')
            p.mouse.move(rect['x']+rect['width']/2,rect['y']+rect['height']/2)
            p.mouse.down();p.mouse.move(width*.37,y,steps=10);p.mouse.up()
            attempts+=1
        p.wait_for_timeout(625)
    ends=p.evaluate('__qaNaturalEnds')
    assert len(ends)==1 and attempts>1 and ends[0]['mode']=='arena' and ends[0]['stats']['deployed']>=2,(ends,attempts,errors)
    p.wait_for_timeout(1600)
    p.screenshot(path=out/'bot-natural-result.png')
    after=state(p)
    result={'sha256':sha,'mode':mode,'startSeconds':seconds,'naturalBattleSeconds':round(time.monotonic()-battle_t,2),'naturalEnds':ends,'attempts':attempts,'before':before,'after':after,'errors':errors}
    (out/'bot-natural-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    assert not errors and not after['room'] and 'match_found' not in after['net'] and not after['resultApplied'],(after,errors)
    assert len(p.evaluate('__qaNaturalEnds'))==1,ends
    result['finalWire']=p.evaluate('__qaWire')
    assert not any(x['what'] in ('match_found','battle_start','battle_result','trophy_update') for x in result['finalWire'])
    clock_result=p.locator('div.afqv:not([hidden])').first.inner_text()
    result['resultUi']=clock_result
    assert 'SAVAŞ ARENALARI' in clock_result and ends[0]['v'] in ('win','loss','draw'),result
    assert after['dailyBattles']==before['dailyBattles']+1 and after['trophies']==before['trophies']+ends[0]['gain']['cups'] and after['credits']==before['credits']+ends[0]['gain']['credits'],result
    (out/'bot-natural-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    b.close()
sv.shutdown()
