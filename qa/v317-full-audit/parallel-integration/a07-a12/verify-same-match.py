from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib,re
here=Path(__file__).parent
src=Path(sys.argv[1]).read_bytes()
out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
sha=hashlib.sha256(src).hexdigest()
assert sha in ('3a2f63f9f2067668df71e6700d0764050a87f14efadad4ef4970451bb9b103b1','8980d308e030e182d8d7ef7cdd3a08aac540cdc9cd06c2fd108dfb4c768c0351')
doc=src
def add(old,text):
 global doc
 assert doc.count(old)==1,old
 doc=doc.replace(old,text+old,1)
marker=re.search(rb'\}\)\(\);\n{2,6}</script>\n<script id="v246HeroicHomeLayout">',src)
assert marker
add(marker.group(),"window.qaSharedFX=(()=>{\n const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};\n let ice,gate,target,doneIce,doneGate,marks=[];\n window.qaAA=(f,p)=>{if((f.card==='af37_buz_elementali'&&f.a===23)||(f.card==='afn_kapi_ustasi'&&f.a===2))marks.push([f.card,f.lane,f.x0,p,f.team]);};\n function make(id,team,lane,x,uid,ready){\n  const s=heroStats(id),d=team==='ally'?1:-1;\n  return {uid,heroType:id,team,lane,x,level:s.level,hp:3000,maxHp:3000,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:d,_af285R:ready};\n }\n return {\n  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;\n    try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}\n    stop();window.__AF321_FORCE_2D=true;af321Mode='2d';AFNewMinions.preload('afn_kapi_ustasi',true);AFNewMinions.preload('af37_buz_elementali',true);\n  },\n  ready(){draw(0);stop();return window.__AFPBattleSceneArtReady===true;},\n  setup(team){\n   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;\n   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];\n   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';\n   af330SeedRng(0x316);let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};\n   const d=team==='ally'?1:-1, enemy=team==='ally'?'enemy':'ally';\n   ice=make('af37_buz_elementali',team,0,.5-d*.0425,701,10.20);\n   target=make('af37_kilicli_asker',enemy,0,.5+d*.0425,702,9999);\n   gate=make('afn_kapi_ustasi',team,1,.5-d*.06,703,10.20);\n   allySharedHP=team==='ally'?39770:39819;enemySharedHP=team==='enemy'?39770:39819;\n   allyLaneHP.fill(allySharedHP);enemyLaneHP.fill(enemySharedHP);\n   units=[ice,target,gate];doneIce=doneGate=false;marks=[];draw(0);stop();\n  },\n  step(scene){\n   stop();\n   if(!doneIce&&ice._af285S===AF285_CAST&&elapsed-ice._af285A>.06){\n    if(scene==='cut')target.lane=2;\n    doneIce=true;\n   }\n   if(!doneGate&&gate._af285S===AF285_CAST&&elapsed>=gate._af285A){\n    if(scene==='cut'){if(gate.team==='ally'){allySharedHP=39819;allyLaneHP.fill(39819);}\n     else {enemySharedHP=39819;enemyLaneHP.fill(39819);}}\n    else {gate.lane=2;}\n    doneGate=true;\n   }\n   marks=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();\n   const read=z=>[z.uid,z.hp,z.x,z.lane,z._af285S||0,z._afHits||0,z.absorb||0,z.slowUntil||0,z.rootUntil||0,z._af285BrittleUntil||0,z._af285C?.lane??null];\n   return {t:elapsed,mechanics:[ice,target,gate].map(read),portal:[allySharedHP,enemySharedHP],laneHP:[allyLaneHP.slice(),enemyLaneHP.slice()],rng:af330State,marks:marks.slice(),cut:doneIce&&doneGate,err:window.__afLastDrawError||null};\n  },\n  shot(){return canvas.toDataURL('image/webp',.83)}\n };\n})();\n".encode())
add(b'  const im = afp298Img(e.s); if (!im) return;',b'  window.qaAA?.(f,p);\n')
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
res={'sha':sha,'rows':{}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,team in ((740,'ally'),(800,'enemy')):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true&&window.qaSharedFX')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaSharedFX.start()');p.wait_for_function('qaSharedFX.ready()',timeout=35000)
  for scene in ('live','cut'):
   key=f'{w}-{team}-{scene}'
   p.evaluate('x=>qaSharedFX.setup(x)',team)
   tr,pics=p.evaluate("""s=>{const rows=[],pics={};for(let j=0;j<100;j++){
    const r=qaSharedFX.step(s);rows.push(r);
    const kinds=new Set(r.marks.map(e=>e[0]));
    const ice=kinds.has('af37_buz_elementali'),gate=kinds.has('afn_kapi_ustasi');
    const put=(k,ok)=>{if(ok&&!pics[k])pics[k]=qaSharedFX.shot()}
    put('both',ice&&gate);put('ice',ice);put('gate',gate);if(j===42)put('fixed-t42',true);
   }return [rows,pics]}""",scene)
   assert not errors and not any(r['err'] for r in tr),(key,errors)
   for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
   res['rows'][key]=tr
   print(key,len(tr),sum(bool(x['marks']) for x in tr),flush=True)
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))

# 740 ally / 800 enemy, live and cut, 100 ticks each: 400 paired mechanics
# equal (HP, x, lane, phase, portals, laneHP, RNG). Live: A07 target takes 10;
# A12 really repairs 49; 37 ticks draw both cards' atlas per width. A12
# atlas retains original cast lane 1 instead of moved lane 2, 44 frames.
# Cut: A07 opponent moved out before impact (3000 HP unchanged), A12 portal
# filled by fixture before impact (not a heal); both atlas emissions absent
# versus 40 Ice + 44 Gate per width on the old candidate.
# Real game engine controlled Canvas; captures viewed at both widths.
# Trace before af982593879dc04021f0a658a0fc5a670d756dce293feb905eab80b3fcf626fb
# Trace after  60db54ece4ae85ee065d05475bada728ebcafcdc426ac9018fe0cc06565612c8
# Existing standalone matrices remain separate. No native/WebGL/A01/release.
