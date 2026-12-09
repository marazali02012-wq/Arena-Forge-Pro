from PIL import Image,ImageDraw
from pathlib import Path
import json,re,sys
src=Path(sys.argv[1]);s=src.read_text()
g=json.loads(re.search(r'(?m)^ const geometry=(\{[^\n]+\});',s).group(1))
widths=(740,800)
rows=[]
for w in widths:
 d=json.loads(Path(f'clear-{w}/RESULT.json').read_text())
 assert Path(f'clear-{w}.exit').read_text().strip()=='0'
 assert d['sha']=='12507864a9495000efebb4b96c3924af2e36dc51fd62e0639a4dafb5f13927fc'
 assert len(d['rows'])==59 and sum(bool(o['visible']) for o in d['rows'])==59 and not d['errors']
 rows.append(d)
assert [(z['m'],z['key']) for z in rows[0]['rows']]==[(z['m'],z['key']) for z in rows[1]['rows']]
keys=(4,7,23,24,26,27,29,30,31,38,58,59,2,18,16,17)
o=Image.new('RGB',(640,2*105*((len(keys)+3)//4)),(19,21,29));draw=ImageDraw.Draw(o)
for j,d in enumerate(rows):
 for i,m in enumerate(keys):
  z=d['rows'][m-1];x,y=round(z['x']),round(z['y']);p=(i%4*160,j*420+i//4*105)
  im=Image.open(f"clear-{d['width']}/group-{(m-1)//6}.png")
  o.paste(im.crop((x-72,y-80,x+72,y+8)),(p[0]+8,p[1]))
  k=g.get(z['key'])
  srcLabel=f" / atlas {k['cell']}" if k else ''
  draw.text((p[0]+8,p[1]+90),f"{d['width']} M{m:02} {z['px']:.0f}px"+srcLabel,fill='white')
o.save('ORNEKLER.webp',quality=60)
results=[]
for a,b in zip(rows[0]['rows'],rows[1]['rows']):
 x=g.get(a['key'],{})
 results.append({'m':a['m'],'id':a['key'],'nominal_css_px':[round(a['px'],2),round(b['px'],2)],
  'visible':[a['visible'],b['visible']],'atlas_cell':x.get('cell'),'atlas_height_metadata':x.get('height')})
Path('SONUC.json').write_text(json.dumps({'sha':rows[0]['sha'],'screens':[740,800],'inspection':'rendered still pose, one arena, not animation or phone','cards':results},ensure_ascii=False,indent=1)+'\n')
