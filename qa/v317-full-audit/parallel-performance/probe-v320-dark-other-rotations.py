#!/usr/bin/env python3
"""TEST ONLY: natural-clock Dark Passage first authored atlas A/B.
No forced combat clock/spawn or release edits; unlock fixture and seeded offline route only.
"""
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import base64,hashlib,json,os,sys
src,out=map(Path,sys.argv[1:3]);kind=sys.argv[3]
assert kind in ('stock','candidate')
rotation=int(os.environ['DARK_QA_ROTATION'])
expected_name={1:'boss_ucurum_ejderi',2:'boss_bosluk_imparatoru'}[rotation]
stock=src.read_bytes()
def h(b):return hashlib.sha256(b).hexdigest()
assert h(stock)=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
def one(doc,old,new):
 assert doc.count(old)==1,old[:120]
 return doc.replace(old,new,1)
old=b"const af36BaseTick=tick;\ntick=function(ts){const r=af36BaseTick.apply(this,arguments);af36BossSpecialAttackTick();"
new=b"""const af36BaseTick=tick;
let afp263DarkAtlasForMatch=null;
tick=function(ts){const r=af36BaseTick.apply(this,arguments);af36BossSpecialAttackTick();
 if(playing&&gameMode==='duel'&&af35MatchKind==='dark'&&afp263DarkAtlasForMatch!==matchStats){
  try{
   const next=af263DuelBossDef();
   if(next){afp263DarkAtlasForMatch=matchStats;af263BossImg(next.key.slice(7),'idle');}
  }catch(_){}
 }"""
candidate=one(stock,old,new)
assert h(candidate)=='73a997fb1a114324790cf45c6dbc6a55eb4bb1772a602bd4683f81e679abd07b'
selected=stock if kind=='stock' else candidate
marker=b"window.__AFP295Debug={"
fixture=b"""
window.__qaFirstBoss={
 install(){
  if(this.installed)return;this.installed=true;
  const m=this, original=af36DrawBossArtwork,origRig=afp286DrawBossRig,origDraw=draw,origHero=drawHero,origSpawn=af36ForceBoss;
  af36ForceBoss=function(...args){
   const r=origSpawn.apply(this,args);
   if(r&&m.armed&&!m.spawn){
    const u=units.find(v=>v.isBoss&&v.team==='enemy');
    m.spawn={engineTime:elapsed,key:u?._afpBossArtKey,portalHP:enemySharedHP,
      lane:u?.lane,hp:u?.hp,atk:u?.atk,speed:u?.speed,period:u?.attackPeriod,camera:gameMode};
   }
   return r;
  };
  drawHero=function(u,...args){
   const scoped=m.armed&&u?.isBoss&&!m.trueArt;
   if(scoped){m.outer=true;m.outerSourceCalls=0;m.outerStack=null;}
   try{return origHero.call(this,u,...args);}
   finally{if(scoped){
    if(m.marked&&!m.marked.ok){
     m.marked.outerSourceCalls=m.outerSourceCalls;
     m.marked.outerVisual=!!u._vis;
     m.marked.outerStack=m.outerStack;
     m.marked.outerKind=af320Resolve(u).kind;
    }
    m.outer=false;
   }}
  };
  afp286DrawBossRig=function(u,...args){
   const ok=origRig.call(this,u,...args);if(m.inside&&ok)m.positiveRig=true;return ok;
  };
  af36DrawBossArtwork=function(u,...args){
   if(!m.armed||m.trueArt||!u?.isBoss)return original.call(this,u,...args);
   m.inside=true;m.sourceCalls=0;m.positiveRig=false;m.authoredIdleCalls=0;
   m.expectedSrc=window.AFP263BossArt?.[String(u._afp263Boss||'').slice(7)]?.idle||null;
   let ok;
   try{ok=original.call(this,u,...args);}finally{m.inside=false;}
   if(!m.marked){
    const key=u._afpBossArtKey||u._afp263Boss||'';
    const d=AFP286_BOSS_DEFS[key],K=d?.kind?AF321.get(d.kind):null;
    m.marked={key,ok:ok===true,textured:m.sourceCalls>0,images:m.sourceCalls,authoredIdleCalls:m.authoredIdleCalls,rig:m.positiveRig,
     kind:u._afp286?.last?.type||null,mode:gameMode,initialBossCount:units.filter(v=>v.isBoss).length,
     x:u._vis?.x??laneX(u.x),y:u._vis?.y??laneY(u.lane,u.x),px:u._vis?.px??0,lane:u.lane,hp:u.hp,
     norm:!!d?.norm,renderMode:af321Mode,atlasW:K?.img?.naturalWidth||0,atlasH:K?.img?.naturalHeight||0,
     engineTime:elapsed,dispatchMs:performance.now()-m.armAt};
   }
   return ok;
  };
  const oldImage=CanvasRenderingContext2D.prototype.drawImage;
  CanvasRenderingContext2D.prototype.drawImage=function(src,...args){
   const ret=oldImage.call(this,src,...args);
   if(this.canvas===canvas&&(src?.naturalWidth>0||src?.width>0)){
    if(m.inside){m.sourceCalls++;if(m.expectedSrc&&src?.src===m.expectedSrc)m.authoredIdleCalls++;}
    else if(m.outer){m.outerSourceCalls++;if(!m.outerStack)m.outerStack=new Error().stack.split('\\n').slice(2,5).map(s=>s.trim());}
   }
   return ret;
  };
  draw=function(...args){
   m.marked=null;
   const r=origDraw.apply(this,args);
   if(m.marked&&!m.first){m.first=m.marked;m.canvas=canvas.toDataURL('image/png');}
   if(m.marked&&!m.trueArt){
    if(m.marked.ok&&m.marked.textured){
     m.trueArt=m.marked;m.trueCanvas=canvas.toDataURL('image/png');
     const d=AFP286_BOSS_DEFS[m.trueArt.key],K=d?.kind?AF321.get(d.kind):null;
     m.atlas=K?.img?.src||null;
    }else m.fallbackFrames=(m.fallbackFrames||0)+1;
   }
   return r;
  };
 },
 boot(){
  return {builds:Object.keys(AFP286_QA.builds),errors:AFP286_QA.errors.slice(),playing};
 },
 go() {
  this.armed=true;this.armAt=performance.now();this.marked=null;this.first=null;this.canvas=null;this.atlas=null;
  this.trueArt=null;this.trueCanvas=null;this.fallbackFrames=0;this.spawn=null;
  window.__AF321_FORCE_2D=true;
  const oldQueue=window.__AFPQueueFallbackBypass,oldVs=window.__afVsPass;
  window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
  // Isolated guest fixture only: force access snapshot and first rotation, not the match clock.
  profile.af35Unlocks={...(profile.af35Unlocks||{}),darkPass:{at:Date.now(),snap:{trophies:400,bestFloor:5,wins:5}}};
  profile.af35Secret={...(profile.af35Secret||{}),darkWins:__DARK_ROTATION__};
  let seed=817;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
  let ret;
  try{ret=window.AFPDarkPass.start();}finally{window.__AFPQueueFallbackBypass=oldQueue;window.__afVsPass=oldVs;}
  if(!ret?.ok||!playing||!af36BossPending()||gameMode!=='duel')throw Error('Dark route not live: '+JSON.stringify(ret));
  const expected=af36BossArtForSpawn().key;
  return {mode:gameMode,expected,playing,startClock:elapsed};
 },
 routeReady(key){
  const d=AFP286_BOSS_DEFS[key],im=AF263_BOSS_IMG[key.slice(7)+'|idle'];
  return {assetRequested:!!im,assetReady:!!(im?.complete&&im.naturalWidth),exists:!!d,normalized:!!d?.norm,rig:!!(d?.kind&&AF321.get(d.kind)),building:!!d?.building,
   failed:!!d?.failed,full:Object.keys(AFP286_QA.builds),errors:AFP286_QA.errors.slice(),elapsed};
 }
};
"""
doc=one(selected,marker,fixture.replace(b'__DARK_ROTATION__',str(rotation).encode())+marker)
out.mkdir(exist_ok=True,parents=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(doc)))
  self.end_headers();self.wfile.write(doc)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
R={'stock_sha256':h(stock),'candidate_sha256':h(candidate),'tested_instrumented_sha256':h(doc),'kind':kind,'rotation':rotation,'rows':[],'complete':False}
def save():
 f=out/'results.tmp';f.write_text(json.dumps(R,indent=2)+'\n');f.replace(out/'results.json')
with sync_playwright() as pw:
 widths=tuple(map(int,os.getenv('DARK_QA_WIDTHS','740,800').split(',')))
 assert widths and all(w in (740,800) for w in widths)
 for width in widths:
  for mode in ('dark',):
   b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
   R['browser']=b.version
   c=b.new_context(viewport={'width':width,'height':360},is_mobile=True,has_touch=True,device_scale_factor=1)
   c.route('**/*',lambda route:route.continue_() if route.request.url==url else route.abort())
   c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
   p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
   p.goto(url,wait_until='commit',timeout=90000)
   p.wait_for_function('window.afp309BootReady===true',timeout=30000)
   # Observe same settled boot phase after completing the stock 1.2-second prewarm timer.
   p.wait_for_timeout(1350)
   boot=p.evaluate('window.__qaFirstBoss.boot()')
   assert boot['playing'] is False and not boot['errors']
   g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
   p.evaluate('window.__qaFirstBoss.install()')
   route=p.evaluate('m=>window.__qaFirstBoss.go(m)',mode)
   assert route['expected']==('afp263:'+expected_name),route
   p.wait_for_function("window.__AFPBattleSceneFrameReady&&window.__AFPBattleSceneArtReady",timeout=20000)
   # Fixed preparation budget, not a wait-until-ready acceptance loophole.
   p.wait_for_timeout(550)
   prep=p.evaluate('k=>window.__qaFirstBoss.routeReady(k)',route['expected'])
   import time
   actions=[];until=time.monotonic()+115
   while time.monotonic()<until:
    state=p.evaluate("()=>({first:!!window.__qaFirstBoss.first,game:window.__AFP295Debug.snap(),spawn:window.__qaFirstBoss.spawn})")
    if state['first'] or not state['game']['playing']:break
    battle=state['game'];enemies=[u for u in battle['units'] if u['team']=='enemy']
    lane=min(enemies,key=lambda u:u['x'])['lane'] if enemies else 1
    card=p.locator('#battleRoster .battlePick.energy-ready').first
    if card.count() and (r:=card.bounding_box(timeout=1400)):
     sx,sy=r['x']+r['width']/2,r['y']+r['height']/2
     p.mouse.move(sx,sy);p.mouse.down();p.mouse.move(width*.32,battle['lanes'][lane],steps=7);p.mouse.up()
     actions.append({'lane':lane,'enemyPortalHP':battle['enemyHP'],'allyPortalHP':battle['allyHP']})
    p.wait_for_timeout(420)
   if not p.evaluate('!!window.__qaFirstBoss.first'):
    R['rows'].append({'width':width,'mode':mode,'boot':boot,'route':route,'prep':prep,'actions':actions,'state':state,'page_errors':err,'first_frame_green':False,'blocked':'natural fight did not reach boss'});save()
    print(width,mode,'NO_BOSS',state,'actions',len(actions),flush=True)
    b.close();continue
   first,durl=p.evaluate('()=>[window.__qaFirstBoss.first,window.__qaFirstBoss.canvas]')
   try:p.wait_for_function('window.__qaFirstBoss.trueArt!==null',timeout=8500)
   except Exception:pass
   actual,actual_url,atlas,frames=p.evaluate('()=>[window.__qaFirstBoss.trueArt,window.__qaFirstBoss.trueCanvas,window.__qaFirstBoss.atlas,window.__qaFirstBoss.fallbackFrames]')
   if actual_url:
    exact=base64.b64decode(actual_url.split(',',1)[1],validate=True)
    (out/f'{width}-{mode}-first-correct-canvas.png').write_bytes(exact)
   else:exact=None
   canvas=base64.b64decode(durl.split(',',1)[1],validate=True)
   f=out/f'{width}-{mode}-first-canvas.png';f.write_bytes(canvas)
   pic=out/f'{width}-{mode}-hud.png';p.screenshot(path=pic,timeout=10000)
   row={'width':width,'mode':mode,'boot':boot,'route':route,'prep':prep,'first':first,
        'canvas_sha256':h(canvas),'actions':actions,'spawn':p.evaluate('window.__qaFirstBoss.spawn'),'first_correct':actual,'fallback_before_correct_frames':frames,
        'delay_to_correct_ms':round(actual['dispatchMs']-first['dispatchMs'],3) if actual else None,
        'correct_canvas_sha256':h(exact) if exact else None,'first_rig_atlas_sha256':h(base64.b64decode(atlas.split(',',1)[1])) if atlas and atlas.startswith('data:') else None,
        'hud_sha256':h(pic.read_bytes()),'page_errors':err}
   assert row['spawn'] and route['startClock']<1,row
   sp=row['spawn']
   row['spawn_trigger']='scheduled' if sp['engineTime']>=45 and sp['portalHP']>1 else 'portal' if 0<sp['engineTime'] and sp['portalHP']<=1 else 'unexpected'
   assert row['spawn_trigger']!='unexpected',row
   row['first_frame_green']=first['ok'] and first['textured'] and (first['authoredIdleCalls']>0 or first['rig']) and first['initialBossCount']==1 and first['key']==route['expected'] and not err
   R['rows'].append(row);save();print(width,mode,row['first_frame_green'],len(boot['builds']),first,flush=True)
   b.close()
srv.shutdown()
R['complete']=True;R['green']=all(x['first_frame_green'] for x in R['rows']);save()
