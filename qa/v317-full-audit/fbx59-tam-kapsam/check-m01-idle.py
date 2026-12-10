from pathlib import Path
from PIL import Image,ImageDraw
import json,math,sys
a,b,out=map(Path,sys.argv[1:])
x,y=[json.loads((p/'checks.json').read_text()) for p in (a,b)]
keys={(w,t,l) for w in (740,800) for t in ('ally','enemy') for l in range(3)}
assert len(x['runs'])==len(y['runs'])==12 and x['atlas']==y['atlas']
for r,s in zip(x['runs'],y['runs'],strict=True):
    w,t,l=r['width'],r['team'],r['lane']; assert (w,t,l)==(s['width'],s['team'],s['lane'])
    keys.remove((w,t,l))
    n=0; moving=[]
    assert len(r['rows'])==len(s['rows'])==110
    for j,k in zip(r['rows'],s['rows'],strict=True):
        assert {a:v for a,v in j.items() if a not in ('idle','ch','hd')}=={a:v for a,v in k.items() if a not in ('idle','ch','hd')}
        assert not j['idle'] and not k['fbx']
        if k['idle']:
            assert k['m01']=='af37_kilicli_asker' and j['feet'] and k['feet']
            assert all(math.isfinite(k[a]) for a in ('ch','hd'))
            n+=abs(j['hd']-k['hd'])>1e-6 and abs(j['ch']-k['ch'])>1e-6
            moving.append(k['hd'])
        else:
            assert k['hd']==j['hd'] and k['ch']==j['ch']
    assert n>=40 and max(moving)-min(moving)>.003,(w,t,l,n)
    if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
        for i in (7,15,23,31):
            f=f'{w}-{t}-lane{l}-{i:03}-flow.webp'
            o,p=[Image.open(d/f).convert('RGB') for d in (a,b)]
            c=Image.new('RGB',(o.width,2*o.height+42),(20,25,32));d=ImageDraw.Draw(c)
            d.text((8,3),'STOK BEKLEME',fill='white');d.text((8,o.height+24),'FBX BEKLEME ADAYI',fill='white')
            c.paste(o,(0,21));c.paste(p,(0,o.height+42));c.save(out/f,quality=86)
    print(w,t,l,n)
assert not keys
print('12/12 stationary M01; matching feet, gameplay and stats; differing FBX chest/head angles')
