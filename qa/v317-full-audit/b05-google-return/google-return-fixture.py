#!/usr/bin/env python3
"""Local auth UI cases. Native bridge and provider are controlled test doubles; no credentials."""
from pathlib import Path
from urllib.parse import urlparse,parse_qs
import hashlib,json,os,sys,ssl
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
doc=src.read_bytes();rows=[]
def exact_script(id):
 start=doc.index(f'<script id="{id}">'.encode())
 end=doc.index(b'</script>',start)+len(b'</script>')
 return doc[start:end]
fixture=b'<!doctype html><meta charset="utf-8"><div id="afqEntry"></div>'+exact_script('AFQA_ENTRY_V36067')+exact_script('AFP_GOOGLE_PKCE_V360162')
print('Fixture bytes',len(fixture),flush=True)
forbidden=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,n,code,g,ext in [(740,'cancel',200,True,True),(800,'missing-code',200,True,True),(740,'expired',200,True,True),(800,'exchange-failed',200,True,True)]:
  c=b.new_context(viewport={'width':w,'height':360},ignore_https_errors=True)
  u='https://appassets.androidplatform.net/assets/www/index.html' if ext is not None or n=='native-no-bridge' else 'https://afp-qa.invalid/index.html'
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1');window.__qaExternal=[];")
  if ext is not None:
   c.add_init_script("""window.AFPAndroidAuth={redirectUri:()=> 'com.arenaforgepro.game://auth-callback',openExternal:(url)=>{window.__qaExternal.push(url);return """+str(ext).lower()+""";}};""")
  c.add_init_script("window.__qaAuthStart=0;window.__qaAuthComplete=0;window.AFPCloudAuth={beginExternal(){window.__qaAuthStart++;return 1},completeExternal(){window.__qaAuthComplete++;throw Error('Synthetic token must not create a session')}};")
  tested=[]; exchange=[]
  def on_route(r):
   parsed=urlparse(r.request.url)
   if r.request.url==u: return r.fulfill(status=200,content_type='text/html; charset=utf-8',body=fixture)
   if parsed.path=='/auth/v1/settings' and r.request.method=='GET':
    tested.append({'method':r.request.method,'path':parsed.path})
    body={'external':{}} if g is None else {'external':{'google':g}}
    return r.fulfill(status=code,headers={'access-control-allow-origin':'*','content-type':'application/json'},body=json.dumps(body))
   if r.request.method=='OPTIONS' and parsed.path=='/auth/v1/settings': return r.fulfill(status=204,headers={'access-control-allow-origin':'*','access-control-allow-methods':'GET','access-control-allow-headers':'apikey,content-type'})
   if parsed.path=='/auth/v1/token' and r.request.method=='POST':
    exchange.append(parsed.path)
    return r.fulfill(status=503,headers={'access-control-allow-origin':'*','content-type':'application/json'},body='{}')
   if r.request.method=='OPTIONS' and parsed.path=='/auth/v1/token':
    return r.fulfill(status=204,headers={'access-control-allow-origin':'*','access-control-allow-methods':'POST','access-control-allow-headers':'apikey,content-type'})
   return r.abort()
  c.route('**/*',on_route)
  tab=c.new_page(); errors=[]
  tab.on('pageerror',lambda e:errors.append(str(e)))
  print('CASE',n,flush=True)
  tab.goto(u,wait_until='load',timeout=90000)
  tab.wait_for_function("window.AFQEntry?.isOpen() && !!window.AFPGoogleOAuth",timeout=30000)
  btn=tab.locator('[data-act=google]').first
  guest=tab.locator('[data-act=guest]').first
  guest.wait_for(state='visible')
  btn.click();tab.wait_for_function('window.__qaExternal.length===1')
  tab.evaluate("""async(name)=>{
    const next=new URL(window.__qaExternal[0]);
    const ret=new URL(next.searchParams.get('redirect_to'));
    if(name==='cancel')ret.searchParams.set('error','access_denied');
    if(name==='expired'){
      const k='afpGooglePKCENativeV1',p=JSON.parse(localStorage.getItem(k));
      p.created=Date.now()-600001;localStorage.setItem(k,JSON.stringify(p));
      ret.searchParams.set('code','local-qa-code');
    }
    if(name==='exchange-failed')ret.searchParams.set('code','local-qa-code');
    return window.AFPGoogleOAuth.completeFromApp(ret.toString());
  }""",n)
  m={'cancel':'Google girişi iptal edildi','missing-code':'doğrulama kodu dönmedi','expired':'oturum güvenliği doğrulanamadı','exchange-failed':'HTTP 503'}[n]
  tab.get_by_text(m,exact=False).first.wait_for(state='visible')
  assert guest.is_visible() and btn.is_enabled()
  assert tab.evaluate("!localStorage.getItem('afpGooglePKCENativeV1') && window.__qaAuthComplete===0")
  assert len(exchange)==(1 if n=='exchange-failed' else 0)
  tab.wait_for_timeout(1200);tab.screenshot(path=out/f'{n}.png')
  assert not errors,errors
  rows.append({'test':n,'width':w,'observed':m,'errors':errors,'settings_calls':len(tested),'synthetic_exchange_calls':len(exchange)})
  print(json.dumps(rows[-1],ensure_ascii=False),flush=True);c.close()
 b.close()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},ensure_ascii=False,indent=2)+'\n')
