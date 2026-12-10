"""Paired Chromium test for A03 using the existing M07 engine fixture."""
import base64
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
from threading import Thread

from playwright.sync_api import sync_playwright

baseline, candidate, output = map(Path, sys.argv[1:])
output.mkdir(parents=True, exist_ok=True)
legacy = Path(__file__).resolve().parent.parent / 'fbx59-m05-m07/special-fixture.js'
fixture = legacy.read_bytes().replace(b'tick(last+25)', b'tick(last+40)')
fixture = fixture.replace(b'ready(){draw(0);return window.__AFPBattleSceneArtReady===true;}',
    b"""ready(){
      draw(0);
      if(typeof afA03Ground==='function')afA03Ground(1,.5,.2,1);
      return (!window.qaA03Ready||window.qaA03Ready())&&window.__AFPBattleSceneArtReady===true&&
        (typeof afA03Ground!=='function'||af310EarthImage?.naturalWidth===512);
    }""")
fixture = fixture.replace(b'   drawn=[];me.__qaBulkArm=false;',
    b"""   if(cut==='travel'&&me._af285S===AF285_CAST&&elapsed>=me._af285A+.20)
     af285Cancel(me,af285Def(me),'QA');
   window.a03GroundDraws=[];window.a03Atlas=null;window.a03ArtFrame=null;
   drawn=[];me.__qaBulkArm=false;""")
fixture = fixture.replace(b'   units=[me,target];',b'''   if(variant==='walk'){
     me.x=.5-dir*.34;
     me.speed=dir*.08;
     me._af285R=9999;
   }
   units=[me,target];''')
fixture = fixture.replace(b'if(cut&&me._af285S', b"if(cut==='wind'&&me._af285S")
fixture = fixture.replace(b'   window.a03GroundDraws=[];', b'''   if(cut==='hurt'&&frame===0)me.cd=99;
   if(cut==='hurt'&&(frame===3||frame===22)){
     if(frame===22)me.hp=1;
     af323ApplyHit(target,me,50);
   }
   window.a03GroundDraws=[];''')
fixture = fixture.replace(b'    atlas:me.__qaBulkAtlas??null,', b"""    atlas:window.a03Atlas, art:window.a03ArtFrame, body:!!me._vis,
    ground:window.a03GroundDraws, graves:fallenUnits.map(f=>[f.heroType,f.x,f.lane]),""")
fixture = fixture.replace(b"f.k==='fx_302_earth'",
    b"f.k==='lib'&&AF285_LIBKEYS[Math.floor(f.a)]==='fx_302_earth'")
marker = b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
hook = b'  const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);'
ground = b'    ctx.drawImage(image,(frame%4)*128,Math.floor(frame/4)*128,128,128,-w/2,-h*112/128,w,h);'
documents = {}
for path, html in (('/base', baseline), ('/candidate', candidate)):
    data = html.read_bytes()
    assert data.count(hook) == data.count(marker) == 1
    documents[path] = data.replace(marker, fixture + marker).replace(hook, hook + b"""
  if(u.uid===701){window.a03Atlas=sprite?.frame??null;window.a03ArtFrame=sprite?.a03Art??null;}""")
    if b'function afA03LoadArt()' in data:
        art_hook = b' function draw(u, ctx, now, x, y, px) {'
        assert documents[path].count(art_hook) == 1
        documents[path] = documents[path].replace(art_hook,
            b'window.qaA03Ready=()=>ready(afA03LoadArt());\n'+art_hook)
    if path == '/candidate' or b'function afA03Ground(' in data:
        assert documents[path].count(ground) == 1
        documents[path] = documents[path].replace(ground, ground + b"""
    window.a03GroundDraws?.push({lane,x,p,entry});""")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in documents:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(documents[self.path])

    def log_message(self, *_):
        pass


server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}'
results = {}
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    for path in documents:
        context = browser.new_context(viewport={'width': 740, 'height': 360})
        context.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
        context.route('**/*', lambda r: r.continue_() if r.request.url.startswith(url) else r.abort())
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url + path, timeout=90000)
        page.wait_for_function('window.afp309BootReady && window.qaBowSpecial')
        page.locator('button[data-act=guest]').first.click()
        page.evaluate('qaBowSpecial.start()')
        page.wait_for_function('qaBowSpecial.ready()')
        for width in (740, 800):
            page.set_viewport_size({'width': width, 'height': 360})
            for team in ('ally', 'enemy'):
                for lane in range(3):
                    for scenario in ('normal', 'special', 'wind', 'travel', 'hurt', 'walk'):
                        key = f'{width}-{team}-{lane}-{scenario}'
                        page.evaluate('args=>qaBowSpecial.setup(...args)',
                                      ['afn_toprak_yarici', team, lane, 'normal' if scenario=='hurt' else scenario])
                        rows, pictures = page.evaluate('''([kind, capture])=>{
                          const rows=[], pics={};
                          for(let i=0;i<52;i++){
                            const row=qaBowSpecial.step(kind);rows.push(row);
                            const phase=kind==='normal'&&row.hits&&(row.atlas===9||row.art===30)?'normal':
                              kind==='walk'&&row.art>=12&&row.art<24?'walk':
                              kind==='hurt'&&row.art===6?'hurt':
                              kind==='normal'&&row.art===0?'idle':
                              row.tunnel?'travel':row.phase===1?'entry':row.phase===3?'exit':null;
                            if(capture&&phase&&!pics[phase]&&
                               (phase!=='entry'||row.ground?.some(f=>f.entry)))
                              pics[phase]=qaBowSpecial.shot();
                          }
                          return [rows,pics];
                        }''', [scenario, path == '/candidate' and lane == 1])
                        for name, data in pictures.items():
                            (output / f'{key}-{name}.webp').write_bytes(base64.b64decode(data.split(',')[1]))
                        assert not errors and not any(row['err'] for row in rows), (key, errors)
                        results.setdefault(key, {})[path] = rows
        context.close()
    browser.close()
server.shutdown()
(output / 'trace.json').write_text(json.dumps(results, separators=(',', ':')))
for key, pair in results.items():
    old, new = pair['/base'], pair['/candidate']
    fields = ('t','phase','tunnel','travel','impactFx','hp','x','hits','graves','portal')
    for a, b in zip(old, new):
        assert {k:a[k] for k in fields} == {k:b[k] for k in fields}, (key, a, b)
        if b['tunnel']:
            assert b['atlas'] is None and not b['body'], (key, b)
        for ground in b['ground']:
            assert abs(ground['x'] - b['x'][0]) < 1e-9, (key, b)
        assert sum(not g['entry'] for g in b['ground']) <= 1
    if key.endswith('-special'):
        assert any(r['hp'][1]<3000 and r['impactFx'] for r in new), key
        assert any(r['phase']==3 and (r['atlas'] in range(30,40) or r['art'] in (0,11)) for r in new), key
        assert all(len(r['ground'])==1 for r in new if r['tunnel']), key
    elif key.endswith(('-wind', '-travel')):
        assert not any(r['phase']==3 or r['impactFx'] for r in new), key
        assert not any(r['phase']==0 and r['ground'] for r in new), key
    elif key.endswith('-hurt'):
        assert any(r['hp'][0]<3000 and r['hp'][0]>0 for r in new), key
        assert any(any(g[0]=='afn_toprak_yarici' for g in r['graves']) for r in new), key
        if b'const afA03ArtData' in documents['/candidate']:
            assert any(r['art'] in (5,6) for r in new), key
    elif key.endswith('-walk'):
        assert len({r['art'] for r in new if r['art'] in range(12,24)}) >= 8, key
    else:
        contacts = lambda rows,field: [b[field] for a,b in zip(rows,rows[1:]) if b['hits']>a['hits']]
        assert contacts(old,'atlas') == [9,9] and contacts(new,'art') == [30,30], key
print(len(results), 'paired scenes;', sum(len(p['/base']) for p in results.values()), 'equal steps')
