"""Offline controlled Arena test. python battle.py input.html 800 /tmp/output [gl]"""
from playwright.sync_api import sync_playwright
import sys, pathlib
gl = sys.argv[4:] == ['gl']
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox', '--enable-unsafe-swiftshader'])
    p = b.new_page(viewport=dict(width=int(sys.argv[2]), height=360), device_scale_factor=2)
    p.on('pageerror', lambda e: print(str(e)[:130]))
    html = pathlib.Path(sys.argv[1]).read_bytes().replace(b'window.__AFP171Bridge={', b'window.lab={resize,draw,canvas,ctx,run(){window.__AFPTrainingBypass=true;startGame("arena");battlePaused=false;cancelAnimationFrame(af316Raf);units.length=0;\n for(let lane=0;lane<3;lane++)for(let d of [1,-1]){\n let type="afn_ayaz_kalkanlisi",s=af329Stats(type,1);\n units.push({team:d===1?\'ally\':\'enemy\',lane,x:.5-d*.14,hp:s.hp,maxHp:s.hp,speed:d*s.speed,mass:s.mass,power:s.power,atk:s.atk,cd:.2,attackPeriod:s.period,phase:0,heroType:type,level:1,isRoster:true});AFNewMinions.preload(type,true)}\n },step(){battlePaused=false;tick(last+90);cancelAnimationFrame(af316Raf);let u=units[0],t=u.trace;draw(0);return [t,u.trace,elapsed,u?.hp,u?._afHits,u?._vis?.px,af321Mode,playing,window.__afLastDrawError]}};window.__AFP171Bridge={').replace(b'return sprite || (state', b'u.trace=[state,frame];return sprite || (state')
    if gl:
        html = html.replace(b'gl.viewport(0,0,cw,bh);', b'window.flushCount=(window.flushCount||0)+1;gl.viewport(0,0,cw,bh);').replace(b'glCanvas.width=cw;', b'window.noop=(window.noop||0)+(glCanvas.width===cw);glCanvas.width=cw;').replace(b'units.length=0;\n for(let lane', b"units.length=0;spawn('ally',0);spawn('enemy',2);\n for(let lane")
    if gl:
        html = html.replace(b'let u=units[0],t=u.trace', b'let u=units[2],t=u.trace')
    p.route('**/*', lambda r: r.abort() if r.request.url.startswith(('https:', 'http:')) else r.continue_())
    p.evaluate('()=>{let m=new Map();let storage={getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>[...m.keys()][i],get length(){return m.size}};for(let k of ["localStorage","sessionStorage"])Object.defineProperty(window,k,{value:storage});let seed=23;Math.random=()=> (seed=seed*16807%2147483647)/2147483647;document.open()}')
    s = html.decode()
    for i in range(0, len(s), 1500000):
        p.evaluate('x=>document.write(x)', s[i:i + 1500000])
    p.evaluate('document.close()')
    p.wait_for_timeout(700)
    p.wait_for_timeout(1000)
    p.evaluate('lab.run()')
    p.wait_for_timeout(500)
    print(p.evaluate('()=>{let a=lab.step(),{ctx,canvas}=lab,read=()=>Array.from(ctx.getImageData(canvas.width/2,canvas.height/2,1,1).data),before=read();lab.resize();return [a,before,read(),getComputedStyle(canvas).filter,canvas.width]}'))
    rows = p.evaluate('n=>Array.from({length:n},()=>lab.step())', 7 if gl else 36)
    print(rows)
    assert all((r[7] and (not r[8]) and r[5] for r in rows))
    print('pose changes', sum((r[0] != r[1] for r in rows)))
    print(p.evaluate('[window.flushCount,window.noop,window.__afDrawErrors]'))
    import base64
    pathlib.Path(sys.argv[3] + '.png').write_bytes(base64.b64decode(p.evaluate('lab.canvas.toDataURL().split(",")[1]')))
