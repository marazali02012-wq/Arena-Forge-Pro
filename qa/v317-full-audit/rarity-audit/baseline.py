"""Unmodified exact candidate, real Chromium screenshots. No unlock/award/save injection."""
import os,sys,re,json,hashlib,traceback
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
raw=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha256(raw).hexdigest()
expected_sha=sys.argv[3] if len(sys.argv)>3 else '3757dd8d602c097695e09a09219d169829a89a05665a2f6109e5ecd248ad1028'
assert sha==expected_sha
patched=sha=='a7fdae97556be7ac9c592bb3980f68471e61dc9d9b082de16b1eb7a6664c987f'
palette={'common':'rgb(195, 206, 221)','rare':'rgb(85, 174, 255)','epic':'rgb(189, 132, 255)','legend':'rgb(255, 182, 72)','platinum':'rgb(98, 242, 226)'}
marks={'common':'●','rare':'▲','epic':'■','legend':'◆','platinum':'✦'}
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
  try:self.wfile.write(raw)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=sv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{sv.server_port}/'
examples={'common':'af37_kilicli_asker','rare':'af37_isik_sifacisi','epic':'af37_alev_muhafizi','legend':'af37_zehirci','platinum':'afn_kirik_saat_efendisi'}
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True,device_scale_factor=1)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  row={'width':w,'sha256':sha,'errors':errors,'examples':{},'scope':'offline fresh guest; tutorial off only for visual inspection'}
  def snap(label):p.screenshot(path=out/f'{w}-{label}.png')
  style="""e=>{let s=getComputedStyle(e),r=e.getBoundingClientRect();return {className:e.className,text:e.innerText,border:s.borderColor,shadow:s.boxShadow,outline:s.outlineColor,outlineStyle:s.outlineStyle,background:s.backgroundColor,opacity:s.opacity,rect:{x:r.x,y:r.y,w:r.width,h:r.height},hit:e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))}}"""
  try:
   p.goto(url,wait_until='load',timeout=90000)
   p.wait_for_function("window.afp309BootReady===true && window.AF59Roster && window.AFPMinionGroups && window.__AFP171Bridge && window.AFPGuideHost",timeout=45000)
   g=p.locator('button[data-act=guest]:visible').first;g.tap();g.wait_for(state='hidden')
   row['catalog']=p.evaluate("""()=>{
    const B=window.__AFP171Bridge,G=window.AFPMinionGroups,P=B.getProfile();
    return window.AF59Roster.ids().map(id=>{
      const i=B.getTrophyHeroInfo(id),g=G.group(id);
      const need=window.AFP36Col?.trophyNeed(id)??null;
      return {id,name:i.name,rarity:i.rarity,group:g,groupLabel:G.name(g),rune:G.runeName(g),energy:window.AFPGuideHost.minion(id).energy,level:Math.max(1,+P.heroLevels?.[id]||1),parts:+P.shards?.[id]||0,unlocked:!!P.unlocked?.[id],powerCost:G.puCost(id),shardCost:G.shardReq(id,1),starter:B.isStarterMinion(id),pass:B.passMinionLevel(id),trophy:need};
    });
   }""")
   counts={}
   for x in row['catalog']:counts[x['group']]=counts.get(x['group'],0)+1
   assert counts=={'common':14,'rare':13,'epic':16,'legend':12,'platinum':4},counts
   assert len({x['id'] for x in row['catalog']})==59
   row['legacyBoss']=p.evaluate("""()=>Object.values(window.AFP36Col?.db()||{}).filter(x=>x.kind==='boss').map(({id,name,rarity,cost})=>({id,name,rarity,cost}))""")
   p.get_by_role('button',name='Desteler',exact=True).first.tap()
   p.locator('#battlePrepOverlay .hmdDeckSlot.filled').first.wait_for(state='visible')
   p.wait_for_timeout(500)
   row['deck']=p.evaluate("""()=>{const slots=[...document.querySelectorAll('#battlePrepOverlay .hmdDeckSlot.filled')],d=window.__AF39.deck();return slots.map((e,i)=>({id:d[i]?.t,rarity:d[i]?.rarity,cls:e.className,style:getComputedStyle(e).borderColor,shadow:getComputedStyle(e).boxShadow}));}""")
   assert len(row['deck'])==12
   if patched:
    groups={x['id']:x['group'] for x in row['catalog']}
    for card in row['deck']:assert card['style']==palette[groups[card['id']]],card
    assert p.locator('#battlePrepOverlay .hmdDeckSlot.filled .afp-rarity-mark').count()==12
   snap('deck-original')
   for group,id in examples.items():
    q=p.locator('#battlePrepOverlay .hmdPoolCard[data-deck-type="'+id+'"]')
    q.scroll_into_view_if_needed();q.wait_for(state='visible')
    row['examples'][group]={'id':id,'pool':q.evaluate(style)}
    if patched:
     assert q.get_attribute('data-afp-rarity')==group
     assert row['examples'][group]['pool']['border']==palette[group]
     marker=q.locator('.afp-rarity-mark')
     assert marker.count()==1 and marker.inner_text()==marks[group] and marker.is_visible()
     geometry=q.evaluate("""e=>{
      const m=e.querySelector('.afp-rarity-mark').getBoundingClientRect(),r=e.getBoundingClientRect();
      const overlap=(a,b)=>Math.min(a.right,b.right)>Math.max(a.left,b.left)&&Math.min(a.bottom,b.bottom)>Math.max(a.top,b.top);
      const badges=[...e.querySelectorAll('.hmdCostBadge,small,.afp99-lock')].map(n=>n.getBoundingClientRect());
      return {fits:m.left>=r.left&&m.right<=r.right&&m.top>=r.top&&m.bottom<=r.bottom,noBadgeOverlap:badges.every(b=>!overlap(m,b)),size:[m.width,m.height]};
     }""")
     row['examples'][group]['markGeometry']=geometry
     assert geometry['fits'] and geometry['noBadgeOverlap'],geometry
    snap(group+'-pool')
    q.tap()
    detail=p.locator('#hmdHeroDetailOverlay.open');detail.wait_for(state='visible')
    assert detail.get_attribute('data-hero-type')==id
    row['examples'][group]['detailLabel']=detail.locator('[data-afp93="rarity"]').inner_text()
    row['examples'][group]['detailText']=detail.inner_text()
    if patched:assert row['examples'][group]['detailLabel']=={'common':'Sıradan','rare':'Nadir','epic':'Epik','legend':'Efsanevi','platinum':'Platin'}[group]
    snap(group+'-detail')
    detail.locator('.hmdHeroDetailClose').tap();detail.wait_for(state='hidden')
   # Real touch drag of a common starter toward a different slot; cancel without changing the save.
   deck0=p.evaluate('window.__AF39.deck().map(x=>x.t)')
   common=deck0.index(examples['common'])
   legend=deck0.index(examples['legend'])
   slot=p.locator('#battlePrepOverlay .hmdDeckSlot[data-slot="'+str(common)+'"]')
   target=p.locator('#battlePrepOverlay .hmdDeckSlot[data-slot="'+str(legend)+'"]')
   row['selection']={'commonBefore':slot.evaluate(style),'legendBefore':target.evaluate(style)}
   a=slot.bounding_box();z=target.bounding_box();assert a and z
   start=[a['x']+a['width']/2,a['y']+a['height']/2];dest=[z['x']+z['width']/2,z['y']+z['height']/2]
   cdp=cx.new_cdp_session(p)
   def touch(kind,xy=None):cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[] if xy is None else [{'x':xy[0],'y':xy[1],'id':1}]})
   touch('touchStart',start)
   for i in range(1,7):
    touch('touchMove',[start[j]+(dest[j]-start[j])*i/6 for j in (0,1)]);p.wait_for_timeout(60)
   p.wait_for_timeout(180)
   row['selection'].update(commonDuring=slot.evaluate(style),legendDuring=target.evaluate(style),ghostCount=p.locator('.af334136DragGhost').count(),targetCount=p.locator('.af334136DropTarget').count())
   if patched:
    assert row['selection']['legendDuring']['border']==palette['legend']
    assert row['selection']['legendDuring']['outlineStyle']=='dashed'
   snap('actual-drag-selection')
   touch('touchCancel');p.wait_for_timeout(600)
   assert p.evaluate('window.__AF39.deck().map(x=>x.t)')==deck0
   snap('drag-cancelled')
   # Active minion collection uses the actual grouping UI, not the legacy DB.
   p.locator('#hmdDeckClose:visible').first.tap()
   p.get_by_role('button',name='Minyonlar',exact=True).first.tap()
   for group in ('rare','platinum','boss','common','epic','legend'):
    tab=p.locator('[data-act="mgroup:'+group+'"]:visible').first
    tab.wait_for(state='visible');tab.tap();p.wait_for_timeout(300)
    row.setdefault('filters',{})[group]=p.locator('#af324Shell').inner_text()[:5000]
    snap('collection-'+group)
    if patched and group!='boss':
     q=p.locator('#af4Screen .afp134-card[data-act="hero:'+examples[group]+'"]').first
     q.scroll_into_view_if_needed();q.tap();p.wait_for_timeout(250)
     q=p.locator('#af4Screen .afp134-card[data-act="hero:'+examples[group]+'"]').first
     assert q.get_attribute('data-afp-rarity')==group
     assert q.locator('.afp-rarity-mark').inner_text()==marks[group]
     selected=q.evaluate(style)
     row.setdefault('collectionSelected',{})[group]=selected
     assert selected['border']==palette[group] and selected['outlineStyle']=='dashed',selected
     snap('collection-selected-'+group)
   row['complete']=True
  except Exception as e:
   row['complete']=False;row['failure']=str(e);row['trace']=traceback.format_exc()
   try:snap('failure')
   except Exception:pass
  finally:
   (out/f'{w}-baseline.json').write_text(json.dumps(row,ensure_ascii=False,indent=2))
   print(w,'complete',row['complete'],row.get('failure',''),flush=True)
   rows.append(row);cx.close()
 b.close()
(out/'summary.json').write_text(json.dumps({'sha256':sha,'rows':rows},ensure_ascii=False,indent=2))
assert all(r['complete'] and not r['errors'] for r in rows),[(r['width'],r.get('failure'),r['errors']) for r in rows]
