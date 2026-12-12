#!/usr/bin/env python3
"""Safe regression projection + exact pixel validation (private images remain external)."""
from pathlib import Path
from hashlib import sha256
import json
import sys
from PIL import Image,ImageChops
from compose import M

run=Path(sys.argv[1])
def read(p):
    return json.loads((run/p/'result.json').read_text())
echo=read('echo')
assert echo['candidate_sha256']==M and echo['pass'] and not echo['errors']
assert echo['before_continue']['allyHP']==echo['after_continue']['allyHP']
assert echo['before_continue']['units']==echo['after_continue']['units']
echo['zero_pixel_difference']={}
for w in (740,800):
    def image(kind):return Image.open(run/'echo'/f'{w}-{kind}.png').convert('RGB')
    base=image('stock-modern')
    echo['zero_pixel_difference'][w]={
        k:ImageChops.difference(base,image(k)).getbbox() is None
        for k in ('candidate-modern','candidate-no-inset')
    }
    assert all(echo['zero_pixel_difference'][w].values())

sessions=[]
for w in (740,800):
    a=read(f'sefer-{w}')
    assert a['sha256']==M and a['status']=='GREEN' and not a['errors']
    p=[a['before'],a['loss']['state'],a['retryStart'],a['win']['state'],*a['reopened']]
    row={'width':w,'credits':[x['credits'] for x in p],'progress':[x['progress'] for x in p],
         'trophies':[x['cups'] for x in p],'stage':[x['story']['level'] for x in p],
         'reward':a['dimensions'],'natural_results':[a['loss']['result']['v'],a['win']['result']['v']],
         'natural_elapsed':[a['loss']['result']['sec'],a['win']['result']['sec']],
         'first_result_cards':a['loss']['result']['stats']['deployed'],
         'first_result_spells':a['loss']['result']['stats']['spells'],
         'hero_shards':[x['book']['shards'] for x in p],'storybook_items':[len(x['book']['items']) for x in p],
         'ledger_outcomes':[{k:x['ledger'][k] for k in ('wins','losses')} for x in p],
         'chest_delta':a.get('chest_delta'),'page_errors':len(a['errors'])}
    assert row['reward']['retry_win_actual']==row['reward']['retry_win_shown']==[282,100,120]
    assert row['credits']==[250,290,290,572,572,572]
    assert row['first_result_cards']==1 and row['first_result_spells']==0
    row['private_frame_sha256']={k:sha256((run/f'sefer-{w}'/f'{k}.png').read_bytes()).hexdigest()
         for k in ('loss','retry','win')}
    sessions.append(row)
print(json.dumps({'combined_sha256':M,'echo':echo,'sefer':sessions},indent=2,ensure_ascii=False))
