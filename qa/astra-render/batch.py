"""Execute the repository's native 59-unit arena smoke in an offline Chromium page."""
from pathlib import Path
import json
import sys
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[2]
smoke=(root/'yayin/rc1/m59_smoke.cjs').read_text()
js=smoke.split('const probe=`',1)[1].split('`.replace("steps"',1)[0]
subset=sys.argv[3:]
if subset:
    js=js.replace("PREP_HERO_TYPES.slice()", "PREP_HERO_TYPES.filter(t=>"+json.dumps(subset)+".includes(t))")
marker="})();\n\n\n\n</script>\n<script id=\"v246HeroicHomeLayout\">"
html=Path(sys.argv[1]).read_text()
assert html.count(marker)==1
html=html.replace(marker,js+marker)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-webgl'])
    p=b.new_page(viewport=dict(width=800,height=360))
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)[:200]))
    p.route('**/*',lambda r:r.abort())
    p.route_web_socket('**/*',lambda w:w.close())
    p.evaluate('()=>{let m=new Map();let storage={getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>[...m.keys()][i],get length(){return m.size}};for(let k of ["localStorage","sessionStorage"])Object.defineProperty(window,k,{value:storage});let seed=23;Math.random=()=> (seed=seed*16807%2147483647)/2147483647;localStorage.setItem("afpFtueOffV1","1");document.open()}')
    s = html
    for i in range(0, len(s), 1500000):
        p.evaluate('x=>document.write(x)', s[i:i + 1500000])
    p.evaluate('document.close()')
    print(errors,p.evaluate("typeof window.__m59"))
    p.wait_for_function("()=>!!window.__m59",timeout=30000)
    btn=p.locator('button[data-act="guest"]').first
    btn.evaluate("b=>b.click()",timeout=7000)
    btn.wait_for(state="hidden",timeout=7000)
    print("ready")
    p.evaluate("window.__afSeed=97")
    rows=p.evaluate("()=>__m59.run('ally',120)")
    bad=[r['type'] for r in rows if not r['drawn'] or not (r['attacks'] or r['specials']) or r['errors'] or r['thrown']]
    result=dict(count=len(rows),bad=bad,pageErrors=errors,graves=sum(bool(r['graves']) for r in rows))
    print(result)
    Path(sys.argv[2]).write_text(json.dumps(dict(result,rows=rows),indent=1))
    assert len({r['type'] for r in rows})==(len(subset) or 59) and not bad and not errors
