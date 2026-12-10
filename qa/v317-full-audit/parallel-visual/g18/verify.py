from pathlib import Path
from PIL import Image,ImageDraw
import json,sys,collections
a,b,o=map(Path,sys.argv[1:4])
before=json.loads((a/'trace.json').read_text());after=json.loads((b/'trace.json').read_text())
assert before['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert before['rows'].keys()==after['rows'].keys()
summary={'before_sha':before['sha'],'after_sha':after['sha'],'fixtures':0,'placement_probes':0,'fit_moved':0,'no_drag':0,'drop_checks':0,'modes':[],'decisions':{},'render':{}}
for k,x in before['rows'].items():
 y=after['rows'][k]
 if k.endswith('-drop'):
  assert x==y,(k,x,y)
  bad,ok=x
  assert bad['after']['ended'] and ok['after']['ended']
  assert bad['before']['gold']==bad['after']['gold'] and bad['before']['count']==bad['after']['count']
  assert ok['before']['gold']==ok['after']['gold']+2 and ok['before']['count']+1==ok['after']['count'],x
  assert ok['after']['unit'][:2]==['archer',2]
  summary['drop_checks']+=2
  summary['decisions'][k]=x
  continue
 assert not x['err'] and not y['err'],k
 assert x['card'][1:]==y['card'][1:] and x['card'][0] in x['hand'] and y['card'][0] in y['hand'],k
 assert sorted(x['events'])==sorted(y['events']),(k,x['events'],y['events'])
 assert all(x[p]==y[p] for p in ('W','H','width','height','portal','energy','samples')),k
 labels=('ÜST','ORTA','ALT')
 def seq(e):return [v[0] for v in e]
 s,t=seq(x['events']),seq(y['events'])
 if 'body' in s and 'ALT' in s:
  assert all(s.index(l)<s.index('body') and t.index('body')<t.index(l) for l in labels),k
  summary['fit_moved']+=1
 if k.endswith('no-drag'):
  assert s==t==['body'],k
  summary['no_drag']+=1
 summary['fixtures']+=1;summary['placement_probes']+=len(x['samples'])
 summary['modes'].append([x['mode'],x['hasGL'],x['glError']])
 summary['render'][k]={'before':x['events'],'after':y['events']}
summary['modes']=[list(k) for k in sorted(set(map(tuple,summary['modes'])))]
assert summary['fixtures']==12 and summary['placement_probes']==204 and summary['fit_moved']==8 and summary['no_drag']==2 and summary['drop_checks']==4,summary
o.mkdir(exist_ok=True)
(o/'PARITE.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(800,388),'#111825');d=ImageDraw.Draw(sheet)
for k,w in enumerate((740,800)):
 for j,r in enumerate((a,b)):
  path=r/f'{w}-enemy-lower-page.png'
  p=Image.open(path).convert('RGB')
  assert p.size==(w,360),p.size
  xy=(20+j*400,27+k*193)
  d.text((xy[0],xy[1]-16),f'{w}x360 | '+('ONCE' if j==0 else 'SONRA'),fill='white')
  crop=p.crop((36,76,224,216)).resize((376,154))
  sheet.paste(crop,xy)
sheet.save(o/'G18-ONCE-SONRA.webp',quality=91)
print(json.dumps({k:v for k,v in summary.items() if k not in ('render','decisions')},ensure_ascii=False))
