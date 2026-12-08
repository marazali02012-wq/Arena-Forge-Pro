from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,re

runs={}
for v in ('stock','fixed'):
    base=Path(f'../h02-draw-{v}')
    out=base/f'proof-{v}'
    d=json.loads((out/'result.json').read_text())
    assert len(d['result'])==2 and all(x['final']==0 and x['consensus']=='draw' for x in d['result'])
    assert all(x['trophies']==100 and x['wins']==0 and x['losses']==0 for x in d['result'])
    count={int(x) for x in re.findall(r'LOCAL_RPC_COUNT=(\d+)',(base/'server.log').read_text())}
    assert count=={1}
    d['localServerRpcCalls']=1
    for row in d['start']+d['result']:row['room']='local-test-room'
    runs[v]=d

Path('SONUC.json').write_text(json.dumps(runs,indent=2,ensure_ascii=False)+'\n')
canvas=Image.new('RGB',(911,458),'#171922')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
draw=ImageDraw.Draw(canvas)
for y,(v,title) in enumerate((('stock','ÖNCE'),('fixed','SONRA'))):
    out=Path(f'../h02-draw-{v}/proof-{v}')
    for x,label in enumerate(('A','B')):
        at=(x*452+5,y*225+6)
        seat=runs[v]['start'][x]['seat']
        draw.text((at[0],at[1]),f'{title} · Koltuk {seat} · {740 if label=="A" else 800}×360',font=font,fill='#ffda91')
        source=out/f'{label}-UZ-00-29.png'
        im=Image.open(source).convert('RGB')
        im.thumbnail((445,199))
        canvas.paste(im,(at[0],at[1]+20))
canvas.save('UZATMA.webp',quality=76,method=6)
