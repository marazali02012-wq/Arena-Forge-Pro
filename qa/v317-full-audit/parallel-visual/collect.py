"""Export timestamps and sample evidence; missing frames remain missing."""
from pathlib import Path
import csv,json,statistics,sys,hashlib
from PIL import Image,ImageDraw
runs=[Path(x) for x in sys.argv[1:]]
out=[]
for p in runs:
 r=json.loads((p/'trace.json').read_text())
 f=json.loads((p/'frames.json').read_text())
 assert len(f)==r['recordedFrames'] and r['pass'] and len(r['final']['result'])==1
 assert all((p/'frames'/f'{i:05}.jpg').exists() for i,_ in f)
 assert sum(bool(x[1]) for x in f)==len(f)
 dts=sorted((y[1]-x[1],x[0],y[0]) for x,y in zip(f,f[1:]) if y[1]>x[1])
 by_second={}
 def clock(s):
  if isinstance(s,str) and ':' in s:
   m,sec=s.split(':',1)
   if m.isdigit() and sec.isdigit(): return int(m)*60+int(sec)
 for x in r['samples']:
  q=clock(x['timer'])
  if q is not None:by_second.setdefault(q,x)
 engine=r['final']['result'][0]
 need=range(179,clock(r['final']['timer'])-1,-1)
 with (p/'saniye.csv').open('w',newline='') as output:
  writer=csv.writer(output);writer.writerow(('oyun_saati','duvar_saniye','kayit_kare_indeksi','dost_portal','rakip_portal','birim','not'))
  for q in need:
   fmt=f'{q//60:02}:{q%60:02}'
   if (x:=by_second.get(q)):
    writer.writerow([fmt,x['wallSeconds'],x['frame'],*x['hp'],len(x['units']),'telemetri örneği; görsel kabul değil'])
   else:writer.writerow([fmt,'','','','','','telemetri örneği yok; boşluk doldurulmadı'])
 row={k:r[k] for k in ('version','width','height','sha','entrySeconds','recordedFrames')}
 row.update(engine=engine,finalPortalHp=r['final']['hp'],startPortalHp=r['initial']['hp'],
  initialScore=r['initial']['score'],finalScore=r['final']['score'],actualCardDrags=len(r['actions']),
  distinctTimerSamples=len(by_second),missingSeconds=[f'{q//60:02}:{q%60:02}' for q in need if q not in by_second],
  maxObservedUnits=max(len(x['units']) for x in r['samples']),medianPositiveCaptureMs=round(statistics.median(x[0] for x in dts)*1e3,2),
  largestWallGaps=[{'seconds':round(v,3),'afterFrame':i,'beforeFrame':j} for v,i,j in reversed(dts[-3:])],
  countGapsOver100ms=sum(v>.1 for v,_,_ in dts),pageErrors=r.get('errors',[]),captureErrors=r.get('captureErrors',[]))
 out.append(row)
Path('SONUC.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
# Chosen evidence frame indices and in-game clocks were manually checked against the images, not OCR-inferred.
examples=[(Path('v319-740'),1550,'V319 · 02:37 · G09 bölgesi'),
          (Path('v320-740'),1362,'V320 · 02:39 · G09 bölgesi'),
          (Path('v319-740'),None,'V319 · tek sonuç'),
          (Path('v320-740'),None,'V320 · tek sonuç')]
cols=2;tilew=520;tileh=280
im=Image.new('RGB',(cols*tilew,tileh*2),'#142132');d=ImageDraw.Draw(im)
for i,(p,stamp,s) in enumerate(examples):
 x,y=i%2*tilew,i//2*tileh;d.text((x+6,y+5),s,fill='#ffe7b0')
 path=p/'result.png' if stamp is None else p/'frames'/f'{stamp:05}.jpg'
 a=Image.open(path).convert('RGB');a.thumbnail((514,251));im.paste(a,(x+3,y+22))
im.save('KANIT.webp',quality=76)
print(json.dumps(out,ensure_ascii=False))
