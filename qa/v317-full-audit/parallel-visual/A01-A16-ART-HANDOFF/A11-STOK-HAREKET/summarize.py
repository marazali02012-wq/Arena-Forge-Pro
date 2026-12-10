from pathlib import Path
from collections import Counter
from PIL import Image,ImageDraw,ImageFont
import json
P=Path('evidence')
T=json.loads((P/'trace.json').read_text()); assert len(T['runs'])==48
out={}; font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
for r in T['runs']:
 a=r['steps']; assert r['dims'][4]=='2d' and not any(s['err'] for s in a)
 out[r['key']]={'hpStart':a[0]['hp'],'hpFinal':a[-1]['hp'],'events':[(i,x['hp'],[(f['state'],f['frame']) for f in x['frames']]) for i,x in enumerate(a) if i and x['hp']!=a[i-1]['hp']], 'atlas':sorted({f['nativeW'] for x in a for f in x['frames']}),'frames':{k:sorted({f['frame'] for x in a for f in x['frames'] if f['state']==k}) for k in ('walk','attack','hurt','idle')},'rangeX':[min(x['xs'][0] for x in a),max(x['xs'][0] for x in a)]}
 print(r['key'],out[r['key']]['events'],out[r['key']]['frames'])
for width,team in ((740,'ally'),(800,'enemy')):
 selected=[]
 for kind in ('walk','normal','hurt','special'):
  k=f'{width}-{team}-L1-{kind}'; opts=sorted(P.glob(k+'-t*.webp'))
  ticks=[21,45] if kind=='walk' else [10,*[e[0] for e in out[k]['events']][:2]]
  for ti in ticks:
   if not opts:continue
   f=min(opts,key=lambda p:abs(int(p.stem.rsplit('-t',1)[1])-ti))
   if not any(q==f for s,q in selected):selected.append((kind,f))
 outimg=Image.new('RGB',(750,128*((len(selected)+1)//2)),'#172330'); d=ImageDraw.Draw(outimg)
 for i,(kind,f) in enumerate(selected):
  x=(i%2)*375;y=(i//2)*128
  d.text((x+5,y+3),f'{width} {team} | {kind} | '+f.stem.rsplit('-',1)[1],font=font,fill='white')
  outimg.paste(Image.open(f).resize((357,101)),(x+4,y+22))
 outimg.save(f'A11-STOK-{width}-{team}.webp',quality=92)
Path('SONUC.json').write_text(json.dumps(out,indent=2)+'\n')
