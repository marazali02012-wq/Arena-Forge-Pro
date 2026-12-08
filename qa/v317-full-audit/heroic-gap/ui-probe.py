"""Fresh offline Arena UI observation, no external accounts or gameplay edits."""
from pathlib import Path
import hashlib,json,sys,os
from playwright.sync_api import sync_playwright
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
html=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(html).hexdigest()=='12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc'
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
class Server(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Content-Length',str(len(html)));self.end_headers();self.wfile.write(html)
s=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=s.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{s.server_port}/'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':800,'height':360})
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 page=c.new_page()
 page.goto(url,wait_until='load',timeout=90000);page.wait_for_function('window.afp309BootReady===true',timeout=30000)
 guest=page.locator('button[data-act=guest]').first;guest.click();guest.wait_for(state='hidden');page.wait_for_timeout(650)
 def buttons():
  return page.evaluate("""() => [...document.querySelectorAll('button,[role=button]')].filter(e=>e.getClientRects().length).map(e=>[e.innerText.trim().replace(/\s+/g,' ').slice(0,110),e.id,[...e.attributes].filter(x=>x.name.startsWith('data-')).map(x=>[x.name,x.value])]).filter(row=>row[0]||row[1])""")
 page.screenshot(path=out/'home.png')
 home=buttons()
 (out/'home-buttons.json').write_text(json.dumps(home,ensure_ascii=False,indent=2))
 for name,terms in {'decks':['Desteler'],'heroes':['Kahramanlar'],'minions':['Minyonlar'],'spells':['Büyüler'],'collection':['Koleksiyon'],'trophy':['Kupa Yolu'],'pass':['Sezon Bileti'],'guild':['Lonca'],'daily':['Günlük Görevler'],'other':['Diğer Modlar']}.items():
  if name!='decks':
   page.reload(wait_until='load',timeout=90000)
   page.wait_for_function('window.afp309BootReady===true',timeout=30000)
   if guest.is_visible():guest.click();guest.wait_for(state='hidden')
  choices=page.get_by_text(terms[0],exact=True).all()
  targets=[e for e in choices if e.is_visible()]
  if not targets:
   print('SKIP',name,flush=True);continue
  try:
   targets[0].click(timeout=3000);page.wait_for_timeout(450)
   btns=buttons()
   page.screenshot(path=out/(name+'.png'))
   (out/(name+'.json')).write_text(json.dumps({'buttons':btns,'clicked':terms[0]},ensure_ascii=False,indent=2))
   print(name,len(btns),flush=True)
  except Exception as e:
   print('BLOCK',name,str(e).splitlines()[0],flush=True)
 b.close()
