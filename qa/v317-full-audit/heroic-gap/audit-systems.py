"""Fresh offline Arena UI observation, no external accounts or gameplay edits."""
from pathlib import Path
import hashlib,json,sys,os,re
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
 raw=page.evaluate('''() => {
  const book=Object.fromEntries(window.AFPStoryEncounter.books.map((x,i)=>[i+1,x.name]));
  const levels=Array.from({length:250},(_,i)=>{
    const {level,book,chapter,within,kind,zone,duration,goal}=window.AFPStoryEncounter.get(i+1);
    return {level,book,chapter,within,kind,zone,duration,goal};
  });
  return {book,levels};
 }''')
 assert len(raw['book'])==5 and len(raw['levels'])==250
 assert [x['level'] for x in raw['levels']]==list(range(1,251))
 from collections import Counter
 counts=Counter(x['kind'] for x in raw['levels'])
 assert counts=={'assault':175,'defense':50,'boss':25},counts
 chapters={(x['book'],x['chapter']) for x in raw['levels']}
 assert len(chapters)==25 and all(sum((l['book'],l['chapter'])==v for l in raw['levels'])==10 for v in chapters)
 # These live inside a closure, so read their exact source declarations separately.
 raw['flagTarget']=int(re.search(rb'var AF36_FLAG_TARGET=(\d+)',html)[1])
 timing=re.search(rb'var AF333_TIMING=({[^;]+});',html)[1].decode()
 safe=re.sub(r'([{,])([a-zA-Z]+):',r'\1"\2":',timing)
 raw['timing']=json.loads(safe)
 assert raw['flagTarget']==90 and raw['timing']['hand']['size']==5
 raw['checkedLevels']=len(raw['levels'])
 raw['examples']=[raw['levels'][i-1] for i in (1,3,6,10,50,51,60,101,151,201,250)]
 del raw['levels']
 raw['kindCounts']=dict(counts)
 raw['scope']='Offline Chromium read-only enumeration of stage definitions, not 250 natural matches.'
 (out/'SYSTEM-COUNTS.json').write_text(json.dumps(raw,ensure_ascii=False,indent=2)+'\n')
 print(raw['kindCounts'],len(chapters),raw['timing']['match']['arena'])
 b.close()
