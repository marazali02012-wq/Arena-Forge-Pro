"""Controlled layout experiment; removing shorthand models the old CSS parser only."""
import os,re,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox'])
 for w in (740,800):
  for legacy in (True,False):
   for file,expect in ((sys.argv[1],not legacy),(sys.argv[2],True)):
    s=Path(file).read_text()
    block=s.split('<style id="AFQA_VICTORY_V36067_CSS">',1)[1].split('</style>',1)[0]
    modal=re.search(r'\.modal\{position:absolute;inset:0;[^}]+\}',s)[0]
    css=modal+'\n'+block
    if legacy:css=re.sub(r'(?<=;)inset:[^;{}]+;','',css)
    page=b.new_page(viewport={'width':w,'height':360})
    page.set_content('<style>*{box-sizing:border-box}body{margin:0}'+css+'</style><div id="end" class="modal afqv-open"><div class="afqv" data-kind="win"><div class="afqv-bg"></div></div></div>')
    values=page.evaluate("""() => ['#end','#end .afqv'].map(q => {const r=document.querySelector(q).getBoundingClientRect();return [r.x,r.y,r.width,r.height]})""")
    actual=all(x==[0,0,w,360] for x in values)
    assert actual==expect,(w,file,legacy,values)
    print(w,Path(file).name,'legacySimulation='+str(legacy),'fullViewport='+str(actual),values)
    page.close()
 b.close()
