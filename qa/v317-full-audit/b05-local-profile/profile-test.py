#!/usr/bin/env python3
"""Real Arena account/slot scripts in Chromium; fake account identities, no network."""
import json, re, hashlib, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1]).read_bytes()
blocks=[m[0] for m in re.finditer(rb'<script\b[^>]*>(.*?)</script>',src,re.S)
        if b'ACCOUNT ISOLATION.' in m[1][:175] or b'explicit full-profile cloud backup/restore' in m[1][:175]]
assert len(blocks)==2
fixture=b'<!doctype html><meta charset="utf-8">'+b''.join(blocks)
key='arenaForgeProProfileV19'
rows=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  c=b.new_context(viewport={'width':w,'height':360})
  u='https://afp-qa.invalid/'
  def route(r):
   if r.request.url==u: r.fulfill(status=200,content_type='text/html; charset=utf-8',body=fixture)
   else: r.abort()
  c.route('**/*',route)
  c.add_init_script("""if(!localStorage.qaSetup){localStorage.setItem('arenaForgeProProfileV19',JSON.stringify({level:8,credits:917,xp:200,wins:7,heroLevels:{},unlocked:{archer:true}})); localStorage.qaSetup='1'}""")
  t=c.new_page(); errors=[]; prompts=[]
  t.on('pageerror',lambda e:errors.append(str(e)))
  def dialog(d):
   prompts.append(d.message.splitlines()[0])
   if len(prompts)==3: d.accept()
   else: d.dismiss()
  t.on('dialog',dialog);t.goto(u)
  def check(name,uid,credits,level):
   t.wait_for_function("""id=>window.AFPLocalProfileV165?.status().active===id&&!window.AFPV165Switching""",arg=uid)
   actual=t.evaluate("""() => {
     const p=JSON.parse(localStorage.arenaForgeProProfileV19);
     return [AFPLocalProfileV165.status().active,AFPCloudAuth.current()?.id||'guest',p.credits,p.level,AFPLocalProfileV165.isCurrentContext()];
   }""")
   assert actual==[uid,uid,credits,level,True],(name,actual)
   rows.append({'width':w,'case':name,'active':uid,'credits':credits,'level':level,'pass':True})
  def login(uid):
   with t.expect_navigation(url=u,wait_until='load'):
    t.evaluate("""id=>AFPCloudAuth.completeExternal({access_token:'fixture-'+id,refresh_token:'fixture-refresh-'+id,user:{id,email:id+'@example.invalid'}}, AFPCloudAuth.beginExternal())""",uid)
  def logout():
   with t.expect_navigation(url=u,wait_until='load'):
    t.evaluate("() => {AFPCloudAuth.logout();return true;}")
  def change(n,l):
   t.evaluate("""([n,l])=>{let p=JSON.parse(localStorage.arenaForgeProProfileV19);p.credits=n;p.level=l;localStorage.arenaForgeProProfileV19=JSON.stringify(p);}""",[n,l])
  check('guest-initial','guest',917,8)
  login('test-a');check('new-a-no-copy','test-a',250,1)
  change(351,3);t.reload();check('a-reopen','test-a',351,3)
  logout();check('guest-after-a','guest',917,8)
  login('test-b');check('new-b-no-copy','test-b',250,1)
  change(453,4);logout();check('guest-after-b','guest',917,8)
  login('test-a');check('returning-a','test-a',351,3)
  login('test-b');check('returning-b','test-b',453,4)
  t.evaluate("localStorage.removeItem('arenaForgeProProfileV19')");t.reload();check('recover-b-own-slot','test-b',453,4)
  logout();login('test-c');check('explicit-guest-copy','test-c',917,8)
  change(589,5);logout();check('guest-unchanged-after-copy','guest',917,8)
  assert prompts==['MİSAFİR İLERLEMESİ']*3,prompts
  assert not errors,errors
  c.close()
 b.close()
Path(sys.argv[2]).write_text(json.dumps({'sha256':hashlib.sha256(src).hexdigest(),'rows':rows},indent=2)+'\n')
print(f'{len(rows)}/{len(rows)} PASS')
