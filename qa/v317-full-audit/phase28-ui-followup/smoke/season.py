#!/usr/bin/env python3
"""Local browser QA: real event tab and claim actions, fixture day 16."""
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json,os,sys
from playwright.sync_api import sync_playwright
from runtime_stream import PIN,PRIOR,chunks,total,material
base,out=Path(sys.argv[1]),Path(sys.argv[2]);out.mkdir(exist_ok=True)
f,mapped,previous,target=material(base)
paths={'/red/':previous,'/green/':target}
class Local(BaseHTTPRequestHandler):
    def log_message(self,*_):pass
    def do_GET(self):
        data=paths.get(self.path)
        if data is None:self.send_error(404);return
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Security-Policy',"connect-src 'self'")
        self.send_header('Content-Length',str(total(data)))
        self.end_headers()
        try:
            for chunk in chunks(data):self.wfile.write(chunk)
        except (ConnectionResetError,BrokenPipeError):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Local)
Thread(target=server.serve_forever,daemon=True).start()
origin=f'http://127.0.0.1:{server.server_port}'
seed="""()=>{
  const now=Date.now(), p=profile, d=86400000;
  p.seasonPass={season:8,startedAt:now-15.5*d,endsAt:now+12.5*d,xp:0,claimedFree:[],claimedPremium:[]};
  p.afpSeasonEv={season:8,weeks:{
    1:{battles:5,wins:1,deployed:25},
    2:{modes:['campaign','tower','arena'],wins:5,kills:30}},
    claimed:['w1c','w2b','w2c'],rank:[]};
}"""
snapshot="""()=>{const p=profile,x=AFPSeasonEvents.state();
 const take=p=>({credits:p.credits,claims:p.afpSeasonEv?.claimed, chests:(p.battleChests||[]).filter(Boolean).map(c=>[c.id,c.type])});
 return {day:x.day,week:x.week,pts:x.pts,current:take(p),stored:take(JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}'))};}"""
rows=[]
def save():(out/'results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
try:
 with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    for width in map(int,os.environ.get('SEASON_WIDTHS','740,800').split(',')):
      for color in os.environ.get('UI_VARIANTS','green').split(','):
        row={'sha256':PIN if color=='green' else PRIOR,'width':width,'variant':color,'page_errors':[]};rows.append(row);save()
        ctx=b.new_context(viewport={'width':width,'height':360})
        ctx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
        ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin+'/') else r.abort())
        p=ctx.new_page();p.on('pageerror',lambda e:row['page_errors'].append(str(e)))
        def ready():
          p.wait_for_function('window.afp309BootReady===true && window.__AF324')
          guest=p.locator('button[data-act=guest]').first
          if guest.is_visible():guest.click();guest.wait_for(state='hidden')
          p.wait_for_function('window.AFPHomeV207.state().visible')
        def event():
          p.evaluate("window.__AF324.go('event')")
          p.locator('button[data-act="eventTab:season"]:visible').first.click()
          p.locator('.afp-se-week').first.wait_for(state='visible')
        p.goto(f'{origin}/{color}/',wait_until='load',timeout=80000)
        ready();p.evaluate(seed);event()
        before=p.evaluate(snapshot);row['before']=before
        assert (before['day'],before['week'],before['pts'])==(16,3,300)
        week=p.locator('.afp-se-week')
        action=lambda i,sel:week.nth(i).locator(sel).count()
        labels=lambda i:week.nth(i).locator('.afp-se-badge').inner_text()
        expected=0 if color=='green' else 2
        assert action(0,'[data-act=battle]')==expected
        assert 'GEÇMİŞ HAFTA'==labels(0)==labels(1) if color=='green' else 'GEÇEN HAFTA'==labels(0)==labels(1)
        assert action(0,'[data-act="seasonEv:goal|w1a"]')==1
        assert action(1,'[data-act="seasonEv:goal|w2a"]')==1
        assert action(1,'[data-act="seasonEv:goal|w2x"]')==0
        assert action(1,'[data-act=battle]')==(0 if color=='green' else 1)
        assert action(2,'[data-act=battle]')==4 and action(3,'[data-act]')==0
        if color=='green':
          assert week.nth(0).get_by_text('SÜRESİ DOLDU',exact=True).count()==2
          assert week.nth(1).get_by_text('HEDEF ÖDÜLLERİNİ AL',exact=True).count()==1
        row['initial_actions']=[week.nth(i).locator('[data-act]').evaluate_all("(xs)=>xs.map(x=>x.dataset.act)") for i in range(4)]
        if color=='green':
          for i in (0,1):
            card=week.nth(i).locator('.afp-se-badge').last if i==0 else week.nth(i).get_by_text('HEDEF ÖDÜLLERİNİ AL',exact=True)
            card.scroll_into_view_if_needed()
            p.screenshot(path=out/f'{width}-{color}-week-{i+1}.png')
        else:
          week.nth(0).locator('.afp-se-badge').scroll_into_view_if_needed()
          p.screenshot(path=out/f'{width}-{color}-week-1.png')
        for id in ('w1a','w2a','w2x'):
          btn=p.locator(f'[data-act="seasonEv:goal|{id}"]')
          btn.click()
          btn.wait_for(state='detached')
        post=p.evaluate(snapshot);row['after']=post;save()
        assert post['current']==post['stored']
        assert post['current']['credits']==before['current']['credits']+350
        assert post['pts']==700
        assert set(post['current']['claims'])-set(before['current']['claims'])=={'w1a','w2a','w2x'}
        assert len(post['current']['chests'])==len(before['current']['chests'])+1
        assert post['current']['chests'][-1][1]=='battle'
        p.reload(wait_until='load',timeout=80000);ready();event()
        reopened=p.evaluate(snapshot);row['reopened']=reopened
        assert reopened==post
        assert all(not p.locator(f'[data-act="seasonEv:goal|{id}"]').count() for id in ('w1a','w2a','w2x'))
        assert not row['page_errors'],row['page_errors']
        row['status']='PASS';save();print(width,color,'PASS',flush=True)
        ctx.close()
    b.close()
finally:
 save();server.shutdown()
