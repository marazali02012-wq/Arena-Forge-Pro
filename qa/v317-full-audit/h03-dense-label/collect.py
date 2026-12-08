import json,collections,re
from pathlib import Path
from PIL import Image,ImageDraw
root=Path('..')
out=Image.new('RGB',(830,474),'#16202a');d=ImageDraw.Draw(out)
r={}
for i,key in enumerate(('before','after')):
 path=root/f'h03-dense-frame-{key}'/'proof-fixed'
 data=json.loads((path/'WALK.json').read_text())
 assert data['uses']==[1,1] and not data['errors']
 r[key]={}
 for j,c in enumerate(data['trace']):
  ft=[collections.Counter(x[0] for x in z['words']) for z in c['words']]
  assert max(len(f['rows']) for f in c['frames'])==18
  hits=len({p['id'] for f in c['frames'] for p in f['rows'] if p['hit']>0});assert hits==18
  shields=sum(p['absorb']>0 for f in c['frames'] for p in f['rows']);assert shields>0
  info={'width':c['width'],'frames':len(ft),'boneWallPeak':max(x['KEMİK DUVARI'] for x in ft),'absorbTextPeak':max(x['EMİLDİ'] for x in ft),'combinedPeak':max(x['KEMİK DUVARI']+x['EMİLDİ'] for x in ft),'unitsThatHit':hits,'shieldSamples':shields,'numberFrames':sum(any(re.match(r'^[+−-]\d',x) for x in a) for a in ft)}
  if c['seat']==1:assert info['numberFrames']>0
  r[key][c['seat']]=info
  shots={'before':('A-15.png','B-15.png'),'after':('A-15.png','B-15.png')}[key]
  im=Image.open(path/shots[j]).convert('RGB')
  x=i*415+7;y=j*235+5
  d.text((x,y),f'{key.upper()} · {c["width"]} px | Tepe {info["combinedPeak"]}',fill='#ffdb90')
  im.thumbnail((398,204));out.paste(im,(x,y+23))
assert all(r['after'][k]['combinedPeak']<r['before'][k]['combinedPeak'] for k in (1,2))
assert r['before'][1]['absorbTextPeak']>r['after'][1]['absorbTextPeak']>0
Path('SONUC.json').write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n')
out.save('YAZI.webp',quality=77)
print(r)
