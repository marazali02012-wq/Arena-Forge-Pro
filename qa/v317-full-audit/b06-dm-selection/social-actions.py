#!/usr/bin/env python3
"""Real B06 panel, two browsers, simulated RPC; no live requests."""
import hashlib,json,os,sys
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright,expect
doc=Path(sys.argv[1]).read_bytes();start=doc.index(b'<script id="AFP_SOCIAL_V1">')
script=doc[start:doc.index(b'</script>',start)+9]
fixture=b'<!doctype html><meta charset="utf-8"><div id="afwmWorldScreen"><div class="afwm-promo-rail"></div></div>'+script
url='https://afp-qa.invalid/'
players={'a':{'user_id':'a','nickname':'Deneme Ada','friend_code':'AAAAAAAA','level':4,'trophies':14,'online':True},
         'b':{'user_id':'b','nickname':'Deneme Bora','friend_code':'BBBBBBBB','level':3,'trophies':12,'online':True}}
pending=False;friends=False;world=[];dm=[];rows=[];errors=[];offline=False;blocked=False
def rpc(name,uid,args):
 global pending,friends,blocked
 other='b' if uid=='a' else 'a'
 if name=='afp_social_me':return players[uid]
 if name=='afp_trophy_seed_me':return {'trophies':0}
 if name=='afp_social_state':
  return {'friends':[players[other]] if friends else [],'incoming':[players['a']] if pending and uid=='b' else [],'outgoing':[players['b']] if pending and uid=='a' else [],'blocked':[players['b']] if uid=='a' and blocked else [],'unread':0}
 if name=='afp_friend_request':
  assert uid=='a' and args['p_code']==players['b']['friend_code'];pending=True;return {'status':'sent','nickname':players['b']['nickname']}
 if name=='afp_friend_respond':
  assert uid=='b' and pending and args['p_user']=='a';friends=args['p_accept'];pending=False;return {}
 if name=='afp_friend_remove':
  assert uid=='b' and args['p_user']=='a';friends=False;return {}
 if name=='afp_block':
  assert uid=='a' and args['p_user']=='b';blocked=args['p_block'];friends=False;return {}
 if name in ('afp_world_send','afp_dm_send'):
  isdm=name=='afp_dm_send'
  if isdm:assert friends and args['p_to']==other
  feed=dm if isdm else world
  feed.append(dict(players[uid],id=len(feed)+1,body=args['p_body'],created_at='2026-12-08T17:00:00Z',channel=args.get('p_channel')));return {'id':len(feed)}
 if name in ('afp_world_fetch','afp_dm_fetch'):
  isdm=name=='afp_dm_fetch'
  if isdm:assert friends and args['p_with']==other
  return [dict(m,mine=m['user_id']==uid) for m in (dm if isdm else world) if m['id']>args['p_after'] and (isdm or m['channel']==args['p_channel'])]
 raise AssertionError(name)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 def client(uid,w):
  c=b.new_context(viewport={'width':w,'height':360})
  def route(r):
   if r.request.url==url:return r.fulfill(status=200,content_type='text/html',body=fixture)
   path=urlsplit(r.request.url).path
   if not path.startswith('/rest/v1/rpc/'):return r.abort()
   headers={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'POST,OPTIONS'}
   if r.request.method=='OPTIONS':return r.fulfill(status=204,headers=headers)
   if offline and path.endswith('/afp_world_send'):return r.abort('internetdisconnected')
   assert r.request.headers['authorization']=='Bearer fixture-'+uid
   return r.fulfill(status=200,json=rpc(path.rsplit('/',1)[1],uid,r.request.post_data_json),headers=headers)
  c.route('**/*',route)
  c.add_init_script("localStorage.afpSupabaseSessionV1="+json.dumps(json.dumps({'access_token':'fixture-'+uid,'user':{'id':uid}})))
  t=c.new_page();t.on('pageerror',lambda e:errors.append(str(e)));t.goto(url)
  t.locator('#afpSocialLaunch').click()
  return t
 a=client('a',int(os.getenv('AF_WIDTH_A','740')))
 f=a.locator('#frAdd input');f.fill('BBBB-BBBB');a.locator('#frAdd button').click()
 a.wait_for_function("AFPSocialV1.status().me && !!document.querySelector('#afpSocialLaunch') ")
 expect(a.locator('#frSide')).to_contain_text('Deneme Bora');rows.append('a sends invite')
 d=client('b',1540-int(os.getenv('AF_WIDTH_A','740')))
 expect(d.locator('#frSide')).to_contain_text('Deneme Ada');d.locator('[data-act="accept"]').click()
 expect(d.locator('#frList')).to_contain_text('Deneme Ada');rows.append('b receives and accepts')
 d.locator('#frList [data-act="open-dm"]').click()
 d.locator('#dmForm input').fill('Özel mesaj denemesi');d.locator('#dmForm button').click()
 expect(d.locator('#dmMsgs')).to_contain_text('Özel mesaj denemesi');rows.append('b sends direct')
 a.evaluate("AFPSocialV1.close()");a.locator('#afpSocialLaunch').click()
 expect(a.locator('#frList')).to_contain_text('Deneme Bora');a.locator('#frList [data-act="open-dm"]').click()
 expect(a.locator('#dmMsgs')).to_contain_text('Özel mesaj denemesi');rows.append('a receives direct')
 a.locator('[data-tab="world"]').click()
 a.locator('#wForm input').fill('Genel sohbet denemesi');a.locator('#wForm button').click()
 expect(a.locator('#wMsgs')).to_contain_text('Genel sohbet denemesi');rows.append('a sends world')
 d.locator('[data-tab="world"]').click()
 expect(d.locator('#wMsgs')).to_contain_text('Genel sohbet denemesi')
 expect(d.locator('#wMsgs')).not_to_contain_text('Özel mesaj denemesi')
 rows.append('b receives world, direct text stays out of world')
 offline=True
 a.locator('#wForm input').fill('Bağlantı sonrası deneme');a.locator('#wForm button').click()
 expect(a.locator('.note.err')).to_contain_text('Sunucuya ulaşılamadı')
 expect(a.locator('#wForm input')).to_have_value('Bağlantı sonrası deneme')
 assert len(world)==1
 rows.append('disconnected send preserves unsent text')
 offline=False
 a.locator('#wForm button').click()
 expect(a.locator('#wMsgs')).to_contain_text('Bağlantı sonrası deneme')
 expect(a.locator('#wForm input')).to_have_value('')
 rows.append('retry delivers once')
 # B removes A from the friends screen while A has an open DM.
 a.locator('[data-tab="dm"]').click()
 expect(a.locator('#dmForm input')).to_be_enabled()
 a.locator('#dmForm input').fill('Gönderilmemiş taslak')
 d.locator('[data-tab="friends"]').click()
 d.locator('#frList [data-act="player"]').click()
 for _ in range(2):d.locator('[data-act="remove"]').click()
 expect(d.locator('#frList')).not_to_contain_text('Deneme Ada')
 rows.append('friend removal: initiator list refreshes')
 a.evaluate("AFPSocialV1.close()");a.locator('#afpSocialLaunch').click()
 expect(a.locator('#dmList')).not_to_contain_text('Deneme Bora')
 if os.environ.get('AF_CAPTURE'):a.screenshot(path=os.environ['AF_CAPTURE'])
 expect(a.locator('#dmForm input')).to_be_disabled()
 expect(a.locator('#dmForm input')).to_have_value('')
 expect(a.locator('#dmName')).to_have_text('')
 rows.append('friend removal: other client closes stale composer')
 a.locator('[data-tab="friends"]').click()
 f=a.locator('#frAdd input');f.fill('BBBBBBBB');a.locator('#frAdd button').click()
 expect(a.locator('#frSide')).to_contain_text('Deneme Bora')
 d.evaluate("AFPSocialV1.close()");d.locator('#afpSocialLaunch').click()
 d.locator('[data-act="decline"]').click()
 expect(d.locator('#frSide')).not_to_contain_text('Deneme Ada')
 a.evaluate("AFPSocialV1.close()");a.locator('#afpSocialLaunch').click()
 expect(a.locator('#frSide')).not_to_contain_text('Deneme Bora')
 rows.append('decline removes pending invite for both')
 d.locator('[data-tab="world"]').click();d.locator('#wForm input').fill('Deneme Bora genel mesaj');d.locator('#wForm button').click()
 expect(d.locator('#wMsgs')).to_contain_text('Deneme Bora genel mesaj')
 a.locator('[data-tab="world"]').click()
 expect(a.locator('#wMsgs')).to_contain_text('Deneme Bora genel mesaj')
 a.locator('#wMsgs [data-act="player"][data-uid="b"]').click()
 for _ in range(2):a.locator('[data-act="block"]').click()
 expect(a.locator('#wMsgs')).not_to_contain_text('Deneme Bora genel mesaj')
 a.locator('[data-tab="friends"]').click()
 expect(a.locator('#frSide [data-act="unblock"]')).to_be_visible()
 a.locator('#frSide [data-act="unblock"]').click()
 expect(a.locator('#frSide [data-act="unblock"]')).to_have_count(0)
 rows.append('block hides displayed message and unblock removes list entry')
 assert len(dm)==1 and len(world)==3 and not errors,(dm,world,errors)
 b.close()
Path(sys.argv[2]).write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'cases':rows,'widths':[int(os.getenv('AF_WIDTH_A','740')),1540-int(os.getenv('AF_WIDTH_A','740'))]},indent=2)+'\n')
print(f'{len(rows)}/{len(rows)} PASS')
