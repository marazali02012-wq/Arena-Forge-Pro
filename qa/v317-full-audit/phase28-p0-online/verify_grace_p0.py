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
out=Path('proof-grace-control');out.mkdir(exist_ok=True)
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
         window.__qaProfileWrites=[];
         const raw=Storage.prototype.setItem;
         Storage.prototype.setItem=function(k,v){if(this===localStorage&&k==='arenaForgeProProfileV19'){try{const p=JSON.parse(v);const prior=JSON.parse(this.getItem(k)||'{}');if(prior.credits!==p.credits||prior.trophies!==p.trophies)window.__qaProfileWrites.push({credits:p.credits,was:prior.credits,trophies:p.trophies,stack:(new Error()).stack.split(String.fromCharCode(10)).slice(2,9)});}catch(_){}}return raw.call(this,k,v);};
         localStorage.setItem('afpFtueOffV1','1');
         window.__qaWsEvents=[];window.__qaTerminal=[];window.__qaOffline=false;
         window.WebSocket=new Proxy(WebSocket,{construct(Target,args){
           const wanted=new URL(args[0]);
           __qaWsEvents.push('construct');
           if(wanted.origin!=='wss://arena-forge-online-server.onrender.com'||wanted.pathname!=='/ws')throw new Error('Only the local QA WebSocket is reachable');
           if(window.__qaOffline)throw new DOMException('Local QA network offline','NetworkError');
           const x=new Target('ws://127.0.0.1:__PORT__/ws',...args.slice(1));
           window.__qaCurrentLocalSocket=x;
           for(const n of ['open','error','close'])x.addEventListener(n,e=>__qaWsEvents.push(n+(e.code?':'+e.code:'')));
           x.addEventListener('message',e=>{try{const j=JSON.parse(e.data);if(['peer_reconnecting','peer_left','battle_result','battle_disputed','trophy_update','rejoin_ok'].includes(j.type))window.__qaTerminal.push({type:j.type,reason:j.reason||null,forfeit:j.forfeit===true,winnerSeat:j.winnerSeat||null,graceMs:j.graceMs||null,rewardBlock:j.rewardBlock||null,rewardsEnabled:j.rewardsEnabled===true,at:Date.now()});if(!['battle_state','pong','peer_presence'].includes(j.type)&&__qaWsEvents.length<100)__qaWsEvents.push(j.type);}catch(_){}});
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
    def record(p):
        return p.evaluate("()=>{const v=__AFP171Bridge.getProfile(),q=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');return {live:v.credits,disk:q.credits,trophies:v.trophies,fields:Object.fromEntries(Object.entries(q).filter(([k])=>/rewar|claim|chest|win|hist|season/i.test(k))),writes:window.__qaProfileWrites};}")
    if os.getenv('QA_NO_MATCH')=='1':
        data=[]
        for i in range(3):
            wave=[]
            for p,l,_ in clients:
                if i:
                    p.reload(wait_until='load',timeout=90000)
                    p.wait_for_function('window.afp309BootReady===true')
                    guest=p.locator('button[data-act=guest]').first
                    if guest.is_visible():tap(p,guest)
                    p.wait_for_function('window.AFPHomeV207.state().visible')
                wave.append(record(p))
            data.append(wave)
        (out/'no-match.json').write_text(json.dumps(data,indent=2,ensure_ascii=False))
        b.close()
        sv.shutdown()
        sys.exit(0)
    for p,l,_ in clients:
        p.reload(wait_until='load',timeout=90000)
        p.wait_for_function('window.afp309BootReady===true')
        guest=p.locator('button[data-act=guest]').first
        if guest.is_visible():tap(p,guest)
        p.wait_for_function('window.AFPHomeV207.state().visible')
        p.evaluate("l=>localStorage.setItem('afpSupabaseSessionV1',JSON.stringify({access_token:l.repeat(36),expires_at:Math.floor(Date.now()/1000)+3600}))",l)
    pre=[record(p) for p,_,_ in clients]
    assert all(x['live']==x['disk']==425 and x['trophies']==100 and x['fields']['trophyRewardsClaimed']==x['fields']['trophyHeroRewardsClaimed']==[25,100] for x in pre),pre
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
    started=time.monotonic()
    host.wait_for_timeout(4500)
    t=time.monotonic()
    # A single ordinary close of the guest application's existing loopback socket;
    # guest-only local network gate thereafter. Do not send any game packet from QA.
    away.evaluate("()=>{window.__qaOffline=true;window.__qaCurrentLocalSocket.close(4000,'local-qa-network-loss')}")
    host.wait_for_function("__qaTerminal.some(x=>x.type==='peer_reconnecting')",timeout=5500)
    for p,l,_ in clients:p.screenshot(path=out/f'{l}-RECONNECT-WAIT.png')
    both_done={}
    while time.monotonic()-t<31:
        for p,l,_ in clients:
            if l not in both_done and state(p)['resultApplied']:
                both_done[l]=round(time.monotonic()-t,3)
                p.screenshot(path=out/f'{l}-TERMINAL.png')
        if len(both_done)==2 and time.monotonic()-t>=27:break
        host.wait_for_timeout(175)
    end=[state(p) for p,_,_ in clients]
    terminal=[p.evaluate('window.__qaTerminal') for p,_,_ in clients]
    text=[p.locator('#end').inner_text(timeout=3000) for p,_,_ in clients]
    away.evaluate("window.__qaOffline=false")
    host.wait_for_timeout(2600)
    restored=[state(p) for p,_,_ in clients]
    digest=compare(traffic[host_lab]['sent'],traffic[away_lab]['received'])
    result={'sha256':sha,'reported_mode':reported,'start':start,'end':end,'terminal':terminal,'terminalSeconds':both_done,'endText':text,'restored':restored,'sameWire':digest,'errors':errors}
    (out/'result.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print('terminal',json.dumps(result,ensure_ascii=False),flush=True)
    authority=next(i for i,k in enumerate(start) if k['seat']==1)
    guest=1-authority
    he,ge=terminal[authority],terminal[guest]
    notice=[v for v in he if v['type']=='peer_reconnecting']
    verdict=[v for v in he if v['type']=='peer_left']
    assert len(notice)==1 and notice[0]['graceMs']==25000,notice
    assert len(verdict)==1 and verdict[0]['forfeit'] and verdict[0]['winnerSeat']==1 and verdict[0]['reason']=='peer_disconnected' and not verdict[0]['rewardsEnabled'],verdict
    assert verdict[0]['at']-notice[0]['at']>=24700,(notice,verdict)
    assert len(both_done)==2 and both_done[away_lab]<both_done[host_lab],both_done
    assert all(x['resultApplied'] and not x['active'] and not x['localBot'] for x in end),end
    assert not any(v['type'] in ('trophy_update','battle_result','rejoin_ok') for row in terminal for v in row),terminal
    stable=('wins','losses','credits','trophies','settled','dailyBattles','weekBattles')
    assert all(all(y[k]==z[k] for k in stable) and not y['active'] and 'rejoin_ok' not in y['net'] for y,z in zip(restored,end)),restored
    assert all(all(x[k]==y[k] for k in ('trophies','credits','settled')) for x,y in zip(end,start)),end
    assert not errors,errors
    boot=[]
    checkpoints=[]
    boot.append({'pre':pre,'terminal':[record(p) for p,_,_ in clients]})
    for load_id in (1,2):
      per=[]
      for (p,l,_),z in zip(clients,end):
        p.reload(wait_until='load',timeout=90000)
        p.wait_for_function('window.afp309BootReady===true')
        guest=p.locator('button[data-act=guest]').first
        if guest.is_visible():tap(p,guest)
        p.wait_for_function('window.AFPHomeV207.state().visible')
        retained=p.evaluate("room=>{const p=__AFP171Bridge.getProfile();return {settled:(p.afpSettledOnlineMatchesV1||[]).filter(x=>x===room).length,credits:p.credits,trophies:p.trophies,wins:p.wins,losses:p.af328?.stats?.losses||0};}",z['room'])
        boot.append({'load':load_id,'label':l,'account':record(p),'retained':retained})
        per.append({'seat':z['seat'],**retained})
        p.screenshot(path=out/f'{l}-REOPEN-{load_id}.png')
      checkpoints.append(per)
    (out/'persistence.json').write_text(json.dumps(checkpoints,indent=2))

    (out/'boot.json').write_text(json.dumps(boot,indent=2,ensure_ascii=False))
    assert all(x['retained']['credits']==425 and x['retained']['trophies']==100 and x['retained']['settled']==0 and x['account']['disk']==425 and x['account']['fields']['trophyRewardsClaimed']==x['account']['fields']['trophyHeroRewardsClaimed']==[25,100] for x in boot[1:]),boot[1:]
    b.close()
sv.shutdown()
