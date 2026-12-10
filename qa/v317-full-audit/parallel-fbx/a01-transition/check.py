"""Read-only QA of baked sprite silhouette transition. Requires Pillow."""
from hashlib import sha256
from io import BytesIO
import base64, json, re
from pathlib import Path
import sys
from zipfile import ZipFile
from PIL import Image

trace, v2, pack, walkfile = map(Path, sys.argv[1:5])
digest=lambda data: sha256(data).hexdigest()
j=json.loads(trace.read_bytes())
html=v2.read_bytes()
assert digest(html)==j['sha']=='c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e'
def boxes(data, cols, rows):
    im=Image.open(BytesIO(data)).convert('RGBA')
    assert im.size==(240*cols,240*rows)
    alpha=im.getchannel('A').point(lambda n: 255 if n>=128 else 0)
    return [alpha.crop((x,y,x+240,y+240)).getbbox() for y in range(0,im.height,240) for x in range(0,im.width,240)]
with ZipFile(pack) as z:
    attacks=z.read('attack.webp')
    atlas={'attack':boxes(attacks,4,2),'idle':boxes(z.read('idle.webp'),4,2),
           'walk':boxes(walkfile.read_bytes(),8,4)}
for state, payload in [("walk",walkfile.read_bytes()),("attack",attacks)]:
    uri=rb'"afn_gece_yirticisi/'+state.encode()+rb'":"data:image/webp;base64,([A-Za-z0-9+/=]+)"'
    found=re.findall(uri,html)
    assert len(found)==1 and base64.b64decode(found[0])==payload
assert {b[1] for b in atlas['walk']}=={68}
assert {b[3] for b in atlas['walk']}=={182}
cases=[]
for r in j['runs']:
    if r['scenario']!='advance':
        continue
    for i,(old,new) in enumerate(zip(r['steps'],r['steps'][1:])):
        if not old['frames'] or not new['frames']:
            continue
        a,b=old['frames'][0],new['frames'][0]
        if (a['state'],b['state'])!=('walk','attack'):
            continue
        assert (a['nativeW'],b['nativeW'],b['frame'])==(1920,960,0)
        assert all(a[k]==b[k] for k in ('x','y','px','scale','feet','facing','team','groundY'))
        assert old['hp']==new['hp'] and old['portal']==new['portal']
        css=b['px']/41*80/240
        cases.append({'case':r['key'],'ticks':[i,i+1],'size_css':b['px'],
                      'top_rise_css':round((68-atlas['attack'][0][1])*css,5),
                      'exclusive_bottom_delta_css':round((atlas['attack'][0][3]-182)*css,5),
                      'best_other_attack_top_gap_css':round((68-max(x[1] for x in atlas['attack']))*css,5)})
        break
assert {(c['case'].split('-')[0],c['case'].split('-')[1]) for c in cases}=={(a,b) for a in ('740','800') for b in ('ally','enemy')}
print(json.dumps({'sha':j['sha'],'attack_sha':digest(attacks),'walk_sha':digest(walkfile.read_bytes()),'boxes':atlas,'cases':cases,
 'limitations':'alpha>=128 silhouette boundary, not isolated head-bone tracking; center lane, local Chromium renderer trace, not physical'},indent=2))
