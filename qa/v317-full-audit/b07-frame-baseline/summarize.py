#!/usr/bin/env python3
import json,math,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(sys.argv[1]); result=json.loads((p/'source.json').read_text())
def timing(trace,lo,hi):
 f=[a for a in trace if lo<=a<=hi]
 if len(f)<2:return {'count':len(f)}
 d=sorted(b-a for a,b in zip(f,f[1:]))
 return {'count':len(f),'per_second':round(1000*(len(f)-1)/(f[-1]-f[0]),2),'p95_ms':round(d[math.ceil(len(d)*.95)-1],2),'max_ms':round(d[-1],2),'over_50ms':sum(x>50 for x in d)}
fig=Image.new('RGB',(790,235),'#17232b')
draw=ImageDraw.Draw(fig)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
rows=[]
for i,w in enumerate((740,800)):
 d=json.loads((p/f'{w}.json').read_text())
 c,a,s,e=(d[k] for k in ('click','art','steadyStart','end'))
 assert e-s>=19000 and c<=a<s and d['peak_units']>0
 long={n:[{'start_relative_click_ms':round(ts-c,2),'duration_ms':round(dt,2)} for ts,dt in d['long'] if l<=ts<r] for n,l,r in [('before_click',0,c),('first_2s',c,s),('steady_20s',s,e)]}
 rows.append({'width':w,'loading':d['links'],'click_to_art_ms':round(a-c,2),'click_to_first_draw_ms':round(d['draw'][0]-c,2),'steady_ms':round(e-s,2),'drags':d['drags'],'peak_units':d['peak_units'],'startup_raf':timing(d['raf'],c,s),'startup_draw':timing(d['draw'],c,s),'steady_raf':timing(d['raf'],s,e),'steady_draw':timing(d['draw'],s,e),'long_tasks':long})
 x=i*395
 f=Image.open(p/f'{w}.png');f.thumbnail((390,195));fig.paste(f,(x,34))
 draw.text((x+4,5),f"{w} px · Yerel Chromium · {d['peak_units']} tepe birim",font=font,fill='white')
result['rows']=rows
fig.save('20SN-SAVAS.webp',quality=78)
print(json.dumps(result,indent=2))
