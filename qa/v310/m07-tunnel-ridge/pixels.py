"""Check only scoped real battlefield pixels, not unrelated randomized guest HUD."""
from PIL import Image
from pathlib import Path
import sys,numpy as np,json
a,b=map(Path,sys.argv[1:])
rows=[]
for terrain in ['plain','night']:
 for lane in range(3):
  for team,phase in [('ally','travel'),('ally','impact'),('enemy','travel'),('enemy','impact')]:
   name=f'{terrain}-740-{team}-{lane}-{phase}.png'
   def rgb(p):return np.asarray(Image.open(p/name).convert('RGB'))[66:221,290:630]
   d=(rgb(a)!=rgb(b)).any(2)
   yy,xx=np.where(d)
   if team=='ally' and phase=='travel':
    assert 250<=len(xx)<=2200,name
    assert xx.min()>40 and xx.max()<170 and np.ptp(yy)<40,name
   else:
    assert not len(xx),(name,len(xx))
   rows.append({'frame':name,'changedBattlefieldPixels':len(xx),'bound':[int(xx.min()+290),int(yy.min()+66),int(xx.max()+290),int(yy.max()+66)] if len(xx) else None})
print(json.dumps(rows,indent=2))
