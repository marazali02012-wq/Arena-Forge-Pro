#!/usr/bin/env python3
import json
from pathlib import Path
from PIL import Image,ImageDraw
rows=[]
for label,folder,w in [('baseline','baseline',740),('candidate','candidate',740),('candidate-return','return-candidate',800)]:
 d=json.loads(Path(f'{folder}/{w}.json').read_text())
 timing=[t for t in d['draw'] if d['steadyStart']<=t<=d['end']]
 gaps=[b-a for a,b in zip(timing,timing[1:])]
 rows.append({'label':label,'width':w,'hash':json.loads(Path(f'{folder}/source.json').read_text())['sha256'],'menu_sweeps_in_battle':sum(v['battle'] for v in d['artRuns']),'drags':d['drags'],'peak_units':d['peak_units'],'draw_gaps_over_50':sum(t>50 for t in gaps),'max_draw_gap_ms':round(max(gaps),2)})
 assert d['peak_units']>0 and d['drags']>0
 assert (rows[-1]['menu_sweeps_in_battle']>0) == (label=='baseline')
ret=json.loads(Path('return-candidate/800-return.json').read_text())
assert ret and all(not r['battle'] for r in ret)
fig=Image.new('RGB',(760,420),'#172432');d=ImageDraw.Draw(fig)
for i,(label,path) in enumerate([('740 - Eski aday, savas','baseline/740.png'),('740 - Yeni aday, savas','candidate/740.png'),('800 - Yeni aday, savas','return-candidate/800.png'),('800 - Yeni aday, menuye donus','return-candidate/800-return.png')]):
 x=(i%2)*380;y=(i//2)*210
 im=Image.open(path);im.thumbnail((375,185));fig.paste(im,(x,y+20));d.text((x+5,y+4),label,fill='white')
fig.save('B07-MENU-KONTROL.webp',quality=80)
print(json.dumps({'rows':rows,'menu_after_battle':ret},indent=2))
