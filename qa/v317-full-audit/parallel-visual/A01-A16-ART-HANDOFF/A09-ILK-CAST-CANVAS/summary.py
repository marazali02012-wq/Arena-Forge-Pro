from pathlib import Path
from collections import defaultdict
from PIL import Image,ImageDraw,ImageFont
from zipfile import ZipFile,ZIP_DEFLATED
import json
E=Path('evidence'); trace=json.loads((E/'trace.json').read_text()); assert len(trace['runs'])==48; stat={}
for r in trace['runs']:
 a=r['steps']; hp=[(i,x['hp']) for i,x in enumerate(a) if i and x['hp']!=a[i-1]['hp']]
 rr=[(i,x['ropes'][0]) for i,x in enumerate(a) if x['ropes']]; sc=r['scenario'];assert r['dims'][4]=='2d' and not any(x['err'] for x in a)
 if sc=='walk':assert {f['frame'] for x in a for f in x['frames'] if f['state']=='walk'}==set(range(6)),r['key']
 if sc=='normal':assert hp==[(24,[3000,2979])]
 if sc=='hurt':assert hp==[(12,[2978,3000])]
 if sc=='special':assert not hp and rr[0][0]==70 and rr[0][1]['kind']=='cast' and rr[-1][0]==107 and a[90]['ropes'][0]['kind']=='pull' and round(abs(a[-1]['xs'][1]-a[0]['xs'][1]),3)==.063
 stat[r['key']]=dict(hp=hp,ropeFirst=rr[0] if rr else None,ropeLast=rr[-1] if rr else None,pullStart=a[90]['ropes'][0] if sc=='special' else None,frameSets={st:sorted({f['frame'] for x in a for f in x['frames'] if f['state']==st}) for st in ('walk','attack','hurt','idle')})
print('ticks',sum(len(r['steps']) for r in trace['runs']))
Path('SONUC.json').write_text(json.dumps(stat,indent=2)+'\n')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
for w,k in [(740,'ally'),(800,'enemy')]:
 poses=[('special',45,'son adim'),('special',48,'hazirlik'),('special',69,'kafatasli odak hazir'),('special',72,'atin baslangici'),('special',90,'gercek cekme'),('special',99,'ip hareketli / isaret eski yerde'),('special',117,'ip bitti / isaret eski yerde'),('hurt',12,'gercek hasar tepkisi')]
 im=Image.new('RGB',(760,132*4),'#172330');d=ImageDraw.Draw(im)
 for i,(st,t,m) in enumerate(poses):
  x=i%2*380;y=i//2*132; f=E/f'{w}-{k}-L1-{st}-t{t:03d}.webp';d.text((x+4,y+3),f'{w} {k} t{t:03d} | '+m,fill='white',font=font);im.paste(Image.open(f).resize((368,106)),(x+4,y+21))
 im.save(f'A09-STOK-{w}-{k}-KIRIK-IP.webp',quality=93)
P=Path('A09-ilk-cast-oyun-ici-qa.zip')
with ZipFile(P,'w',compression=ZIP_DEFLATED) as z:
 for f in ['fixture.js','run.py','alpha.py','summary.py','ALFA.json','SONUC.json','evidence/trace.json',*[str(x) for x in Path('.').glob('A09-STOK-*.webp')]]:z.write(f,f)
with ZipFile(P) as z:assert z.testzip() is None
