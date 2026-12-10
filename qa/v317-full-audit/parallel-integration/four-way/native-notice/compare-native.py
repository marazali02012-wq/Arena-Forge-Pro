from pathlib import Path
from PIL import Image,ImageDraw
from collections import Counter
import json,zipfile,hashlib
root=Path("stock-notice")
a,b=[json.loads(Path(x,'trace.json').read_text()) for x in ('native-before','native-four')]
assert a['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert b['sha']=='866ca6b6d535eb203047b46f1b79b0dc05895fbb500a4e681e266f16ff51f249'
assert a['rows'].keys()==b['rows'].keys()
out={}
for k,x in a['rows'].items():
 y=b['rows'][k]; fields=('ts','game','portal','units','placement','energy','err','native');assert len(x)==len(y)==64
 assert all(all(z[n]==w[n] for n in fields) for z,w in zip(x,y))
 both=[]
 for seq in (x,y):
  guide={'ÜST','ORTA','ALT'};over=Counter(); cap=0
  for row in seq:
   if not row['rec']:continue
   for l,xx,yy,*rest in row['labels']:
    if l in guide: over[l]+=sum(v['l']<xx+22 and v['r']>xx-22 and v['t']<yy+2 and v['b']>yy-11 for v in row['native'])
   for q in row['rec']:
    it=q['q']['r'];cap+=sum(v['l']<it['r'] and v['r']>it['l'] and v['t']<it['b'] and v['b']>it['t'] for v in row['native'])
  assert set(over)==guide and sum(over.values())==0 and cap==0
  both.append({'drawn':sum(bool(t['rec']) for t in seq),'visible_ordinary_rects':sum(bool(t['native']) for t in seq),'native_panel_and_caption_ticks':sum(bool(t['native']) and bool(t['rec']) for t in seq),'event_pill_shown':sum(any(p['id']=='battleProEvent' for p in t['native']) for t in seq),'first_native_rect':next(t['native'] for t in seq if t['native']),'guide_overlap':dict(over),'caption_overlap':cap})
 out[k]={'matched':len(x),'identical':list(fields),'stock_actual':both[0],'candidate_actual':both[1]}
res={'source':a['sha'],'candidate':b['sha'],'scenario':'Actual showNotice called under native compact CSS; controlled simultaneous Canvas playback, not natural matches', 'rows':out}
(root/'RESULT.json').write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
g=Image.new('RGB',(1000,304),'#1e2633');dr=ImageDraw.Draw(g)
for row,w in enumerate((740,800)):
 for col,d in enumerate(('native-before','native-four')):
  p=Path(d,f'{w}-True-True-both.png'); im=Image.open(p).convert('RGB');assert im.size==(w,360)
  im=im.crop((0,0,w,215));im.thumbnail((500,130));dr.text((500*col+4,152*row+4),f'{w}x360 | '+('V320 STOCK' if col==0 else 'FOUR-WAY QA'),fill='white');g.paste(im,(500*col,152*row+20))
g.save(root/'KIYAS.webp',quality=84)
names=[root/n for n in ['RESULT.json','KIYAS.webp','compare-native.py','probe.py','g12-stress.js']]
for d in ['native-before','native-four']:names.extend([Path(d,f'{w}-True-True-both.png') for w in [740,800]]+[Path(d,'trace.json')])
p=Path('Arena_V320_Yerel_HUD_Notices_QA.zip')
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
 for n in names:z.write(n)
with zipfile.ZipFile(p) as z:assert z.testzip() is None
print(p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest(),hashlib.md5(p.read_bytes()).hexdigest())
