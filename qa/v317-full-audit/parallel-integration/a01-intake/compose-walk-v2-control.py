"""Read-only exact packaged art preflight + isolated candidate recreation. Never installs."""
import base64
import io
import json
import re
import sys
import zipfile
from hashlib import sha256
from pathlib import Path
from PIL import Image

STOCK='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
SEVEN='8980d308e030e182d8d7ef7cdd3a08aac540cdc9cd06c2fd108dfb4c768c0351'
ZIP='38fa9dff7343606a0ece09b83e756c11a5ddc42e4a1fc938c7ef400d60a261e2'
ISOLATED='58bfcee65a629e73d828ad19e85f92cc8721f63cc6ae7d3f4ef071a77fca069c'
JOIN='06fb34214e8a5029ea49b03edecba25033b167719fa2d78a37b4b7810e72efce'
ID=b'afn_gece_yirticisi'
names=('idle','walk','attack','hurt','skill')

def require(ok,why):
    if not ok: raise SystemExit(why)
def sig(b): return sha256(b).hexdigest()
def data(p,h):
    b=p.read_bytes()
    require(sig(b)==h,'SHA mismatch: '+p.name)
    return b
def pass_through(b,pairs):
    x=b
    for a,n in pairs:
        require(x.count(a)==1 and x.count(n)==0,'Unexpected source or repeated destination')
        x=x.replace(a,n,1)
    undo=x
    for a,n in reversed(pairs):
        require(undo.count(n)==1,'Unexpected reverse anchor')
        undo=undo.replace(n,a,1)
    require(undo==b,'Exact reverse mismatch')
    return x

stock,seven,pack,out=map(Path,sys.argv[1:])
s,q,z=data(stock,STOCK),data(seven,SEVEN),data(pack,ZIP)
require(len(z)==4289348,'Archive size mismatch')
with zipfile.ZipFile(io.BytesIO(z)) as arc:
    expected={n+'.webp' for n in names}|{'apply_a01.py','patch_pairs.json','manifest.json','test_draw.cjs','DRAW_RESULT.json','DRAW_TEST.png'}
    require(set(arc.namelist())==expected and len(arc.namelist())==len(expected) and arc.testzip() is None,'Unsafe/invalid archive contents')
    m=json.loads(arc.read('manifest.json'))
    require(m['base_sha256']==STOCK and m['candidate_sha256']==ISOLATED and m['death_unchanged'],'Wrong release metadata')
    rasters={}
    for n in names:
        raw=arc.read(n+'.webp');require(sig(raw)==m['atlases'][n]['atlas_sha256'],'Wrong atlas hash '+n)
        with Image.open(io.BytesIO(raw)) as im:
            require(im.format=='WEBP' and im.size==(960,480) and 'A' in im.getbands(),'Wrong atlas format '+n)
        rasters[ID+b'/'+n.encode()]=base64.b64encode(raw)
    pairs=[tuple(base64.b64decode(v,validate=True) for v in k) for k in json.loads(arc.read('patch_pairs.json'))]
require(len(pairs)==11 and all(len(x)==2 for x in pairs),'Wrong patch shape')
require(all(ID in new for _,new in pairs[:4]) and ID in pairs[4][1], 'Wrong sprite identity')
for a,n in pairs[6:]:
    require(ID in n,'Wrong visual selector')
g0,g1=map(json.loads,pairs[5])
for k in ('cell','cols','height','width','stride','hover','anchor','death'):
    require(g0[k]==g1[k],'Logical geometry/death changed: '+k)
def assetmap(x):
    pat=rb'"((?:afn|af37)_[a-z0-9_]+/(?:idle|walk|attack|hurt|skill|death))":"data:image/webp;base64,([^"]+)"'
    mat=re.findall(pat,x)
    require(len(dict(mat))==len(mat),'Ambiguous sprite keys')
    return dict(mat)
def audit(a,b):
    old,new=assetmap(a),assetmap(b)
    changed={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
    require(changed==rasters.keys() and all(new[k]==v for k,v in rasters.items()),'Outside supplied A01 sprite bytes')
    require(old[ID+b'/death']==new[ID+b'/death'],'Death art changed')
    return len(old),len(new)
x,t=pass_through(s,pairs),pass_through(q,pairs)
require(len(x)==86142010 and sig(x)==ISOLATED,'Standalone package mismatch')
a,b=audit(s,x),audit(q,t)
require(sig(t)==JOIN,'Exact combined output SHA mismatch')
out.mkdir()
for n,v in (('a01-stock.html',x),('a01-seven.html',t)):
    with (out/n).open('xb') as fp:fp.write(v)
print(json.dumps({'isolated':sig(x),'candidate':sig(t),'byte_length':len(t),'stock_sprite_keys':a,'seven_sprite_keys':b,'changed':[k.decode() for k in rasters]}))
