from pathlib import Path
import sys,json
from PIL import Image,ImageDraw
a,b,out=map(Path,sys.argv[1:])
ja,jb=[json.loads((p/'trace.json').read_text()) for p in (a,b)]
assert ja['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert jb['sha']=='866ca6b6d535eb203047b46f1b79b0dc05895fbb500a4e681e266f16ff51f249'
assert ja['rows'].keys()==jb['rows'].keys()
rect_keys=('l','r','t','b')
def intersects(x,y):
 return x['r']>y['l'] and x['l']<y['r'] and x['b']>y['t'] and x['t']<y['b']
guide={'ÜST','ORTA','ALT'}
def box(x,y):return dict(l=x-22,r=x+22,t=y-11,b=y+2)
res={'source_sha':ja['sha'],'candidate_sha':jb['sha'],'rows':{},'fixture':'Forced 115 CSS px QA DOM pill; real browser drawing, controlled simultaneous drag and stock-engine special, not natural UI.'}
for k,old in ja['rows'].items():
 new=jb['rows'][k]; assert len(old)==len(new)==64
 fields=('ts','game','portal','units','placement','energy','err')
 assert all(all(x[i]==y[i] for i in fields) for x,y in zip(old,new))
 sep=[]
 for rows in (old,new):
  obs={'captionFrames':0,'captionOverPill':0,'guideOverPill':dict.fromkeys(sorted(guide),0),'captionOverGuide':0}
  for rr in rows:
   assert len(rr['placement'])==15
   if not rr['rec']:continue
   names={q[0] for q in rr['labels']}
   assert {'TOPRAK ÇIKIŞI','ÖN SINIR',*guide}<=names,names
   obs['captionFrames']+=1
   guides={n:box(x,y) for n,x,y,*rest in rr['labels'] if n in guide}
   for high in rr['rec']:
    assert high['q'] and high['q']['r']
    cap=high['q']['r']; pills=high['p']
    obs['captionOverPill']+=int(any(intersects(cap,p) for p in pills))
    obs['captionOverGuide']+=int(any(intersects(cap,p) for p in guides.values()))
    for n, gg in guides.items():obs['guideOverPill'][n]+=int(any(intersects(gg,p) for p in pills))
  sep.append(obs)
 assert all(x['captionFrames']==41 for x in sep)
 assert [x['captionOverPill'] for x in sep]==[41,0]
 assert all(x['captionOverGuide']==0 for x in sep)
 res['rows'][k]=dict(steps=len(old),exact_equal_fields=fields,stock=sep[0],candidate=sep[1])
out.mkdir(exist_ok=True)
(out/'RESULT.json').write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
g=Image.new('RGB',(1000,304),'#1e2633'); dr=ImageDraw.Draw(g)
for row,w in enumerate((740,800)):
 for col,p in enumerate((a,b)):
  img=Image.open(p/f'{w}-True-True-both.png').convert('RGB')
  assert img.size==(w,360)
  img=img.crop((0,0,w,215));img.thumbnail((500,130))
  dr.text((col*500+4,row*152+3),f'{w}x360 | '+('V320 STOCK' if col==0 else 'QA FOUR-WAY'),fill='white')
  g.paste(img,(500*col,152*row+20))
g.save(out/'KARE-KIYAS.webp',quality=84)
print(json.dumps(res,ensure_ascii=False))
