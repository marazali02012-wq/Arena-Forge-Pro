from pathlib import Path
import json,re
from PIL import Image,ImageDraw,ImageFont
p=Path('proof-fixed')
d=json.loads((p/'result.json').read_text())
assert not d['errors'] and d['initialPortalDamage']>0 and d['real_seconds']>=170
assert all(x['reason']=='timeout' and not x['conceded'] and x['settled']==1 for x in d['result'])
assert [x['trophies'] for x in sorted(d['result'],key=lambda x:x['seat'])]==[125,80]
assert all(0<int(r[3])<int(r[2]) and not r[1].startswith('UZ ') and not r[4].startswith('UZ ') for r in d['clocks'])
assert {int(x) for x in re.findall(r'LOCAL_RPC_COUNT=(\d+)',Path('server.log').read_text())}=={1}
for x in d['start']+d['result']:x['room']='local-test-room'
d['localServerRpcCalls']=1
Path('SONUC.json').write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
out=Image.new('RGB',(899,455),'#181b26')
draw=ImageDraw.Draw(out)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
for i,label in enumerate(('A','B')):
    for j,(stage,tag) in enumerate((('00-05','SON 5 SANİYE'),('NORMAL-RESULT','SONUÇ'))):
        x=5+j*448;y=5+i*225
        verdict=d['result'][i]['consensus']
        draw.text((x+4,y+2),f'{label} · {tag}'+(f" · { {'win':'ZAFER','loss':'MAĞLUBİYET'}[verdict]}" if j else ""),font=f,fill='#ffda91')
        im=Image.open(p/f'{label}-{stage}.png').convert('RGB')
        im.thumbnail((440,197))
        out.paste(im,(x+(440-im.width)//2,y+24))
out.save('SURE-KANIT.webp',quality=76,method=6)
