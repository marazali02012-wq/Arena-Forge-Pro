from fit import RULE
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell',args=['--no-sandbox'])
 page=b.new_page()
 page.set_content('<style>button{position:relative;width:48px;height:58px;overflow:hidden}span.af215-group-art{position:absolute;display:block;background-image:var(--group-portrait);background-repeat:no-repeat;}</style><button id="c"><span class="af215-group-art" style="--group-portrait:linear-gradient(red, blue)"></span>2</button>')
 snap="""()=>{const b=document.querySelector('#c'),s=b.querySelector('.af215-group-art'),r=s.getBoundingClientRect(),c=b.getBoundingClientRect(),g=getComputedStyle(s);return {dims:[r.width,r.height],card:[c.width,c.height],bg:g.backgroundImage,label:b.innerText}}"""
 old=page.evaluate(snap);assert old['dims']==[0,0] and old['bg']!='none'
 page.evaluate("()=>{const b=document.querySelector('#c');"+RULE+"}")
 new=page.evaluate(snap);assert new['dims']==[44,54] and new['bg']==old['bg'] and new['label']==old['label']
 print('Group art CSS simulated RED',old['dims'],'GREEN',new['dims'],'source and cost unchanged')
 b.close()
