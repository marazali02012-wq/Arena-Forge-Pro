#!/usr/bin/env python3
"""One natural engine wave on the exact candidate and paired paused-dialog layout.
Real Playwright clicks/drags, test-only level fixture, CSS omission simulation.
"""
from argparse import ArgumentParser
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
import os
import time
from playwright.sync_api import sync_playwright
from prior_compose import BASE as EXPECTED, C as OLD, D as NEW
import mmap
from prior_compose import chunks,total,digest
CANDIDATE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73' 
GEOM="""()=>{
 const $=s=>document.querySelector(s), x=$('#af203Choice'), button=$('[data-echo-next]');
 const rect=n=>{const b=n.getBoundingClientRect();return [b.left,b.top,b.width,b.height]};
 const corners=[[2,2],[innerWidth-2,2],[2,innerHeight-2],[innerWidth-2,innerHeight-2]];
 const b=button.getBoundingClientRect();
 return {viewport:[innerWidth,innerHeight],rect:rect(x),button:rect(button),
      corners:corners.filter(([a,b])=>x.contains(document.elementFromPoint(a,b))).length,
      buttonHit:button.contains(document.elementFromPoint(b.left+b.width/2,b.top+b.height/2)),
      title:$('#af203WaveTitle').textContent};
}"""
SETUP="""({old,modern})=>{
 const found=[...document.querySelectorAll('style')].filter(x=>x.textContent.includes(modern));
 if(found.length!==1)throw Error('Expected exact single stylesheet owner');
 const target=found[0], original=target.textContent;
 const legacy=s=>s.replace('inset:0;','');
 const options={'stock-modern':old,'stock-no-inset':legacy(old),
      'candidate-modern':modern,'candidate-no-inset':legacy(modern)};
 window.__qaVariantEcho=(v)=>{
   if(!(v in options))throw Error('unknown variant');
   target.textContent=original.replace(modern,options[v]);
 };
}"""
STATE="""()=>{
 const s=__AFP295Debug.snap();
 return {allyHP:s.allyHP,enemyHP:s.enemyHP,units:s.units.length,playing:s.playing,
    mode:s.gameMode,wave:document.getElementById('af203BattleBar').textContent};
}"""
p=ArgumentParser(description=__doc__)
p.add_argument('stock',type=Path)
p.add_argument('out',type=Path)
p.add_argument('--natural-width',type=int,choices=(740,800),default=800)
opts=p.parse_args()
target=opts.out
target.mkdir(parents=True,exist_ok=True)
fp=opts.stock.open('rb')
mapped=mmap.mmap(fp.fileno(),0,access=mmap.ACCESS_READ)
candidate=[(mapped,0,len(mapped))]
assert digest(candidate)==CANDIDATE
report={'base_sha256':EXPECTED,'candidate_sha256':CANDIDATE,'comparisons':[],'errors':[]}

def save():
    (target/'result.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path!='/':return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(total(candidate)))
        self.end_headers()
        try:
            for chunk in chunks(candidate):self.wfile.write(chunk)
        except (BrokenPipeError,ConnectionResetError):pass

with ThreadingHTTPServer(('127.0.0.1',0),Handler) as http, sync_playwright() as pw:
    Thread(target=http.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{http.server_port}/'
    browser=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],
         args=['--no-sandbox','--disable-dev-shm-usage','--disable-webgl'])
    report['browser']=browser.version
    context=browser.new_context(viewport={'width':opts.natural_width,'height':360},device_scale_factor=1,
          has_touch=True,is_mobile=True,service_workers='block')
    context.route('**/*',lambda rt:rt.continue_() if rt.request.url==url else rt.abort())
    context.add_init_script("localStorage.setItem('afpFtueOffV1','1');")
    tab=context.new_page()
    tab.on('pageerror',lambda exc:report['errors'].append(str(exc)))
    try:
        tab.goto(url,wait_until='commit',timeout=35000)
        tab.wait_for_function('window.afp309BootReady===true',timeout=30000)
        tab.locator('button[data-act=guest]:visible').first.click(timeout=12000)
        tab.wait_for_function('window.AFPHomeV207.state().visible',timeout=18000)
        tab.evaluate("""()=>{
          let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
          const bridge=window.__AFP171Bridge, p=window.profile;
          for(const id of Object.keys(window.HERO_INFO).filter(bridge.isActiveMinion)){
            p.unlocked[id]=true;p.heroLevels[id]=20;
          }
          window.AFPEchoEvent.open();
        }""")
        tab.locator('#af203Intro [data-echo=start]:visible').click(timeout=8000)
        tab.wait_for_function("window.__AF39.playing()&&window.__AF39.mode()==='echo'",timeout=15000)
        print('Echo started through existing guest UI',flush=True)
        started=time.monotonic()
        modal=tab.locator('#af203Choice')
        plays=0
        card=tab.locator('#battleRoster .battlePick.energy-ready:visible').first
        while time.monotonic()-started<95:
            if modal.is_visible():break
            d=tab.evaluate('window.__AFP295Debug.snap()')
            if not d['playing']:raise AssertionError('Natural Echo ended before first wave modal')
            box=card.bounding_box(timeout=1000) if card.count() else None
            if box and not modal.is_visible():
                pressure=[sum(1 for u in d['units'] if u['team']=='enemy' and u['lane']==i and u['hp']>0) for i in range(3)]
                lane=max(range(3),key=lambda i:(pressure[i],i==1)) if any(pressure) else [1,0,2][plays%3]
                tab.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
                tab.mouse.down()
                tab.mouse.move(opts.natural_width*.39,d['lanes'][lane],steps=7)
                tab.mouse.up()
                plays+=1
                if plays%8==0: print(f'{plays} card drags, {time.monotonic()-started:.1f}s',flush=True)
            tab.wait_for_timeout(500)
        report['natural']={'width':opts.natural_width,'drags':plays,'seconds':round(time.monotonic()-started,2)}
        assert modal.is_visible(),'Natural first pulse not reached'
        report['natural']['state']=tab.evaluate(STATE)
        report['natural']['title']=tab.locator('#af203WaveTitle').inner_text()
        assert report['natural']['title']=='1. DALGA TEMİZLENDİ'
        print('Natural first wave reached',report['natural'],flush=True)
        tab.evaluate(SETUP,{'old':OLD.decode(),'modern':NEW.decode()})
        for width in (740,800):
            tab.set_viewport_size({'width':width,'height':360})
            tab.wait_for_function('(w)=>innerWidth===w',arg=width,timeout=8000)
            rows={}
            for v in ('stock-modern','candidate-modern','stock-no-inset','candidate-no-inset'):
                tab.evaluate('(v)=>window.__qaVariantEcho(v)',v)
                rows[v]=tab.evaluate(GEOM)
                frame=target/f'{width}-{v}.png'
                tab.screenshot(path=frame,timeout=12000)
                rows[v]['sha256']=sha256(frame.read_bytes()).hexdigest()
            assert rows['stock-modern']['rect']==rows['candidate-modern']['rect']==[0,0,width,360]
            assert rows['stock-modern']['button']==rows['candidate-modern']['button']
            assert rows['stock-modern']['corners']==rows['candidate-modern']['corners']==4
            assert rows['stock-no-inset']['corners']==1 and rows['stock-no-inset']['rect'][3]<360
            assert rows['candidate-no-inset']['rect']==[0,0,width,360]
            assert rows['candidate-no-inset']['button']==rows['stock-modern']['button']
            assert rows['candidate-no-inset']['corners']==4 and rows['candidate-no-inset']['buttonHit']
            report['comparisons'].append({'width':width,**rows})
            print('Geometry passed',width,flush=True)
            save()
        # Keep the candidate under the simulated lack of shorthand support for the actual click.
        report['before_continue']=tab.evaluate(STATE)
        tab.locator('#af203Choice [data-echo-next]:visible').click(timeout=8000)
        modal.wait_for(state='hidden',timeout=8500)
        tab.wait_for_function("document.querySelector('#af203BattleBar')?.textContent.startsWith('2/4')",timeout=8000)
        report['after_continue']=tab.evaluate(STATE)
        a,z=report['before_continue'],report['after_continue']
        assert a['playing'] and z['playing'] and a['mode']==z['mode']=='echo'
        assert a['allyHP']==z['allyHP'] and a['units']==z['units']
        assert not report['errors'],report['errors']
        report['pass']=True
    finally:
        save()
        context.close()
        browser.close()
        http.shutdown()
