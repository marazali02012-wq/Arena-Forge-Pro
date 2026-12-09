from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

p = Path('proof-fixed')
match = json.loads((p / 'result.json').read_text())
db = json.loads(Path('sql-result.json').read_text())
rows = db['ledger']
a = db['params']
assert len(rows) == 2 and db['count'] == 1 and db['data']['ok'] and db['data']['applied']
assert a['p_draw'] is False
assert {r['match_id'] for r in rows} == {a['p_match_id']}
assert {s['room'] for s in match['result']} == {a['p_match_id']}
assert {(r['outcome'],r['delta'],r['trophies_before'],r['trophies_after']) for r in rows} == {
    ('win',25,100,125),('loss',-20,100,80)}
assert {r['user_id']:r['trophies_after'] for r in rows} == {r['user_id']:r['trophies'] for r in db['profiles']}
assert len(match['result']) == 2 and all(not s['conceded'] and 'trophy_update' in s['net'] for s in match['result'])
assert {s['consensus']:s['trophies'] for s in match['result']} == {r['outcome']:r['trophies_after'] for r in rows}
assert not match['errors'] and match['initialPortalDamage'] == 1111
assert len(match['start']) == len(match['rejoined']) == 2
assert all(
    now['room'] == before['room'] and now['seat'] == before['seat']
    and not now['resultApplied'] and now['settled'] == 0 and now['trophies'] == 100
    for now,before in zip(match['rejoined'],match['start'])
)
assert all(now['settled'] == 1 for now in match['result'])

for s in match['start'] + match['rejoined'] + match['result']: s['room']='local-test-room'
for r in rows: r['match_id']='local-test-room'
a['p_match_id']='local-test-room'
Path('SONUC.json').write_text(json.dumps({'match':match,'postgres':db},indent=2,ensure_ascii=False)+'\n')
out=Image.new('RGB',(815,410),'#181b26')
out.paste(Image.open(p/'A-NORMAL-RESULT.png').convert('RGB').resize((390,190),Image.Resampling.LANCZOS),(12,42))
out.paste(Image.open(p/'B-NORMAL-RESULT.png').convert('RGB').resize((390,176),Image.Resampling.LANCZOS),(413,42))
draw=ImageDraw.Draw(out)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
for x,s,res in zip((12,413),('740×360','800×360'),match['result']):
    draw.text((x,11),f"{s} · {'Zafer' if res['consensus']=='win' else 'Mağlubiyet'}",font=font,fill='#ffda91')
draw.text((12,257),'Yerel PostgreSQL · Tek kupa işlemi · İki kayıt',font=font,fill='#ffda91')
for i,r in enumerate(sorted(rows,key=lambda r:r['outcome'],reverse=True)):
    draw.text((12,296+i*34),f"{'Kazanan' if r['outcome']=='win' else 'Kaybeden'}: {r['trophies_before']} → {r['trophies_after']} kupa ({r['delta']:+})",font=font,fill='white')
out.crop((0,0,815,375)).save('MAC-KUPA.webp',quality=80,method=6)
