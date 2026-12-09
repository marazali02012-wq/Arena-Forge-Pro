"""Gate special-return FX cleanup on the real raid outcome and existing resource checks."""
import json,hashlib
from pathlib import Path
raid=Path('../b07-bitmap-owners/raid-return')
def read(n,h):
 d=raid/n; assert (raid/(n+'.exit')).read_text().strip()=='0'
 s=json.loads((d/'result.json').read_text());assert s['sha256']==h and len(s['rows'])==1
 r=s['rows'][0];assert r['width']==800 and not r['errors'] and r['spawn_seen'] and r['attack_visible'] and r['drags']>0
 assert len(r['results'])==1 and r['results'][0]['v']=='win'
 bef,aft=r['before'],r['after']
 assert aft['wins']==bef['wins']+1 and aft['level']==bef['level']+1
 for k in ('attack-blob','hd-image'):
  t=r['bitmap_after'][k]
  assert t['bytesCreated']>0 and t['bytesCreated']==t['bytesExplicitlyClosed'] and t['pending']==0
 return dict(source=h,drags=r['drags'],before=r['fx_before'],after=r['fx_after_13s'],level=[bef['level'],aft['level']],gains={k:aft[k]-bef[k] for k in ('wins','credits','relicDust')},**{f'{k}_sha256':hashlib.sha256((d/f'800-{k}.png').read_bytes()).hexdigest() for k in ('boss','result','returned')})
b=read('fx-special-800','2ec02331548e7f81eacba81acfec81a8c1c616cea4b31dc1b15c13da85d44ad8')
a=read('fx-special-fixed-800',Path('sha.txt').read_text().strip())
assert b['before']['fx'] and b['after']['fx']==b['before']['fx']
assert a['before']['fx'] and not a['after']['fx']
assert all(v['after']['raidVisible'] and v['after']['menuHidden'] and not v['after']['playing'] for v in (a,b))
assert b['gains']==a['gains'] and b['level']==a['level'],(b,a)
result=dict(before=b,after=a)
Path('SONUC.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
