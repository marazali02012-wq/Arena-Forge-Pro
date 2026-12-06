from PIL import Image
from pathlib import Path
import sys,json
roots=[Path(k) for k in sys.argv[1:]]
bounds={'740-0-ally-full':(740,(301,72,368,108)),'800-1-enemy-full':(800,(422,141,489,182))}
for case,(w,box) in bounds.items():
 for a in roots:
  s=[]
  for n in range(14,36):
   p=a/case/f'{n:04}.jpg'
   if not p.exists():break
   im=Image.open(p).convert('RGB').resize((w,360)).crop(box)
   s.append(sum(r>160 and (g-b)>35 and b<149 and r>g*1.12 for r,g,b in im.getdata()))
  if s:
   pe=max(s);t=14+s.index(pe)
   print(case,a.name,'peak',pe,'frame',t,'hit area',s[19-14:25-14])
