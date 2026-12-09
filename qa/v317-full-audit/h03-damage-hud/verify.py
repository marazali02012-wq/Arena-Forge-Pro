"""Two independent Chromium contexts use the game queue adapter and actual battle controls against a loopback server only."""
import os,json,hashlib,sys,time
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha256(src).hexdigest()
variant='fixed';lane=int(os.environ.get('QA_LANE','1'));assert lane in (0,1,2)
assert sha==os.environ.get('QA_SHA','effc56bc2bbfcdde38e5085e6b9d9d9f71dbf07c93bcf90a6d57e63742774b65')
gate=b"if(software){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}"
assert src.count(gate)==1
src=src.replace(gate,b"if(software&&!window.__qaOnlySoftwareGL){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}")
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(marker)==1
src=src.replace(marker,b"afp36086OnlineArenaKey=()=>AF349_ARENA_ROTATION[0]; window.__qaDepthMode=()=>af321Mode; window.__qaFullEnergy=()=>{energyCap=enemyEnergyCap=10;gold=enemyEnergy=10;updateHUD();renderBattleRoster();};\nwindow.__qaDepthSetup=()=>{const targets=['af37_kilicli_asker','af37_orman_okcu'];for(const x of targets)profile.unlocked[x]=true;\n        const old=preparedDeckTypes.filter(t=>!targets.includes(t));preparedDeckTypes=[...targets,...old].slice(0,12);\n        if(!targets.every(isUnlocked)||preparedDeckTypes.length!==12)throw Error('Local test deck unavailable');\n        persistPreparedDeck(); const origBuild=buildBattleDeck; buildBattleDeck=function(...args){for(const x of targets)profile.unlocked[x]=true;preparedDeckTypes=[...targets,...preparedDeckTypes.filter(t=>!targets.includes(t))].slice(0,12); const k=origBuild.apply(this,args);for(let i=0;i<targets.length;i++){const j=battleDeckQueue.findIndex(id=>battleCardMap[id]?.type===targets[i]);if(j>=0){const slot=battleHandSlots.length-1-i;const tmp=battleHandSlots[slot];battleHandSlots[slot]=battleDeckQueue[j];battleDeckQueue[j]=tmp;}}window.__qaInDeck=Object.values(battleCardMap).map(c=>c.type);return k;}; window.__qaDepthLog=[];const oldCuts=af316DepthCuts;\n        af316DepthCuts=function(order){const c=oldCuts(order);if(c&&__qaDepthLog.length<220){const tracked=order.filter(u=>targets.includes(u.heroType)); if(tracked.some(u=>u.heroType===targets[0]))__qaDepthLog.push({c,time:elapsed,mode:af321Mode,units:tracked.map(u=>({type:u.heroType,team:u.team,lane:u.lane,x:u.x,hp:u.hp}))});}return c;};\n        };\n"+marker)
patch=r'''window.__qaSwordsmanHand=()=>{const wanted='af37_kilicli_asker';if(battleHandSlots.some(id=>battleCardMap[id]?.type===wanted))return;const j=battleDeckQueue.findIndex(id=>battleCardMap[id]?.type===wanted);if(j<0)throw Error('Test deck did not contain the Swordsman');const i=battleHandSlots.length-1;[battleDeckQueue[j],battleHandSlots[i]]=[battleHandSlots[i],battleDeckQueue[j]];renderBattleRoster();};window.__qaWalk=()=>{window.__qaFeet=[];window.__qaNum=[];window.__qaReceipts=[];const ce=af264CombatEvent;af264CombatEvent=function(ev,target,att,amount,kind){if(ev==='damaged'&&kind==='hit'&&amount>0&&target?.heroType==='af37_kilicli_asker'&&att?.heroType==='af37_kilicli_asker')__qaReceipts.push({target:target.uid,source:att.uid,amount,hp:target.hp,lane:target.lane,t:elapsed});return ce.apply(this,arguments);};const ac=addCombatText;addCombatText=function(x,y,s,...q){if(/^-\d/.test(String(s)))__qaNum.push({t:elapsed,x,y,s,seen:window.__AFPOnlineContext?.af317LastDamageNumber||0});return ac.call(this,x,y,s,...q);};window.__qaWords=[];window.__qaPhraseFrame=null;const ft=ctx.fillText;ctx.fillText=function(txt,x,y,...rest){if(playing&&(String(txt).length>0)){if(__qaPhraseFrame)__qaPhraseFrame.words.push([txt,x,y]);}return ft.call(this,txt,x,y,...rest);};const previous=af321DrawProjectiles;
 af321DrawProjectiles=function(...args){__qaPhraseFrame={t:elapsed,words:[]};__qaWords.push(__qaPhraseFrame);const result=previous.apply(this,args);
 const isBow=u=>u?.heroType==='af37_kilicli_asker';
 const rows=units.filter(isBow).map(u=>({id:u.uid,team:u.team,x:u.x,lane:u.lane,hp:u.hp,absorb:u.absorb||0,side:u._afSkeletonCloneSide,group:u._af290Group,artX:u._vis?.x,worldPx:laneX(u.x),renderGroup:u.af310BowGroup||0,muzzleX:u._vis?.muzzleX,hit:u._afHits||0}));
 const collect=p=>({id:p.u.uid,team:p.u.team,side:p.u._afSkeletonCloneSide,group:p.u._af290Group,lane:p.lane,t0:p.t0,t1:p.t1,x0:p.x0,y0:p.y0,sourceArt:p.u._vis?.x,sourceWorld:laneX(p.u.x),renderGroup:p.u.af310BowGroup||0,damage:p.damage,fizzle:!!p.fizzled,resolved:p.resolvedAt,target:p.target?.uid,muzzleX:p.u._vis?.muzzleX});
 const graves=fallenUnits.filter(g=>g.grave&&g.life>0).map(g=>({team:g.team,lane:g.lane,x:g.x,id:g.graveId,y:g.graveYOffset||0,life:g.life,start:elapsed+g.life,deathId:g.af310DeathId||0}));
 if((rows.length||graves.length)&&__qaFeet.length<3200)__qaFeet.push({t:elapsed,rows,graves,shots:af323Shots.filter(p=>isBow(p.u)).map(collect),resolved:af323Resolved.filter(p=>isBow(p.u)).map(collect)});
 return result;};};
'''
assert src.count(marker)==1
src=src.replace(marker,patch.encode()+marker)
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
           const x=new Target('ws://127.0.0.1:27873/ws',...args.slice(1));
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
        p.evaluate("()=>{window.__qaDepthSetup();window.__qaWalk();}")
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
    for p,_,_ in clients:p.evaluate('__qaSwordsmanHand()')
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

    for p in (host,away):
        p.wait_for_function('''()=>{const c=document.querySelector('#battleRoster .battlePick[data-hero-type="af37_kilicli_asker"]');return c&&Number(document.querySelector('#gold').textContent.split('/')[0])>=Number(c.querySelector('.battleEnergyCost').textContent);}''',timeout=50000)
    selector='#battleRoster .battlePick[data-hero-type="af37_kilicli_asker"]'
    before=[]
    for p in (host,away):
        v=p.locator(selector).first.evaluate('''c=>({className:c.className,cost:c.querySelector('.battleEnergyCost').textContent,label:c.getAttribute('aria-label'),energy:document.querySelector('#gold').textContent,seat:window.__AFPOnlineContext.seat})''')
        p.screenshot(path=out/f'seat-{v["seat"]}-CARD.png')
        before.append(v)
    print('BEFORE',before,flush=True)
    (out/'CARD.json').write_text(json.dumps(before,ensure_ascii=False))
    assert all('energy-ready' in v['className'] and 'oynanabilir' in v['label'] for v in before),before
    used={host:0,away:0}
    print("natural energy",[(w,p.locator("#gold").text_content()) for p,l,w in clients],flush=True)
    t=time.monotonic(); shots=set(); combat_start=None
    while time.monotonic()-t<65 and (combat_start is None or time.monotonic()-combat_start<16):
      for p in (host,away):
        if not used[p] and cast_card(p,lane,'[data-hero-type="af37_kilicli_asker"]'):used[p]=1
      if not all(used.values()):
        host.wait_for_timeout(200);continue
      if combat_start is None: combat_start=time.monotonic()
      tick=int(time.monotonic()-combat_start)
      if tick in (2,4,6,8,10,12,14,16) and tick not in shots:
        shots.add(tick)
        for p,l,w in clients:p.screenshot(path=out/f'{l}-{tick}.png')
      host.wait_for_timeout(140)
    dump=[{'width':w,'seat':state(p)['seat'],'frames':p.evaluate('__qaFeet'),'hits':p.evaluate('__qaReceipts'),'words':p.evaluate('__qaWords'),'enqueues':p.evaluate('__qaNum'),'tx':p.evaluate('window.__AFPOnlineContext?.af317DamageSeq||0'),'rx':p.evaluate('window.__AFPOnlineContext?.af317LastDamageNumber||0')} for p,l,w in clients]
    (out/'WALK.json').write_text(json.dumps({'lane':lane,'errors':errors,'trace':dump,'uses':list(used.values())},separators=(',',':'))+'\n')
    assert not errors and all(used.values()) and all(len(x['words'])>=50 and max((len(f['rows']) for f in x['frames']),default=0)==4 for x in dump)
    for x in dump:
        words={record[0] for f in x['words'] for record in f['words']}
        assert not words.intersection({'KEMİK DUVARI','EMİLDİ','5','AVANTAJ!','DİRENÇ','KESİLDİ','+'}), words
        hp_drops={p['id'] for f in x['frames'] for p in f['rows'] if p['hit']>0}
        assert len(hp_drops)==4, (x['width'],len(hp_drops))
        numbers=[n for n in x['enqueues'] if x['width']*.1<n['x']<x['width']*.9]
        print('damage',x['width'],x['seat'],len(numbers),len(words),x['tx'],x['rx'],flush=True)
        assert numbers, f"Missing actual minion damage numbers on {x['width']} / seat {x['seat']}"
        assert any(__import__('re').fullmatch(r'-[1-9]\d*', str(word)) for word in words), words
    for x in dump:
        full=[f for f in x['frames'] if len(f['rows'])==4]
        frame=next(f for f in full if all(isinstance(u.get('id'),int) and u['id']>0 for u in f['rows']) and len({u['id'] for u in f['rows']})==4)
        matrix=[[sum(u['team']==team and u['lane']==lane for u in frame['rows']) for lane in range(3)] for team in ('ally','enemy')]
        assert matrix==[[2 if z==lane else 0 for z in range(3)]]*2,matrix
        assert len({u['id'] for u in frame['rows']})==4
        assert all(len({round(u['x'],4) for u in frame['rows'] if u['team']==team and u['lane']==lane})==2 for team in ('ally','enemy'))
        assert not any('kılıçlı asker' in q[0].casefold() for f in x['words'] for q in f['words'])
        live={u['id']:(u['lane'],u['team']) for u in frame['rows']}
        stats={k:set() for k in live}
        for f in x['frames']:
            for u in f['rows']:
                k=u.get('id')
                if k in stats and (u['lane'],u['team'])==live[k]:stats[k].add(u['hp'])
        assert all(len(states)>1 for states in stats.values()),stats
        if x['seat']==1:
            impact={v['source'] for v in x['hits'] if v['amount']>0 and v['lane']==lane and v['target'] in live}
            assert live.keys()<=impact,(live,impact)
            print('positive HP loss per swordsman',x['hits'][:12],flush=True)
        print('formation',x['width'],matrix,len(full),'confirmed HP changes',len(stats),flush=True)
    remote=next(x for x in dump if x['seat']==2)
    local=next(x for x in dump if x['seat']==1)
    assert remote['rx']>0 and remote['rx']<=local['tx']
    ids=[v['seen'] for v in remote['enqueues'] if v['seen']>0 and remote['width']*.1<v['x']<remote['width']*.9]
    assert len(ids)>0 and len(ids)==len(set(ids)), ids
    for x in dump:
        clipped=[(f['t'],word,y) for f in x['words'] for word,px,y in f['words'] if __import__('re').fullmatch(r'-[1-9]\d*',str(word)) and x['width']*.1<px<x['width']*.9 and y<62]
        print('hud band',x['width'],len(clipped),'samples',clipped[:3],flush=True)
        assert lane!=0 or not clipped, (x['width'],clipped[:8])
    b.close()
sv.shutdown()
