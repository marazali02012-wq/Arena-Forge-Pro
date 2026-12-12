"""Two independent Chromium contexts use the game queue adapter and actual battle controls against a loopback server only."""
import os,json,hashlib,sys,time
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1])
with src.open('rb') as fh:sha=hashlib.file_digest(fh,'sha256').hexdigest()
mode=os.environ['QA_MODE'];assert mode=='flag'
port=int(os.environ['QA_PORT']);assert port in (28624,28625,28626,28627)
lane=1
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
    if isinstance(state.get('flags'),dict):
        f=state['flags'];m['flag']={'score':f.get('score'),'owner':f.get('owner'),'cap':f.get('cap')}
    raw=json.dumps(m,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode()
    return hashlib.sha256(raw).hexdigest()
def packet(payload):
    try:j=json.loads(payload)
    except (ValueError,TypeError):return None
    if j.get('type')!='battle_state' or not isinstance(j.get('state'),dict):return None
    s=j['state']
    if 'snapshotSeq' not in s or not isinstance(s.get('units'),list):return None
    f=s.get('flags'); st=(f or {}).get('score') if isinstance(f,dict) else None
    score=[float(st[k]) for k in ('ally','enemy')] if isinstance(st,dict) and 'ally' in st and 'enemy' in st else None
    return int(s['snapshotSeq']), fingerprint(s), score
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
    traffic={l:{'sent':{},'received':{},'flag_sent':{},'flag_received':{},'played_lanes':set()} for l in ('A','B')}
    def watch_socket(sock,label):
        if sock.url != f'ws://127.0.0.1:{port}/ws':return
        def collect(payload,side):
            x=packet(payload)
            if x:
                traffic[label][side][x[0]]=x[1]
                if x[2] is not None:traffic[label]['flag_'+side][x[0]]=x[2]
            if side=='sent':
                try:
                    j=json.loads(payload)
                    if j.get('type')=='action' and j.get('actionType')=='playCard':traffic[label]['played_lanes'].add(int(j['payload']['lane']))
                except (ValueError,TypeError,KeyError):pass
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
    assert all(x['matchMode']==mode and x['mode']=='flag' for x in reported),reported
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
    labels={x['seat']:l for (_,l,_),x in zip(clients,start)}
    host_lab,away_lab=labels[1],labels[2]
    moves=0;away_moves=0
    ended=False
    t=time.monotonic();last=-20; peak=0; index=0; placements=[]
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-START.png')
    while time.monotonic()-t<275:
        read=state(host)
        if read['resultApplied']:
            ended=True
            break
        took=time.monotonic()-t
        if took<160 and cast_card(away,1 if away_moves%2==0 else 2):away_moves+=1
        if took<175 and cast_card(host,moves%3):moves+=1
        if took-last>=17:
            dbg=[state(p) for p,_,_ in clients]
            (out/'progress.json').write_text(json.dumps({'seconds':round(took,1),'placements':[moves,away_moves],'measure':dbg},indent=2))
        if took-last>=17:
            q=board(host);print('play',round(took),moves,away_moves,q['left'],q['right'],q['energy'],flush=True);last=took
        if took>=12 and moves>0 and not (out/'A-LIVE.png').exists():
            for p,l,_ in clients:p.screenshot(path=out/f'{l}-LIVE.png')
        if took>=28 and not (out/'A-PORTALS.png').exists():
            for p,l,_ in clients:p.screenshot(path=out/f'{l}-PORTALS.png')
        host.wait_for_timeout(625)
    assert ended and moves>1 and away_moves>1 ,('normal match did not finish',moves,away_moves,state(host),errors)
    elapsed_at_result=round(time.monotonic()-t,2)
    for p,_,_ in clients:
        p.wait_for_function("window.__AFPOnlineContext?.resultApplied && __AFP171Bridge.getProfile().afpSettledOnlineMatchesV1?.filter(id=>id===__AFPOnlineContext.matchId).length===1",timeout=12000)
    titles=[p.locator('#endTitle').inner_text().strip() for p,_,_ in clients]
    host.wait_for_timeout(1050)
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-NORMAL-RESULT.png')
    end=[state(p) for p,_,_ in clients]
    host.wait_for_timeout(1600)
    repeat=[state(p) for p,_,_ in clients]
    print('normal result',end,'errors',errors,flush=True)
    (out/'result.json').write_text(json.dumps({'sha256':sha,'mode':mode,'reported_mode':reported,'main_lane':lane,'start':start,'result':end,'errors':errors,'drag_attempts':[moves,away_moves],'real_seconds':elapsed_at_result,'titles':titles,'repeat':repeat},indent=2)+'\n')
    assert not errors,errors
    assert all(x['resultApplied'] and not x['conceded'] and not x['localBot'] and x['reason']=='flags' for x in end),end
    assert all(x['room']==y['room'] and x['seat']==y['seat'] for x,y in zip(start,end)),end
    assert end[0]['final']==end[1]['final'] and end[0]['final'] in (0,1,2),end
    assert sorted(x['consensus'] for x in end)==(['draw','draw'] if end[0]['final']==0 else ['loss','win']),end
    assert all(z['settled']==1 and 'trophy_update' in z['net'] for z in end),end
    assert all(y['settled']==1 and all(y[k]==z[k] for k in ('wins','losses','credits','trophies','final')) for y,z in zip(repeat,end)),repeat
    assert all(z['trophies']==(125 if z['consensus']=='win' else 80) for z in end),end
    send=traffic[host_lab]['sent']; recv=traffic[away_lab]['received']
    digest=compare(send,recv)
    assert digest['compared_seqs']>=10 and not digest['mismatch_seqs'],digest
    flag_out=traffic[host_lab]['flag_sent'];flag_in=traffic[away_lab]['flag_received']
    flag_shared=sorted(set(flag_out)&set(flag_in))
    assert flag_shared and all(flag_out[k]==flag_in[k] for k in flag_shared), (flag_out,flag_in)
    scores=flag_out[flag_shared[-1]]
    winning_seat=end[0]['final']
    assert winning_seat in (1,2) and scores[winning_seat-1]>=90 and scores[winning_seat-1]>scores[2-winning_seat],(scores,end)
    (out/'snapshots.json').write_text(json.dumps({'all':digest,'flagStateCommonCount':len(flag_shared),'finalFlagStateSeq':flag_shared[-1],'hostPerspectiveScore':scores,'winnerSeat':winning_seat,'wireCardLanes':{k:sorted(v['played_lanes']) for k,v in traffic.items()}},indent=2))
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
