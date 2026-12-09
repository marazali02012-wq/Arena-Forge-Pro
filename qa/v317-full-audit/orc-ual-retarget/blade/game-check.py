from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys
t=Path(sys.argv[1]);d=t/'arena'/'qa'/'arena'; ref=Path(sys.argv[2])
r=[];a=Image.new('RGB',(720,520),'#182433');draw=ImageDraw.Draw(a);font=ImageFont.truetype('DejaVuSans.ttf',15)
for j,team in enumerate(('ally','enemy')):
 assert (t/f'arena-{team}.status').read_text().strip()=='0'
 for i,w in enumerate((740,800)):
  x=json.loads((d/team/f'trace-{w}.json').read_text());before=x['before'];after=x['after']
  assert len(before)==len(after)==238
  assert all(a['a']==b['a'] and a['e']==b['e'] and a['err']==b['err']==[0,0] for a,b in zip(before,after))
  if team=='ally':
   prior=json.loads((ref/team/f'trace-{w}.json').read_text())
   assert prior['before']==before
   from collections import Counter
   delta=Counter()
   for old,new in zip(prior['after'],after):
    assert all(old[k]==new[k] for k in old if k!='pose')
    if old['pose']!=new['pose']:
     assert old['pose'][:4]==new['pose'][:4] and old['pose'][5:]==new['pose'][5:]
     delta[round(new['pose'][4]-old['pose'][4],8)]+=1
   assert set(delta)<= {2.0},delta
   print('historical draw-y difference',w,dict(delta))
  hit=[k for k in range(1,238) if after[k]['impact']!=after[k-1]['impact']]
  assert hit==[217] and after[217]['pose'][:2]==['strike',4] and after[216]['e'][1]-after[217]['e'][1]==19
  assert after[217]['fx']==after[-1]['impact']==1
  r.append(dict(team=team,width=w,steps=238,hit_frame=217,strike_cell=4,damage=19,trace_same=True, prior_archive_mechanics_equal=team=='ally'))
  im=Image.open(d/team/f'{w}-1-217.png').convert('RGB');xx,yy=map(round,after[217]['pose'][3:5]);left=i*360+7;top=j*258+6
  crop=im.crop((xx-84,yy-87,xx+84,yy+25)).resize((336,224),Image.Resampling.NEAREST)
  a.paste(crop,(left,top+22));draw.text((left,top),f'{w}×360 · {"Dost" if team=="ally" else "Rakip"} · gerçek isabet',font=font,fill='#fff')
(t/'saha-sonuc.json').write_text(json.dumps(r,indent=2)+'\n')
a.save(t/'KILIC-SAHA.webp',quality=87)
print('PASS',len(r))
