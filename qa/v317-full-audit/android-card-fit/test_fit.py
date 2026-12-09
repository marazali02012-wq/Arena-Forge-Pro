from pathlib import Path
from fit import RULE
from playwright.sync_api import sync_playwright
import base64,io
from PIL import Image
img=Image.new('RGB',(384,384),'#999f99'); buf=io.BytesIO();img.save(buf,format='WEBP')
uri='data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell',args=['--no-sandbox'])
 page=b.new_page()
 page.set_content('<style>.battlePick{position:relative;width:48px;height:58px;overflow:hidden}#hud .battlePick img{position:absolute;width:384px!important;height:384px!important;object-fit:contain!important;bottom:0;left:50%;transform:translateX(-50%)}span{position:absolute;z-index:1}</style><div id="hud"><div id="battleRoster"><button class="battlePick" id="card"><img src="'+uri+'"><span>3</span></button></div></div>')
 page.wait_for_function("document.querySelector('img').naturalWidth===384")
 snap="""()=>{const b=document.querySelector('#card'),i=b.querySelector('img'),r=i.getBoundingClientRect(),c=b.getBoundingClientRect();return {image:[r.x,r.y,r.width,r.height],card:[c.x,c.y,c.width,c.height],src:i.src,energy:b.innerText}}"""
 old=page.evaluate(snap);assert old['image'][2]==384 and old['image'][3]==384
 page.evaluate("()=>{const b=document.querySelector('#card');"+RULE+"}")
 new=page.evaluate(snap);X,Y,W,H=new['card'];x,y,w,h=new['image'];assert x>=X and y>=Y and x+w<=X+W and y+h<=Y+H
 assert (old['src'],old['energy'])==(new['src'],new['energy'])
 print('RED',old['image'][2:],'GREEN',new['image'][2:],'portrait and cost unchanged')
 b.close()
