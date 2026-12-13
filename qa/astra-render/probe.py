"""Run with python probe.py input.html output_dir [gait [sheet|rigs] [shader] | restore | screens | skin | shader]. Offline Chromium only."""
import sys, pathlib, json, base64
from playwright.sync_api import sync_playwright

root = pathlib.Path(__file__).resolve().parent
out = pathlib.Path(sys.argv[2])
out.mkdir(exist_ok=True)
source = pathlib.Path(sys.argv[1]).read_bytes()
anchor = b'window.__AFP171Bridge={'
assert source.count(anchor)==1
source = source.replace(anchor,(root/'probe.js').read_bytes()+anchor)
source = source.replace(b'return sprite || (state', b'u.trace=[state,frame];return sprite || (state')
source = source.replace(b"glCanvas=document.createElement('canvas');",b"window.testGL=glCanvas=document.createElement('canvas');")
if "gait" in sys.argv[3:]:
    source=source.replace(anchor,(root/'gait.js').read_bytes()+anchor)
    marker=b"ctx.drawImage(e.canvas,e.x0,e.y0);"
    assert source.count(marker)==1
    source=source.replace(marker,(root/'measure.js').read_bytes()+marker)
if "shader" in sys.argv[3:]:
    # QA only. Production still rejects software GL.
    source=source.replace(b"if(software){diag.gl=false;",b"if(false){diag.gl=false;")
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
    p=b.new_page(viewport=dict(width=800,height=360),device_scale_factor=2)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)[:180]))
    p.route('**/*',lambda r:r.abort())
    ev=p.evaluate
    p.evaluate('()=>{let m=new Map();let storage={getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>[...m.keys()][i],get length(){return m.size}};for(let k of ["localStorage","sessionStorage"])Object.defineProperty(window,k,{value:storage});let seed=23;Math.random=()=> (seed=seed*16807%2147483647)/2147483647;localStorage.setItem("afpFtueOffV1","1");document.open()}')
    s = source.decode()
    for i in range(0, len(s), 1500000):
        p.evaluate('x=>document.write(x)', s[i:i + 1500000])
    p.evaluate('document.close()')
    def snap(name):
        data=ev("lab.canvas.toDataURL().split(',')[1]")
        (out/(name+'.png')).write_bytes(base64.b64decode(data))
    p.wait_for_timeout(800)
    ev("Array.from(document.querySelectorAll('*')).find(e=>e.shadowRoot?.querySelector('[data-act=guest]'))?.shadowRoot.querySelector('[data-act=guest]').click()")
    p.wait_for_timeout(1200)
    print('home',ev('lab.status()'))
    if "restore" in sys.argv[3:]:
        ev("window.__afSeed=97;lab.start();lab.mode('2d');lab.setup(['af37_kilicli_asker'])")
        p.wait_for_timeout(400)
        ev("lab.step(2);lab.pause()")
        # Inject a cleared backing store and a recovery event, not a hardware GPU loss.
        fault="""()=>{const {canvas,ctx}=lab;
            const center=()=>Array.from(ctx.getImageData(canvas.width/2,canvas.height/2,1,1).data);
            const before=center();ctx.reset();const blank=center();
            canvas.dispatchEvent(new Event('contextrestored'));
            return [before,blank,center(),ctx.getTransform().a,lab.status()]}"""
        print("paused",ev(fault))
        snap("paused")
        ev("lab.resume();lab.exit()")
        p.wait_for_timeout(350)
        print("menu",ev(fault))
        ev("lab.start();lab.step(2)")
        print("re-entry",ev("lab.status()"),errors)
        sys.exit(0)
    if "gait" in sys.argv[3:]:
        if 'rigs' in sys.argv[3:]:
            p.wait_for_timeout(500)
            rows=ev((root/'rigs.js').read_text())
            print("meshes",len(rows),"frames",sum(r['frames'] for r in rows),errors)
            (out/'meshes.json').write_text(json.dumps(rows))
            print('exceptions',[r for r in rows if r['frames']!=32 or not r['visible'] or r['maxError']>2])
            sys.exit(0)
        ev("x=>window.__afQAGL=x",'shader' in sys.argv)
        ev("window.__afSeed=97;window.__AF321_FIXED_DPR=true;lab.start();lab.mode(window.__afQAGL?'gl':'2d')")
        if 'sheet' not in sys.argv:
            ev("gait.init(['af37_kilicli_asker','af37_orman_okcu','af37_agir_zirhli'])")
            p.wait_for_timeout(500)
            r=ev("gait.run()")
            (out/'walk.png').write_bytes(base64.b64decode(r.pop('png')))
            (out/'walk.json').write_text(json.dumps(r))
            print('walk',ev('lab.status()'))
        if 'sheet' in sys.argv:
            types=ev('gait.types()')
            rows=[]
            for i in range(0,len(types),3):
                group=types[i:i+3]
                ev("t=>gait.init(t)",group)
                p.wait_for_timeout(280)
                for _ in range(3):
                    ev('lab.redraw()')
                    p.wait_for_timeout(20)
                r=ev('t=>gait.capture(t)',group)
                rows+=r['rows']
                (out/f"group{i:02}.png").write_bytes(base64.b64decode(r['png']))
            (out/'units.json').write_text(json.dumps(rows))
            print(len(rows),[x for x in rows if not x[1]],ev('[lab.status(),lab.engine.diag.rendererKind,lab.engine.diag.drawCalls]'))
        print(errors)
        sys.exit(0)
    if "screens" in sys.argv[3:]:
        def screen(key):
            p.screenshot(path=str(out/(key+'.png')),scale='css',timeout=8000)
            print(key,ev('lab.status()'))
        screen('01home')
        ev("window.__AF321_FIXED_DPR=true;lab.start()")
        screen('02entry')
        ev("lab.setup(['afn_ayaz_kalkanlisi','af37_kilicli_asker','af37_orman_okcu'])")
        p.wait_for_timeout(600)
        # Wall time for 60 engine frames, not display FPS.
        print("ticks",ev("""()=>{
          lab.step(5);const samples=[];
          for(let i=0;i<60;i++){
            const t=performance.now();lab.step(1);samples.push(performance.now()-t);
          }
          samples.sort((a,b)=>a-b);
          return {p50:samples[29],p95:samples[56],bakes:lab.engine.diag.cpuSkinBakes}
        }"""))
        screen('03battle')
        ev('lab.pause()')
        screen('04pause')
        ev('lab.resume();lab.exit()')
        p.wait_for_timeout(500)
        screen('05menu')
        ev('lab.start()')
        screen('06restart')
        print(errors)
        sys.exit(0)
    ev('lab.start()')
    p.wait_for_timeout(400)
    print('start',ev('lab.status()'))
    ev("lab.setup(['afn_ayaz_kalkanlisi','af37_kilicli_asker','af37_orman_okcu'])")
    p.wait_for_timeout(650)
    print('rep',ev('lab.step(7)'))
    snap('rep')
    ev("lab.mixed();lab.mode('gl')")
    print('mixed',ev('[lab.redraw(),lab.status(),!!window.testGL]'))
    snap('mixed')
    ev("lab.mode('2d')")
    snap('fallback')
    print('fallback',ev('lab.status()'))
    ev("lab.mode('gl');lab.pause()")
    print('pause',ev('lab.status()'))
    ev("lab.resume();lab.exit()")
    p.wait_for_timeout(350)
    print('exit',ev('lab.status()'))
    ev("lab.start()")
    p.wait_for_timeout(350)
    print('again',ev('lab.status()'),errors)
    for name,flash in [("skin",0),("flash",.18)]:
        print(name,ev("f=>lab.rigTest(f)",flash))
        snap(name)
    if "skin" in sys.argv[3:]:
        print("errors",errors)
        sys.exit(0)
    ev("lab.setup(['af37_kilicli_asker','af37_orman_okcu','afn_ayaz_kalkanlisi'])")
    p.wait_for_timeout(350)
    print("preload",ev('lab.status()'))
    ev("lab.mode('gl')")
    ev("window.loss=window.testGL.getContext('webgl').getExtension('WEBGL_lose_context');loss.loseContext()")
    p.wait_for_timeout(150)
    print("loss",ev("[lab.redraw(),lab.status(),lab.engine.diag.lost,lab.engine.diag.drawCalls,lab.engine.diag.rendererKind]"))
    snap("loss")
    ev("loss.restoreContext()")
    p.wait_for_timeout(500)
    print("restore",ev("[lab.redraw(),lab.status(),lab.engine.diag.lost,lab.engine.diag.drawCalls,lab.engine.diag.rendererKind]"))
    snap("restore")
    print("errors",errors)
