import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(sys.argv[1])
summary=[]
imgs={}
for low in (0,1):
 a,b=(json.loads((D/f'{k}{low}/matrix.json').read_text()) for k in ('stock','fin'))
 assert len(a)==len(b)==18
 for x,y in zip(a,b):
    assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
    assert len(x['trace'])==len(y['trace'])
    for orig,new in zip(x['trace'],y['trace']):
        assert {k:v for k,v in orig.items() if k not in ('paint','angles')}=={k:v for k,v in new.items() if k not in ('paint','angles')}
    old=x['trace'][-1]; cand=y['trace'][-1];hp0=x['pre']['hp']; expected=x['mode'] in ('reflect','all')
    fs=[i for i,f in enumerate(y['trace']) if f['paint']]
    assert bool(fs)==expected and not any(f['paint'] for f in x['trace'])
    if fs:
        assert fs[0]==next(i for i,f in enumerate(y['trace']) if f['attempts'] and f['attempts'][0][2]>0)
        assert all(0<v<=1 for f in y['trace'] for v in f['angles'])
        if x['mode']=='reflect' and not low: imgs[x['team']]=(x,fs)
    shieldHP=[hp0[i]-old['portals'][i] for i in range(2)]
    assert old['decoy']==500
    summary.append({'profile':'low' if low else 'normal','team':x['team'],'mode':x['mode'],'laneCast':x['lane'],'laneAttacker':x['pre']['al'],
      'viewport':[x['width'],360],'steps':len(x['trace']),'siege':old['stamps'],'actualReturns':old['attempts'],
      'attackerHP':old['hp'],'shieldHP':shieldHP,'attackerAbsorb':old['absorb'],'activeFrames':len(fs),
      'maxPaintPerFrame':max(z['paint'] for z in y['trace'])})
(D/'COMPARE.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print('paired',len(summary),'steps',sum(s['steps'] for s in summary))
for r in summary[:18]: print(r['team'],r['mode'],r['attackerHP'],r['shieldHP'],r['activeFrames'])
font=ImageFont.truetype('DejaVuSans.ttf',18)
def crop(f,team,lane):
 im=Image.open(f).convert('RGB');w,h=im.size
 cx=0 if team=='ally' else .67
 cy=[.055,.18,.31][lane]
 return im.crop((int(cx*w),int(cy*h),int((cx+.33)*w),int((cy+.34)*h))).resize((348,198),Image.Resampling.LANCZOS)
def pair(team,r,i):
 tile=Image.new('RGB',(720,244),'#161c27');d=ImageDraw.Draw(tile)
 for j,(dname,title) in enumerate((('stock0','Önce'),('fin0','Sonra'))):
  f=D/dname/(team+'-reflect')/f'{i:03}.jpg'
  tile.paste(crop(f,team,r['lane']),(7+j*359,24));d.text((7+j*359,2),title,fill='#fff4d1',font=font)
 d.text((7,224),'Dost portalı' if team=='ally' else 'Rakip portalı',fill='#d6e7f8',font=font)
 return tile
R=D/'movie';R.mkdir(exist_ok=True)
board=Image.new('RGB',(720,488),'#161c27')
for j,(team,(r,frames)) in enumerate(imgs.items()):
 i=frames[0]+3
 board.paste(pair(team,r,i),(0,j*244))
 for h,i in enumerate(range(frames[0]-4,frames[0]+14)):
    pair(team,r,i).save(R/f'{j*18+h:03}.jpg',quality=90)
board.save(D/'PROOF.webp',quality=83)
