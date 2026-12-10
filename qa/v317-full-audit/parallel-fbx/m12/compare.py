from pathlib import Path
from PIL import Image,ImageDraw
import json
names=[Path(x) for x in ('before','after')]
a,b=[json.loads((n/'trace.json').read_text()) for n in names]
assert a['rows'].keys()==b['rows'].keys() and len(b['rows'])==24
out={'before':a['sha'],'after':b['sha'],'mechanicalTicks':0,'cases':{}}
for id,r1 in b['rows'].items():
 r0=a['rows'][id]
 assert len(r0)==len(r1)==52
 assert all({k:v for k,v in l.items() if k!='bulk'}=={k:v for k,v in r.items() if k!='bulk'} for l,r in zip(r0,r1)),id
 hits=[(r['q'],p['hp'][1]-r['hp'][1]) for p,r in zip(r1,r1[1:]) if r['hp'][1]<p['hp'][1]]
 changed=[r['q'] for l,r in zip(r0,r1) if l['bulk']!=r['bulk']]
 full=id.endswith('-special')
 assert len(hits)==(2 if full else 1),id
 assert (bool(changed)==full) and (not full or min(changed)==hits[1][0]),id
 out['mechanicalTicks']+=len(r1)
 out['cases'][id]={'hits':hits,'changedPose':changed}
Path('SONUC.json').write_text(json.dumps(out,indent=2)+'\n')
grid=Image.new('RGB',(700,288),'#142032');caption=ImageDraw.Draw(grid)
for row,k in enumerate(('740-ally-0-af37_dovus_ustasi_ii-special','800-enemy-0-af37_dovus_ustasi_ii-special')):
 for col,(p,label,st) in enumerate(((names[0],'Once','first'),(names[1],'Sonra','first'),(names[0],'Once','second'),(names[1],'Sonra','second'))):
  s=Image.open(p/f'{k}-{st}.webp');w,h=s.size
  crop=s.crop((int(w*.39),int(h*.06),int(w*.61),int(h*.30))).resize((172,119),Image.Resampling.LANCZOS)
  x=col*175;y=row*144
  caption.text((x+3,y+4),f'{k[:3]} {label} {st}',fill='#f2e5cc');grid.paste(crop,(x+1,y+21))
grid.save('KANIT.webp',quality=85)
print('PASS',len(out['cases']),out['mechanicalTicks'])

