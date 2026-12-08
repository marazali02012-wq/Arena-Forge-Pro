"""Layout isolation: load the exact rule bytes and model unsupported inset only.
This test does not substitute for Android or a real tutorial playthrough."""
import json,os,re,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
old,new=map(Path,sys.argv[1:3])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox'])
 for w in (740,800):
  for legacy in (False,True):
   for src,expect in ((old,not legacy),(new,True)):
    rules=''.join(re.findall(r'#afpFtue(?: \.f-(?:slide|shade|gift))?\{[^}]+}',src.read_text()))
    assert len(re.findall(r'position:(?:absolute|fixed)',rules))==4
    if legacy:rules=rules.replace('inset:0;','')
    page=b.new_page(viewport={'width':w,'height':360})
    page.set_content('<style>'+rules+'</style><div id="afpFtue"><div class="f-gift"><button id="go">Hediye</button></div></div>')
    actual=page.evaluate("""() => {
     const o=document.querySelector('#afpFtue').getBoundingClientRect();
     const b=document.querySelector('#go').getBoundingClientRect();
     return {full:o.width===innerWidth&&o.height===innerHeight,
        hit:document.elementFromPoint(b.x+b.width/2,b.y+b.height/2)?.id==='go'};
    }""")
    assert actual=={'full':expect,'hit':expect},(w,legacy,src,actual)
    print(json.dumps({'source':src.name,'w':w,'legacySimulation':legacy,**actual}))
    page.close()
 b.close()
