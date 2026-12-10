import sys,os,json,hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
f,out,w,sha=Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
doc=f.read_bytes();assert hashlib.sha256(doc).hexdigest()==sha
out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
    if self.path!='/':self.send_error(404);return
    self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Security-Policy',"connect-src 'self'");self.end_headers();self.wfile.write(doc)
s=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
def snap(p):
 return p.evaluate("""()=>{const p=window.profile; return {coins:p.credits,opened:p.packsOpened||0,slots:(p.battleChests||[]).map(x=>x?{id:x.id,readyAt:x.readyAt,type:x.type}:null)}}""")
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for tier,coins,cards in [('small',75,1),('battle',175,2),('epic',350,3)]:
  c=b.new_context(viewport={'width':w,'height':360});c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  errors=[];p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
  def open_home():
   p.goto(url,wait_until='load',timeout=90000);p.wait_for_function('window.afp309BootReady===true',timeout=20000)
   g=p.locator('button[data-act=guest]').first
   if g.is_visible():g.click();g.wait_for(state='hidden')
   p.wait_for_function('AFPHomeV207.state().visible')
  open_home()
  p.evaluate("""(tier)=>{const n=Date.now(),anchor=n-600000;window.profile.battleChests=[{id:'qa-open',type:tier,earnedAt:anchor,startedAt:anchor,readyAt:n+7500},{id:'qa-next',type:'small',earnedAt:n,startedAt:0,readyAt:0},null,null];window.saveProfile();}""",tier)
  p.get_by_role('button',name='Sandıklar').first.click()
  slot=p.locator('button[data-chest-slot="0"][data-act="chestslot:0"]').first
  slot.wait_for(state='visible',timeout=10000)
  pre=snap(p)
  assert pre['slots'][0]['readyAt']>p.evaluate('Date.now()'),pre
  slot.click()
  modal=p.locator('#chestRevealBackdrop')
  assert not modal.is_visible() and snap(p)==pre
  p.get_by_role('button',name='SANDIĞI AÇ',exact=True).first.wait_for(state='visible',timeout=13000)
  assert p.evaluate('Date.now()')>=pre['slots'][0]['readyAt']
  slot.click();modal.wait_for(state='visible',timeout=10000)
  assert modal.locator('.chestRevealCard').count()==cards
  mid=snap(p)
  assert mid['coins']==pre['coins']+coins and mid['opened']==pre['opened']+1 and mid['slots'][0] is None and mid['slots'][1]==pre['slots'][1]
  p.wait_for_timeout(160);p.screenshot(path=out/f'{w}-{tier}-early.png',timeout=10000);p.wait_for_timeout(1100);p.screenshot(path=out/f'{w}-{tier}-reward.png',timeout=10000)
  modal.get_by_role('button',name='DEVAM ET',exact=True).click()
  modal.wait_for(state='hidden',timeout=10000)
  after=snap(p);assert after==mid
  open_home();restored=snap(p);assert restored==mid,(restored,mid)
  assert not errors,errors
  row={'width':w,'tier':tier,'expected_cards_shown':cards,'before':pre,'settled':mid,'after_continue':after,'after_reopen':restored}
  rows.append(row);print(json.dumps(row),flush=True)
  (out/'result.json').write_text(json.dumps({'sha256':sha,'rows':rows},indent=2)+'\n')
  c.close()
 b.close()
s.shutdown()
