import json,math,sys
from pathlib import Path
prefix=sys.argv[1] if len(sys.argv)>1 else 'final'
width=800 if prefix=='final' else 740
d={v:json.loads(Path(f'{prefix}-{v}/result.json').read_text()) for v in ('base','ram')}
assert d['base']['sha256']=='920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c'
assert d['ram']['sha256']=='39fd2be8a58f41a94e78d686ef32d0a2a94a49af216c6f592ca810e9083b6145'
r={}
for variant,x in d.items():
 assert x['width']==width and not x['page_errors'] and len(x['attacks'])==2
 result=[]
 for n,record in enumerate(x['attacks'],1):
  assert record['keys']==['af37_cuce_savasci'] and len(record['events'])==1,(variant,n,record)
  t=record['events'][0]
  assert all(isinstance(t[k],(int,float)) and math.isfinite(t[k]) for k in ('seen','ready','eligible','hit','drawn')),(variant,n,t)
  assert t['ready']<=t['eligible'] and t['eligible']<=t['hit'],(variant,n,t)
  assert next(row for row in x['rows'] if row['name']==f'match-{n}-end')['drags']==1
  row=next(row for row in x['rows'] if row['name']==f'menu-{n}-natural')
  result.append({**t,'delay_ms':round((t['drawn']-t['eligible'])*1000,2),'decode_ms':round((t['ready']-t['seen'])*1000,2),'menu_bytes':row['pool']['bytes']})
 r[variant]=result
assert r['base'][1]['bitmapOnFirstDraw'] and not r['ram'][1]['bitmapOnFirstDraw'],r
assert all(r['base'][i]['menu_bytes']>0 and r['ram'][i]['menu_bytes']==0 for i in range(2)),r
assert all(t['delay_ms']==0 and t['missesBeforeHit']==0 for v in r.values() for t in v),r
Path(f'SONUC-{width}.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
