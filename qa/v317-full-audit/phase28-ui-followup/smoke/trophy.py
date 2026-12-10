#!/usr/bin/env python3
"""Browser pair with seeded local trophies, real AL, failed storage, and reopen."""
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json,os,sys
from playwright.sync_api import sync_playwright
from runtime_stream import PIN,PRIOR,chunks,total,material
src,out=Path(sys.argv[1]),Path(sys.argv[2]);out.mkdir(exist_ok=True)
f,mapped,previous,target=material(src)
files={'/red/':previous,'/green/':target}
class Local(BaseHTTPRequestHandler):
    def log_message(self,*_):pass
    def do_GET(self):
        b=files.get(self.path)
        if b is None:self.send_error(404);return
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Security-Policy',"connect-src 'self'")
        self.send_header('Content-Length',str(total(b)))
        self.end_headers()
        try:
            for chunk in chunks(b):self.wfile.write(chunk)
        except (ConnectionResetError,BrokenPipeError):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Local);Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}'
init="""localStorage.setItem('afpFtueOffV1','1'); const afpQaSet=Storage.prototype.setItem;
Storage.prototype.setItem=function(k,v){
 if(this===localStorage&&k==='arenaForgeProProfileV19'){
  window.qaTrophyWriteAttempts=(window.qaTrophyWriteAttempts||0)+1;
  if(window.qaRefuseTrophyStorage){
   window.qaRefuseHits=(window.qaRefuseHits||0)+1;throw new DOMException('QA: quota blocked','QuotaExceededError');
  }
 }return afpQaSet.call(this,k,v);
};"""
snap="""()=>{const pick=p=>({cups:p.trophies,credits:p.credits,shards:{amber:p.shards?.afn_kehribar_sovalye||0,shadow:p.shards?.af37_golge_avcisi||0},
 creditsClaims:p.trophyRewardsClaimed||[], partsClaims:p.trophyHeroRewardsClaimed||[]});
return {live:pick(profile),disk:pick(JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}'))};}"""
rows=[]
def write():(out/'results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
  for width in map(int,os.environ.get('TROPHY_WIDTHS','740,800').split(',')):
   for color in os.environ.get('UI_VARIANTS','green').split(','):
    for target in (25,250):
     row={'sha256':PIN if color=='green' else PRIOR,'width':width,'variant':color,'target':target,'errors':[]};rows.append(row);write()
     ctx=browser.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True,reduced_motion='reduce')
     ctx.add_init_script(init);ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url+'/') else r.abort())
     p=ctx.new_page();p.on('pageerror',lambda e:row['errors'].append(str(e)))
     def boot():
      p.goto(f'{url}/{color}/',wait_until='load',timeout=80000)
      p.wait_for_function('window.afp309BootReady && window.AFXHub',timeout=40000)
      guest=p.locator('button[data-act=guest]:visible').first
      if guest.count():guest.tap()
      p.wait_for_function('window.AFPHomeV207.state().visible',timeout=24000)
     def cups(n):
      assert p.evaluate('x=>{profile.trophies=x;return __AFP171Bridge.saveTrophyProfile()}',n)
     def show():
      p.evaluate("AFXHub.openTab('road');AFXHub.sync()")
      p.locator('#afxRoad').wait_for(state='visible')
      p.locator('#afxRoad [data-afx-rd=b25]').first.tap()
      p.locator('#afxRoadInfo').wait_for(state='visible')
     modal=p.locator('#afxRoadInfo');claim=modal.locator('[data-afx-rdx=claim]')
     msg=modal.locator('.afx-rdMsg');close=modal.locator('[data-afx-rdx=close]')
     boot()
     if target==25:
      cups(24);show()
      row['locked']=modal.inner_text()
      assert 'KİLİTLİ' in row['locked'] and claim.count()==0
      close.tap()
     cups(target);show();assert claim.count()==1
     before=p.evaluate(snap);row['before']=before
     labels=p.evaluate("()=>Object.fromEntries(['afn_kehribar_sovalye','af37_golge_avcisi'].map(id=>[id,__AFP171Bridge.getTrophyHeroInfo(id)?.name]))")
     assert all(labels.get(id) for id in ('afn_kehribar_sovalye','af37_golge_avcisi'))
     row['reward_labels']=labels
     if target==25:
      p.evaluate('window.qaRefuseTrophyStorage=true')
      claim.tap();msg.wait_for(state='visible')
      row['rejected']=msg.inner_text()
      assert 'Ödül alınamadı' in row['rejected']
      assert p.evaluate('window.qaRefuseHits')>0
      assert p.evaluate(snap)==before
      p.evaluate('window.qaRefuseTrophyStorage=false')
      close.tap()
      modal.wait_for(state='hidden')
      show()
      assert msg.count()==0 and claim.is_enabled()
      assert p.evaluate(snap)==before
     attempts=p.evaluate('window.qaTrophyWriteAttempts||0')
     claim.tap()
     row['after_tap']={'progress':p.evaluate(snap),'writes_before':attempts,
                       'writes_after':p.evaluate('window.qaTrophyWriteAttempts||0'),
                       'static_message':msg.first.inner_text() if msg.count() else None}
     write()
     ok_msg=modal.locator('.afx-rdMsg.is-ok')
     ok_msg.wait_for(state='visible',timeout=6000)
     message=ok_msg.inner_text();row['receipt']=message
     expected=75 if target==25 else 325
     assert f'+{expected} kredi' in message
     if color=='green':
      amber=labels['afn_kehribar_sovalye']; shadow=labels['af37_golge_avcisi']
      assert f'{amber} +3 geliştirme parçası' in message
      assert (f'{shadow} +3 geliştirme parçası' in message)==(target==250),(shadow,message)
     else:
      assert 'geliştirme parçası' not in message
     post=p.evaluate(snap);row['after']=post
     s=post['live'];assert post['live']==post['disk']
     assert s['credits']-before['live']['credits']==expected
     assert s['shards']['amber']-before['live']['shards']['amber']==3
     assert s['shards']['shadow']-before['live']['shards']['shadow']==(3 if target==250 else 0)
     assert s['creditsClaims']==([25] if target==25 else [25,100,250])
     assert s['partsClaims']==([25] if target==25 else [25,100])
     assert claim.count()==0
     msg.scroll_into_view_if_needed()
     layout=msg.evaluate("""e=>{const r=e.getBoundingClientRect(),f=getComputedStyle(e);return {x:r.left,y:r.top,right:r.right,bottom:r.bottom,
       font:f.fontSize,overflow:e.scrollWidth>e.clientWidth};}""")
     row['layout']=layout
     assert 0<=layout['x'] and layout['right']<=width and 0<=layout['y'] and layout['bottom']<=360 and not layout['overflow']
     p.screenshot(path=out/f'{width}-{color}-{target}.png')
     close.tap();show()
     assert claim.count()==0 and p.evaluate(snap)==post
     boot();show()
     assert claim.count()==0 and p.evaluate(snap)==post
     assert not row['errors']
     row['status']='PASS';write();print(width,color,target,'PASS',flush=True)
     ctx.close()
  browser.close()
finally:
 write();server.shutdown()
