from pathlib import Path
import json
from PIL import Image, ImageDraw
base = Path('.')
red = json.loads((base/'proof-red/result.json').read_text())
final = [json.loads((base/f'final-{i}/proof-fixed/result.json').read_text()) for i in range(2)]
assert not red['errors'] and not red['after'][1]['connected']
assert [v['sizes'] for v in final] == [[740,800],[800,740]]
for v in final:
    assert v['sha256'] == '39812a75e3e29872d3347bebea28284954babbf9a4c046c988e06e6e165c5895'
    assert not v['errors'] and v['peerCardReceived']
    assert all(t['sameConnection'] for t in v['dismissed'])
    assert all(t['credits']==250 and t['trophies']==100 and t['settled']==0 for t in v['after'])
Path('SONUC.json').write_text(json.dumps({'before':red,'after':final},indent=2,ensure_ascii=False)+'\n')
canvas=Image.new('RGB',(1040,780),'#142030')
draw=ImageDraw.Draw(canvas)
for row,(folder,suffix,title) in enumerate([
    ('proof-red','WAIT','ONCE: Gereksiz arama ve iptal kontrolleri'),
    ('final-0/proof-fixed','WAIT','SONRA: Yalniz baglanti bildirimi'),
    ('final-0/proof-fixed','SAME-MATCH','SONRA: Donduren oyuncunun karti ayni maca ulasti'),
]):
    draw.text((10,row*260+9),title,fill='white')
    for col,(label,width) in enumerate([('A',740),('B',800)]):
        im=Image.open(Path(folder)/f'{label}-{suffix}.png').convert('RGB')
        assert im.size==(width,360)
        im.thumbnail((504,222),Image.Resampling.LANCZOS)
        canvas.paste(im,(col*520+8,row*260+28))
canvas.save('KANIT.webp',quality=76,method=6)
print('Verified: RED, 2 final passes, 6 real browser frames')
