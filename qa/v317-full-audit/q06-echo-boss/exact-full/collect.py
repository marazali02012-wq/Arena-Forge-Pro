from pathlib import Path
import json
from PIL import Image
p=Path(__file__).parent
sha='824c48ecd167d017512ef5b58803db7b9d236a42f7ac1e5a08e5b4ca5d54dce5'
out={'sha256':sha,'scenario':'guest with level 20 deck; all four waves were played by dragging cards','rows':[]}
for w in (740,800):
    f=p/str(w)
    exitcode=int((p/f'{w}.exit').read_text())
    a=json.loads((f/'result.json').read_text())
    assert exitcode==0 and a['sha256']==sha and len(a['rows'])==1
    r=a['rows'][0]
    assert not r['errors'] and len(r['results'])==1 and r['results'][0]['mode']=='echo'
    assert r['profile_fixture']=='level20'
    n=r['boss']
    result=r['results'][0]
    if result['v']=='win':
        assert len(r['waves'])==3 and r['after']['stage']==r['before']['stage']+1
        assert r['after']['wins']==r['before']['wins']+1 and r['after']['dust']==r['before']['dust']+2
        assert result['gain']['credits']==38 and result['gain']['cups']==0
        assert n and all(s['card']=='af37_kizil_sovalye' and abs(s['px']-78.624)<.01 for s in n)
        assert max(s['pulse'] for s in n)>0 and min(s['hp'] for s in n)<300
    for v in r['waves']:
        assert v['hp_before']==v['hp_after']
    row={k:v for k,v in r.items() if k not in ('trace','ledger_before','ledger_after','boss')}
    row['boss']={'frames':len(n),'first':n[0] if n else None,'min_hp':min((s['hp'] for s in n),default=None),
           'peak_pulse':max((s['pulse'] for s in n),default=None)}
    out['rows'].append(row)
(p/'SONUC.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)+'\n')
sheet=Image.new('RGB',(700,324),(22,24,32))
for i,w in enumerate((740,800)):
    for j,stage in enumerate(('boss-crowd','result')):
        f=p/str(w)/f'{w}-{stage}.png'
        if f.exists():
            frame=Image.open(f).resize((350,162))
            sheet.paste(frame,(350*i,162*j))
sheet.save(p/'YANKI.webp',quality=62)
