#!/usr/bin/env python3
"""Two isolated Chromium clients, one simulated account, no live service."""
import hashlib,json,os,sys
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright,expect
src=Path(sys.argv[1]).read_bytes()
start=src.index(b'<script id="AFP_CLOUD_AUTOSYNC_ALL_MODES_V1">')
end=src.index(b'</script>',start)+len(b'</script>')
fixture=b'<!doctype html><meta charset="utf-8"><div id="afpCloudSaveStatus"></div><script>window.saveProfile=()=>true;</script>'+src[start:end]
url='https://afp-qa.invalid/'
cloud={'level':8,'coins':917}
failed=False
writes=[]
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 def route(r,client):
  global cloud
  path=urlsplit(r.request.url).path
  cors={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'GET,POST,OPTIONS'}
  if r.request.url==url:return r.fulfill(status=200,content_type='text/html',body=fixture)
  if path!='/rest/v1/player_profiles':return r.abort()
  if client=='A' and failed:return r.abort('internetdisconnected')
  if r.request.method=='OPTIONS':return r.fulfill(status=204,headers=cors)
  if r.request.method=='GET':return r.fulfill(status=200,json=[{'level':cloud['level'],'coins':cloud['coins']}],headers=cors)
  assert r.request.method=='POST'
  cloud=r.request.post_data_json;writes.append(client)
  return r.fulfill(status=204,headers=cors)
 def client(label,width):
  c=b.new_context(viewport={'width':width,'height':360});c.route('**/*',lambda r:route(r,label))
  c.add_init_script("""{
    const p={credits:917,level:8,xp:10,wins:7};
    localStorage.arenaForgeProProfileV19=JSON.stringify(p);
    localStorage.afpCloudAutoSyncV1='1';localStorage.afpProfileCloudOwnerV1='test-player';
    localStorage.afpSupabaseSessionV1=JSON.stringify({access_token:'fixture',user:{id:'test-player'}});
    localStorage.afpCloudLastSeenV1=JSON.stringify({uid:'test-player',level:8,coins:917});
  }""")
  t=c.new_page();t.goto(url);return t
 a=client('A',740);d=client('B',800)
 def update(t,level,credits):
  t.evaluate("""([level,credits])=>{const p=JSON.parse(localStorage.arenaForgeProProfileV19);Object.assign(p,{level,credits});localStorage.arenaForgeProProfileV19=JSON.stringify(p);window.saveProfile();}""",[level,credits])
 def check(name,value):
  assert value,name
  rows.append({'case':name,'pass':True})
 update(a,9,1045)
 failed=True
 a.evaluate("() => AFPCloudAutoSyncV1.syncNow()")
 expect(a.locator('#afpCloudSaveStatus')).to_contain_text('başarısız')
 check('network-disconnect-no-write-local-preserved',not writes and a.evaluate('JSON.parse(localStorage.arenaForgeProProfileV19).credits')==1045)
 failed=False
 a.evaluate("window.dispatchEvent(new Event('online'))")
 expect(a.locator('#afpCloudSaveStatus')).to_contain_text('hesabına kaydedildi',timeout=8500)
 check('online-event-retries',writes==['A'] and cloud['coins']==1045)
 update(d,8,999)
 d.evaluate("() => AFPCloudAutoSyncV1.syncNow()")
 expect(d.locator('#afpCloudSaveStatus')).to_contain_text('üzerine yazılmadı')
 check('older-second-client-does-not-replace-cloud',writes==['A'] and cloud['coins']==1045 and d.evaluate('JSON.parse(localStorage.arenaForgeProProfileV19).credits')==999)
 b.close()
Path(sys.argv[2]).write_text(json.dumps({'sha256':hashlib.sha256(src).hexdigest(),'rows':rows},indent=2)+'\n')
print(f'{len(rows)}/{len(rows)} PASS')
