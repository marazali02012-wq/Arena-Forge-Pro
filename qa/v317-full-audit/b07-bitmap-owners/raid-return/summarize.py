from pathlib import Path
import json
from PIL import Image,ImageDraw
p=Path(__file__).resolve().parent
load=lambda f:json.loads(f.read_text())
v=[]
left=lambda r:r['bytesCreated']-r['bytesExplicitlyClosed']
for label,status in [('base','1'),('fixed','0')]:
 d=p/f'{label}-800'
 assert d.with_suffix('.exit').read_text().strip()==status
 q=load(d/'result.json')
 assert len(q['rows'])==1
 r=q['rows'][0]
 assert r['width']==800 and r['spawn_seen'] and r['attack_visible'] and r['drags']>0 and not r['errors']
 assert len(r['results'])==1 and r['results'][0]['v']=='win'
 assert r['after']['level']==6 and r['before']['level']==5 and r['after']['wins']==1 and r['before']['wins']==0
 before=r['bitmap_before'];after=r['bitmap_after']
 assert all(not after[k]['pending'] for k in ('attack-blob','hd-image'))
 v.append({'label':label,'sha256':q['sha256'],'before':r['before'],'after':r['after'],
 'result':r['results'][0]['v'],'drags':r['drags'],'errors':r['errors'],'return_is_real_raid_lobby':True,
 'bytes_before':{k:left(x) for k,x in before.items()},'bytes_after':{k:left(x) for k,x in after.items()}})
assert v[0]['bytes_before']==v[0]['bytes_after'] and all(x>0 for x in v[0]['bytes_after'].values())
assert v[1]['bytes_after']=={'attack-blob':0,'hd-image':0}
assert v[0]['before']==v[1]['before'] and v[0]['after']==v[1]['after']
assert (p.parent/'menu-retry-740.exit').read_text().strip()=='0'
n=load(p.parent/'menu-retry-740/menu.json');e=load(p.parent/'menu-retry-740/extra.json')
assert n['sha256']==e['sha256'] and not n['errors'] and not e['errors']
phases={'old_end':n['rows'][-1]['end'],'after_continue':n['menu'],'active_after_reentry':e['third'],'after_confirmed_quit':e['quit']}
vv={phase:{k:left(x) for k,x in z['bitmap_owners'].items()} for phase,z in phases.items()}
assert all(x==0 for x in vv['after_continue'].values()) and all(x==0 for x in vv['after_confirmed_quit'].values())
assert vv['active_after_reentry']['hd-image']>0
(p/'SONUC.json').write_text(json.dumps({'spider_800':v,'doruk_740_retest':{'sha256':n['sha256'],'stages':vv}},indent=2)+'\n')
sheet=Image.new('RGB',(740,190),'#151b28');d=ImageDraw.Draw(sheet)
for i,(label,fn) in enumerate([('800×360 · Örümcek Akını’na dönüş',p/'fixed-800/800-returned.png'),('740×360 · Doruk yeniden giriş',p.parent/'menu-retry-740/third-live.png')]):
 im=Image.open(fn).convert('RGB');im.thumbnail((367,175))
 d.text((4+i*370,4),label,fill='white');sheet.paste(im,(i*370,21))
sheet.save(p/'ONIZLEME.webp',quality=76,method=6)
print(v[0]['bytes_after'],v[1]['bytes_after'],vv)
