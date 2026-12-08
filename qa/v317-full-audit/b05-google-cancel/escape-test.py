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
 for w,n,code,g,ext in [(740,'ready-native',200,True,True),(800,'ready-native',200,True,True)]:
  c=b.new_context(viewport={'width':w,'height':360},ignore_https_errors=True)
  u='https://appassets.androidplatform.net/assets/www/index.html' if ext is not None or n=='native-no-bridge' else 'https://afp-qa.invalid/index.html'
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1');window.__qaExternal=[];")
  if ext is not None:
   c.add_init_script("""window.AFPAndroidAuth={redirectUri:()=> 'com.arenaforgepro.game://auth-callback',openExternal:(url)=>{window.__qaExternal.push(url);return """+str(ext).lower()+""";}};""")
  tested=[]
  def on_route(r):
   parsed=urlparse(r.request.url)
   if r.request.url==u: return r.fulfill(status=200,content_type='text/html; charset=utf-8',body=fixture)
   if parsed.path=='/auth/v1/settings' and r.request.method=='GET':
    tested.append({'method':r.request.method,'path':parsed.path})
    body={'external':{}} if g is None else {'external':{'google':g}}
    return r.fulfill(status=code,headers={'access-control-allow-origin':'*','content-type':'application/json'},body=json.dumps(body))
   if r.request.method=='OPTIONS' and parsed.path=='/auth/v1/settings': return r.fulfill(status=204,headers={'access-control-allow-origin':'*','access-control-allow-methods':'GET','access-control-allow-headers':'apikey,content-type'})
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
  if n in ('web','native-no-bridge'):
   assert btn.is_visible()==(n=='web')
   assert guest.is_visible()
   assert not tested and tab.evaluate('window.__qaExternal.length')==0
   tab.wait_for_timeout(1300)
   tab.screenshot(path=out/f'{n}.png')
   m='Web: Google ve misafir görünür' if n=='web' else 'Android köprüsü yok: Google gizli, misafir kullanılabilir'
  else:
   btn.click()
   if n=='ready-native':
    tab.wait_for_function('window.__qaExternal.length===1')
    arg=tab.evaluate('window.__qaExternal[0]')
    dest=urlparse(arg);q=parse_qs(dest.query);rd=urlparse(q['redirect_to'][0])
    assert dest.path=='/auth/v1/authorize' and q['provider']==['google'] and q['code_challenge_method']==['s256']
    assert rd.scheme=='com.arenaforgepro.game' and rd.netloc=='auth-callback' and len(q['code_challenge'][0])>=43
    assert tab.evaluate("!!localStorage.getItem('afpGooglePKCENativeV1')") and guest.is_visible()
    # The fake external browser opened, but an Android Back action supplies no callback.
    # Trigger only ordinary page lifecycle notifications, never a fake OAuth callback.
    tab.evaluate("""()=>{document.dispatchEvent(new Event('visibilitychange'));window.dispatchEvent(new Event('focus'));}""")
    tab.wait_for_timeout(2200)
    cancel=tab.locator('[data-act=cancel-google]').first
    assert cancel.is_visible() and cancel.is_enabled() and not guest.is_enabled()
    bounds=cancel.bounding_box()
    assert bounds and 0<=bounds['x']<bounds['x']+bounds['width']<=w and 0<=bounds['y']<bounds['y']+bounds['height']<=360,bounds
    tab.screenshot(path=out/f'{w}-pending.png')
    cancel.click()
    assert guest.is_enabled() and btn.is_enabled()
    assert tab.evaluate("!localStorage.getItem('afpGooglePKCENativeV1')")
    tab.wait_for_timeout(300);tab.screenshot(path=out/f'{w}-cancelled.png')
    btn.click();tab.wait_for_function('window.__qaExternal.length===2')
    isolated=tab.evaluate("""async()=>{
      const old=new URL(new URL(window.__qaExternal[0]).searchParams.get('redirect_to'));
      old.searchParams.set('error','access_denied');
      const k='afpGooglePKCENativeV1',latest=localStorage.getItem(k);
      const r=await window.AFPGoogleOAuth.completeFromApp(old.toString());
      return r===false&&latest&&localStorage.getItem(k)===latest;
    }""")
    assert isolated and not guest.is_enabled() and cancel.is_visible()
    cancel.click()
    assert guest.is_enabled() and btn.is_enabled() and tab.evaluate("!localStorage.getItem('afpGooglePKCENativeV1')")
    can_leave=True
    m='İptal düğmesi kilidi açtı; eski sonuç yeni denemeyi durdurmadı'
   else:
    expect={'disabled':'henüz etkin değil','unknown':'etkinliği doğrulanamadı','settings503':'HTTP 503','no-browser':'Güvenli Google giriş sayfası açılamadı'}[n]
    tab.get_by_text(expect,exact=False).first.wait_for(state='visible')
    assert guest.is_visible() and btn.is_enabled()
    assert tab.evaluate('window.__qaExternal.length')==(1 if n=='no-browser' else 0)
    assert not tab.evaluate("!!localStorage.getItem('afpGooglePKCENativeV1')")
    m=expect
   assert tested==[{'method':'GET','path':'/auth/v1/settings'}]*2,tested
   tab.wait_for_timeout(1300)
   tab.screenshot(path=out/f'{n}.png')
  assert not errors,errors
  rows.append({'test':n,'width':w,'observed':m,'errors':errors,'settings_calls':len(tested),'can_leave':can_leave})
  print(json.dumps(rows[-1],ensure_ascii=False),flush=True);c.close()
 b.close()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},ensure_ascii=False,indent=2)+'\n')

assert all(r['can_leave'] for r in rows), 'External Android browser closed without callback; no recovery action'
