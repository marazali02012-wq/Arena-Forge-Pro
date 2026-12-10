from pathlib import Path
from PIL import Image
import json,sys
a,b,o=map(Path,sys.argv[1:])
a0,b0=[json.loads((p/'checks.json').read_text()) for p in (a,b)]
assert len(a0['runs'])==len(b0['runs'])==12 and a0['atlas']==b0['atlas']
def normal(r):
 return {k:v for k,v in r.items() if k not in ('fh','head','ch','vis')}
for x,y in zip(a0['runs'],b0['runs'],strict=True):
 w,t,l=[x[k] for k in ('width','team','lane')]
 assert (w,t,l)==tuple(y[k] for k in ('width','team','lane'))
 assert x['deadTick']==y['deadTick']
 rr,ss=x['rows'],y['rows'];i=x['deadTick'];hp=[r['unit'][1] for r in rr]
 assert len(rr)==len(ss)==240 and all(normal(j)==normal(k) for j,k in zip(rr,ss))
 assert hp[i-2]>0 and hp[i-1]<=0 and not ss[i-1]['alive']
 assert all(r['alive']==(j<i-1) for j,r in enumerate(ss))
 drops=[j for j in range(1,i-1) if hp[j-1]>hp[j]>0]
 assert drops and any(ss[j]['fh'] for j in drops),(w,t,l,drops)
 assert any(ss[j]['fh'] and abs(ss[j]['head']-rr[j]['head'])>.002 for j in drops)
 assert not any(r['fh'] for r in rr) and not any(r['fh'] for r in ss[:drops[0]]+ss[i-1:])
 g=[r for r in ss if r['graves']]
 assert g and all(len(r['graves'])==1 and r['graves'][0][:2]==[t,l] for r in g)
 assert any(r['painted'] for r in g) and not ss[-1]['graves']
 assert all(p[:2]==[t,l] for r in g for p in r['painted'])
 assert any(r['painted'] for r in ss[i-1:i+9])
 print(w,t,l,'hurt',[(j+1,hp[j-1],hp[j]) for j in drops],'death',i,hp[i-2:i],flush=True)
 if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
  for kind,n in [('hurt',drops[0]+1),('grave',i+7)]:
   f=f'{w}-{t}-lane{l}-{n:03}-{kind}.webp'
   x1,y1=[Image.open(p/f).convert('RGB') for p in (a,b)]
   im=Image.new('RGB',(x1.width,x1.height*2));im.paste(x1,(0,0));im.paste(y1,(0,x1.height));im.save(o/f,quality=87)
print('12/12 actual hits and single real painted grave; 2880 matching mechanics rows')
