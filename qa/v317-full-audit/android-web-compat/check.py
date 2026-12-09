import json, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from hashlib import sha256
f=Path(sys.argv[1]).resolve()
assert sha256(f.read_bytes()).hexdigest()=='1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2'
result=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox'])
 for width in (740,800):
  ctx=b.new_context(viewport={'width':width,'height':360},offline=True)
  ctx.add_init_script("""delete Array.prototype.at; delete Object.hasOwn;
    window.__before={at:typeof [].at,has:typeof Object.hasOwn};""")
  page=ctx.new_page()
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f.as_uri(),wait_until="domcontentloaded",timeout=60000)
  page.wait_for_function("window.afp309BootReady === true",timeout=30000)
  page.get_by_text('Misafir Olarak Oyna',exact=False).first.wait_for(state='visible',timeout=20000)
  value=page.evaluate("""()=>({before:window.__before,last:[1,2].at(-1),own:Object.hasOwn({a:1},'a'),inherited:Object.hasOwn(Object.create({a:1}),'a'),bootHidden:document.getElementById('af309-boot').hidden})""")
  assert value==dict(before={'at':'undefined','has':'undefined'},last=2,own=True,inherited=False,bootHidden=True),value
  assert not errors, errors
  page.screenshot(path=f'login-{width}.png')
  result.append(dict(width=width,height=360,bootVisible=False,guestVisible=True,errors=errors,checks=value))
  ctx.close()
 b.close()
Path('result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('2/2 exact HTML feature-removal checks')
