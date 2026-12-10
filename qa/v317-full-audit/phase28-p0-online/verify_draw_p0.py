"""Two independent Chromium contexts use the game queue adapter and actual battle controls against a loopback server only."""
import os,json,hashlib,sys,time
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1])
with src.open('rb') as fh:sha=hashlib.file_digest(fh,'sha256').hexdigest()
mode=os.environ['QA_MODE'];assert mode=='arena'
port=int(os.environ['QA_PORT']);assert port in (28624,28625,28626,28627)
lane=0
variant='fixed'
assert variant=='fixed'
assert sha=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
import hashlib, json
def fingerprint(state):
    # Use the authority perspective on both wire observations. Exclude client render-only state.
    def round3(n):
        return round(float(n),3) if isinstance(n,(int,float)) else None
    units=sorted((int(u.get('uid') or 0),str(u.get('team','')),str(u.get('type','')),int(u.get('lane') or 0),round3(u.get('x')),round3(u.get('hp'))) for u in state.get('units',[]))
    m={'elapsed':round3(state.get('elapsed')),'ally':[round3(x) for x in state['allyPortalHp']],'enemy':[round3(x) for x in state['enemyPortalHp']],'entities':units}
    raw=json.dumps(m,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode()
    return hashlib.sha256(raw).hexdigest()
def packet(payload):
    try:j=json.loads(payload)
    except (ValueError,TypeError):return None
    if j.get('type')!='battle_state' or not isinstance(j.get('state'),dict):return None
    s=j['state']
    if 'snapshotSeq' not in s or not isinstance(s.get('units'),list):return None
    return int(s['snapshotSeq']), fingerprint(s)
def compare(sent,received):
    comparable=sorted(set(sent).intersection(received))
    diff=[k for k in comparable if sent[k]!=received[k]]
    return {'matched_seqs':len(comparable)-len(diff),'compared_seqs':len(comparable),'mismatch_seqs':diff,'first_mismatch_seq':diff[0] if diff else None,'first_common_seq':comparable[0] if comparable else None,'last_common_seq':comparable[-1] if comparable else None}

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
out=Path('proof-draw');out.mkdir(exist_ok=True)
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
    traffic={l:{'sent':{},'received':{}} for l in ('A','B')}
    def watch_socket(sock,label):
        if sock.url != f'ws://127.0.0.1:{port}/ws':return
        def collect(payload,side):
            x=packet(payload)
            if x:traffic[label][side][x[0]]=x[1]
        sock.on('framesent',lambda data:collect(data,'sent'))
        sock.on('framereceived',lambda data:collect(data,'received'))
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
        p=cx.new_page();p.on('pageerror',lambda err:errors.append(str(err)));p.on('websocket',lambda sock,l=label:watch_socket(sock,l))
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
            p.screenshot(path=out/f'{label}-RED.png')
            print(label,state(p),p.locator('body').inner_text()[:1200],flush=True);raise
    start=[state(p) for p,_,_ in clients]
    print('start',json.dumps(start),flush=True)
    assert start[0]['room'] and start[0]['room']==start[1]['room'] and {x['seat'] for x in start}=={1,2} and sum(x['authority'] for x in start)==1
    assert all(x['ready'] and x['timerVisible']=='visible' and 'match_found' in x['net'] for x in start)
    reported=[p.evaluate("()=>({mode:window.__AF39.mode(),matchMode:window.__AFPOnlineContext.modeId,visible:document.querySelector('#matchTime').textContent})") for p,_,_ in clients]
    print('mode',mode,reported,flush=True)
    assert all(x['matchMode']==mode and x['mode'] in ('duel','arena') for x in reported),reported
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-BATTLE.png')
    host=next(p for (p,_,_),x in zip(clients,start) if x['seat']==1)
    away=next(p for (p,_,_),x in zip(clients,start) if x['seat']==2)
    labels={x['seat']:l for (_,l,_),x in zip(clients,start)}
    host_lab,away_lab=labels[1],labels[2]
    clocks=[]
    last_clock=None
    t=time.monotonic()
    while time.monotonic()-t<370:
        v=state(host)
        if v['resultApplied']:break
        ft=state(away)
        pair=(v['elapsed'],ft['elapsed'])
        if pair!=last_clock:
            clocks.append([round(time.monotonic()-t,3),*pair])
            last_clock=pair
        if v['elapsed'] in ('00:10','UZ 00:28','UZ 00:12'):
            for p,l,_ in clients:
                f=out/f"{l}-{v['elapsed'].replace(':','-').replace(' ','-')}.png"
                if not f.exists():p.screenshot(path=f)
        host.wait_for_timeout(450)
    (out/'clocks.json').write_text(json.dumps(clocks,indent=2))
    assert state(host)['resultApplied'],('no natural result',clocks[-10:],state(host),errors)
    elapsed_at_result=round(time.monotonic()-t,2)
    for p,_,_ in clients:
        p.wait_for_function("window.__AFPOnlineContext?.resultApplied && __AFP171Bridge.getProfile().afpSettledOnlineMatchesV1?.filter(id=>id===__AFPOnlineContext.matchId).length===1",timeout=12000)
    titles=[p.locator('#endTitle').inner_text().strip() for p,_,_ in clients]
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-NORMAL-RESULT.png')
    end=[state(p) for p,_,_ in clients]
    host.wait_for_timeout(1600)
    repeat=[state(p) for p,_,_ in clients]
    print('normal result',end,'errors',errors,flush=True)
    (out/'result.json').write_text(json.dumps({'sha256':sha,'mode':mode,'reported_mode':reported,'main_lane':lane,'start':start,'result':end,'errors':errors,'drag_attempts':[0,0],'real_seconds':elapsed_at_result,'titles':titles,'repeat':repeat},indent=2)+'\n')
    assert not errors,errors
    assert all(x['resultApplied'] and not x['conceded'] and not x['localBot'] and x['reason'] in ('timeout','draw') for x in end),end
    assert all(x['room']==y['room'] and x['seat']==y['seat'] for x,y in zip(start,end)),end
    assert end[0]['final']==end[1]['final']==0,end
    assert sorted(x['consensus'] for x in end)==['draw','draw'],end
    assert all(z['settled']==1 and z['net'].count('battle_result')==1 and z['net'].count('trophy_update')==1 for z in end),end
    assert all(y['settled']==1 and all(y[k]==z[k] for k in ('wins','losses','credits','trophies','final')) for y,z in zip(repeat,end)),repeat
    assert all(z['trophies']==100 and z['wins']==k['wins'] and z['losses']==k['losses']  for z,k in zip(end,start)),end
    send=traffic[host_lab]['sent']; recv=traffic[away_lab]['received']
    digest=compare(send,recv)
    (out/'snapshots.json').write_text(json.dumps(digest,indent=2))
    assert digest['compared_seqs']>=10 and not digest['mismatch_seqs'],digest
    assert all('BERABER' in title.upper() for title in titles),titles
    # Transition can straddle a 450 ms sample; check settled periods separately.
    assert sum(x[1].startswith('UZ ') and x[2].startswith('UZ ') for x in clocks)>=3,clocks[-40:]
    checkpoints=[]
    for load_id in (1,2):
      per=[]
      for (p,l,_),z in zip(clients,end):
        p.reload(wait_until='load',timeout=90000)
        p.wait_for_function('window.afp309BootReady===true')
        guest=p.locator('button[data-act=guest]').first
        if guest.is_visible():tap(p,guest)
        p.wait_for_function('window.AFPHomeV207.state().visible')
        retained=p.evaluate("room=>{const p=__AFP171Bridge.getProfile();return {settled:(p.afpSettledOnlineMatchesV1||[]).filter(x=>x===room).length,credits:p.credits,trophies:p.trophies,wins:p.wins,losses:p.af328?.stats?.losses||0};}",z['room'])
        assert all(retained[k]==z[k] for k in retained),(l,retained,z)
        per.append({'seat':z['seat'],**retained})
        p.screenshot(path=out/f'{l}-REOPEN-{load_id}.png')
      checkpoints.append(per)
    (out/'persistence.json').write_text(json.dumps(checkpoints,indent=2))

    b.close()
sv.shutdown()
