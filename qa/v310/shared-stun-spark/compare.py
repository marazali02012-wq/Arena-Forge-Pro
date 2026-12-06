import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(sys.argv[1])
proof=[]
movies={}
for low in (0,1):
 a,b=[json.loads((p/f'{k}{low}/matrix.json').read_text()) for k in ('stock','fin')]
 assert len(a)==len(b)==16
 for x,y in zip(a,b):
    assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
    assert len(x['trace'])==len(y['trace'])==95
    for orig,new in zip(x['trace'],y['trace']):
        assert {k:v for k,v in orig.items() if k not in ('plain','faces')}=={k:v for k,v in new.items() if k not in ('plain','faces')}
    f=[i for i,q in enumerate(x['trace']) if q['active']]
    if low==0 and (x['mode'] in ('bolt','freeze') or (x['mode']=='late' and x['team']=='ally')):
        movies[(x['team'],x['mode'])]=(x,next(i for i,v in enumerate(y['trace']) if v['faces']) if x['mode']=='late' else f[0])
    proof.append({k:x[k] for k in ('team','lane','width','mode')}|{
     'renderer':'low' if low else 'normal','frames':len(x['trace']),
     'stunActive':len(f),'freezeActive':sum(t['freeze']>0 for t in x['trace']),
     'authoredStars':sum(t['stars']>0 for t in x['trace']),
     'originalDotFrames':sum(t['plain']>0 for t in x['trace']),
     'newSparkFrames':sum(t['faces']>0 for t in y['trace']),
     'endTarget':next((v for v in x['trace'][-1]['targets'] if v[0]==2),None)})
(p/'COMPARE.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n')
print('paired',len(proof),'steps',sum(x['frames'] for x in proof))
for x in proof[:16]: print(x['team'],x['mode'],x['stunActive'],x['freezeActive'],x['authoredStars'],x['newSparkFrames'])
M=p/'movie';M.mkdir(exist_ok=True)
font=ImageFont.truetype('DejaVuSans.ttf',18)
def crop(f,lane):
 im=Image.open(f).convert('RGB');w,h=im.size
 y=[.09,.20,.33][lane]
 return im.crop((int(.31*w),int(y*h),int(.70*w),int((y+.34)*h))).resize((348,198),Image.Resampling.LANCZOS)
def pair(r,i):
 team,mode=r['team'],r['mode']
 tile=Image.new('RGB',(720,244),'#161c27');d=ImageDraw.Draw(tile)
 for j,(dname,title) in enumerate((('stock0','Önce'),('fin0','Sonra'))):
  f=p/dname/(team+'-'+mode)/f'{i:03}.jpg'
  tile.paste(crop(f,r['lane']),(7+j*359,24));d.text((7+j*359,2),title,fill='#f8e4bc',font=font)
 d.text((7,224),{'bolt':'Fırtına Tokmağı: saf sersemleme','freeze':'Sonsuz Ayaz: buz kabuğu','late':'Buz çözüldü: Yer Sarsıntısı hâlâ etkili'}[mode]+(' · Dost' if team=='ally' else ' · Rakip'),fill='#d6e7f8',font=font)
 return tile
board=Image.new('RGB',(720,732),'#161c27')
for j,key in enumerate((('ally','bolt'),('enemy','freeze'),('ally','late'))):
 r,i=movies[key];board.paste(pair(r, min(94,(i+2)//2*2)),(0,j*244))
board.save(p/'PROOF.webp',quality=81)
n=0
for key in (('ally','bolt'),('enemy','bolt'),('ally','freeze'),('enemy','freeze'),('ally','late')):
 r,i=movies[key]
 for f in range(max(0,i-6)//2*2,min(96,max(0,i-6)//2*2+30),2):
    pair(r,f).save(M/f'{n:03}.jpg',quality=87);n+=1
