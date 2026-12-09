from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

p = Path('fixed/proof-fixed')
m = json.loads((p/'result.json').read_text())
db = json.loads(Path('fixed/sql-result.json').read_text())
assert m['sha256'] == '39812a75e3e29872d3347bebea28284954babbf9a4c046c988e06e6e165c5895'
assert not m['errors'] and 205 <= m['real_seconds'] <= 235
end=m['result']; before=m['start']; anchor=db['params']['p_match_id']; rows=db['ledger']
assert len(before)==len(end)==len(rows)==2
assert all(x['room']==anchor and x['seat']==b['seat'] and x['consensus']=='draw'
           and x['settled']==1 and x['trophies']==100 and x['wins']==x['losses']==0
           for x,b in zip(end,before))
assert db['count']==1 and db['params']['p_draw'] is True
assert db['data']['ok'] and db['data']['applied'] and db['data']['draw']
assert len({r['user_id'] for r in rows})==2
assert all(r['match_id']==anchor and r['outcome']=='draw'
           and r['delta']==0 and r['trophies_before']==r['trophies_after']==100
           for r in rows)
assert {s['user_id'] for s in db['profiles']}=={r['user_id'] for r in rows}
assert all(s['trophies']==100 for s in db['profiles'])
assert all((int(t[2]),int(t[3]))==(39819,39819) for t in m['clocks'])
extra = [t for t in m['clocks'] if t[1].startswith('UZ ')]
assert extra and all(t[4].startswith('UZ ') for t in extra)
for x in before+end: x['room']='local-test-room'
for r in rows: r['match_id']='local-test-room'
db['params']['p_match_id']='local-test-room'
Path('SONUC.json').write_text(json.dumps({'match':m,'postgres':db},indent=2,ensure_ascii=False)+'\n')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
canvas=Image.new('RGB',(1030,520),'#142030')
draw=ImageDraw.Draw(canvas)
for col,(letter,width) in enumerate((('A',740),('B',800))):
    for row,(name,description) in enumerate((('UZ-00-29','Uzatma'),('NORMAL-RESULT','Beraberlik'))):
        fp=p/f'{letter}-{name}.png'
        if not fp.exists() and row==0: fp=p/f'{letter}-UZ-00-10.png'
        im=Image.open(fp).convert('RGB')
        assert im.size==(width,360)
        im.thumbnail((499,223),Image.Resampling.LANCZOS)
        left=6+col*515; top=6+row*256
        draw.text((left,top),f'{width}×360 · {description}',font=font,fill='#ffda91')
        canvas.paste(im,(left,top+28))
canvas.save('BERABERLIK.webp', quality=78, method=6)
print('PASS: shared overtime, equal portals, one settlement, 2 zero-delta receipts, 4 real screens')
