from pathlib import Path
import json
from PIL import Image
hashes={'base':'731240edabe68fce576dc0aec8abe9169eddb5556c50bf1f9f168fbfbbdb6b78',
        'fixed':'31e9fc249211984cd65f575fc7142fd15bf7dd89a899341d8de63255fe215d1c'}
rows=[]
for w in (740,800):
    for tag,sha in hashes.items():
        f=f'{tag}-{w}'
        assert Path(f+'.exit').read_text().strip()=='0'
        a=json.loads(Path(f,'result.json').read_text())
        assert a['sha256']==sha and len(a['rows'])==1
        r=a['rows'][0]
        assert not r['errors'] and r['spawn_seen'] and r['attack_visible']
        assert r['before']['level']==1 and r['after']['level']==2
        assert r['after']['wins']==1 and len(r['after']['history'])==1
        assert len(r['results'])==1 and r['results'][0]['v']=='win'
        result=r['results'][0]
        assert result['resultMode']=='colossus' and result['gain']['cups']==0 and result['gain']['credits']==200
        z=r['boss_obs']; p=z['paint']; first=p[0]
        assert first['ok'] and first['visible']
        assert {'attack','walk'}<={o['kind'] for o in p}
        assert first['x']-min(o['x'] for o in p)>.05
        assert {o['from'] for o in z['normal']}=={'boss','ally'}
        assert all(n['loss']>0 and n['kind']=='boss_slam' for n in z['special']) and z['special']
        notices=[o['text'] for o in z['notices'] if 'YER SARSINTISI' in o['text']]
        assert notices and set(notices)=={('TAŞ KOLOSUS' if tag=='fixed' else 'KADİM DEV')+' · YER SARSINTISI!'}
        rows.append(dict(width=w,variant=tag,sha256=sha,first=first,normal_hits=len(z['normal']),
                         slam_hp=[o['loss'] for o in z['special']],announcements=notices,result=result,level_after=r['after']['level']))
Path('SONUC.json').write_text(json.dumps({'rows':rows},ensure_ascii=False,indent=1)+'\n')
sheet=Image.new('RGB',(700,324))
for i,w in enumerate((740,800)):
    for j,k in enumerate(('special','result')):
        frame=Image.open(f'fixed-{w}/{w}-{k}.png').resize((350,162))
        sheet.paste(frame,(350*i,162*j))
sheet.save('KOLOSUS.webp',quality=67)
