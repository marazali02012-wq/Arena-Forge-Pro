#!/usr/bin/env python3
from pathlib import Path
import json
from PIL import Image,ImageDraw
base=Path(__file__).resolve().parent
load=lambda p:json.loads(p.read_text())
resident=lambda row:row['bytesCreated']-row['bytesExplicitlyClosed']
expected=(base/'sha.txt').read_text().strip()
red=load(base/'RED-SONUC.json')
rows=[]
sheet=Image.new('RGB',(744,384),'#181b22');d=ImageDraw.Draw(sheet)
for j,w in enumerate((740,800)):
 name=f'menu-fixed-{w}'
 exit_status=(base/(name+'.exit')).read_text().strip()
 p=base/name
 a=load(p/'menu.json')
 assert a['sha256']==expected and not a['errors']
 if exit_status!='0':
  assert w==740 and 'no rebuilt HD strip on actual mode reentry' in (base/(name+'.log')).read_text()
  before,menu=(r['bitmap_owners']['hd-image'] for r in (a['rows'][-1]['end'],a['menu']))
  assert resident(before)>0 and resident(menu)==0
  rows.append({'width':w,'sha256':expected,'first_two_results':[m['result']['v'] for m in a['rows']],
               'hd_bytes_before_continue':resident(before),'hd_bytes_at_mode_menu':resident(menu),
               'reentry':'reentered; no HD strip observed in short window, confirmed exit not reached in this run'})
  continue
 b=load(p/'extra.json');c=load(p/'result.json')
 assert {a['sha256'],b['sha256'],c['sha256']}=={expected}
 assert not (a['errors'] or b['errors'] or c['errors'])
 assert [m['result']['v'] for m in a['rows']]==['win','win']
 assert [m['before']['floor'] for m in a['rows']]==[1,2] and [m['after']['floor'] for m in a['rows']]==[2,3]
 after_replay=a['rows'][0]['owners_after_replay']
 assert resident(after_replay['attack-blob'])==0 and resident(after_replay['hd-image'])>0
 before,menu,third,quit=[stage['bitmap_owners']['hd-image'] for stage in (a['rows'][-1]['end'],a['menu'],b['third'],b['quit'])]
 assert resident(before)>0 and resident(menu)==0
 assert third['ready']>menu['ready'] and resident(third)>0 and resident(quit)==0
 assert menu['pending']==quit['pending']==0
 pid=a['rows'][0]['end']['pids']['renderer']
 assert pid and all(s['pids']['renderer']==pid for s in (a['rows'][1]['end'],a['menu'],b['third'],b['quit']))
 rows.append({'width':w,'sha256':expected,'floors':[1,2,3],'same_renderer':True,'errors':[],
              'replay_attack_bytes':resident(after_replay['attack-blob']),'replay_hd_bytes':resident(after_replay['hd-image']),
              'hd_bytes_before_continue':resident(before),'hd_bytes_at_mode_menu':resident(menu),
              'hd_bytes_on_third_start':resident(third),'hd_bytes_after_confirmed_exit':resident(quit),
              'renderer_rss_mib_at_points':{label:round(entry['rss_kib']['renderer']/1024,2) for label,entry in [('before',a['rows'][-1]['end']),('menu',a['menu']),('third',b['third']),('quit',b['quit'])]},
              'recreated_strips':third['ready']-menu['ready'],'four_points':{'before':before,'menu':menu,'third':third,'quit':quit}})
 for col,(f,title) in enumerate([('mode-after-results.png','DEVAM ile mod ekranı'),('third-live.png','Yeniden girilen 3. maç')]):
  img=Image.open(p/f).convert('RGB');img.thumbnail((366,180))
  x,y=4+370*col,20+192*(0 if w==800 else j);d.text((x,y-15),f'{w}×360 · {title}',fill='white');sheet.paste(img,(x,y))
(base/'SONUC.json').write_text(json.dumps({'before':red,'after':rows},indent=2)+'\n')
sheet.crop((0,0,744,198)).save(base/'ONIZLEME.webp',quality=74,method=6)
for r in rows:print(r['width'],r['hd_bytes_before_continue'],r['hd_bytes_at_mode_menu'],r.get('hd_bytes_on_third_start'),r.get('hd_bytes_after_confirmed_exit'))
