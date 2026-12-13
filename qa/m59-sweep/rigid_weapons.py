"""59 minyon görsel onarımı · Silah ve başlık rijitliği (M10 kuralının genellemesi).

Kök neden: AF321 deri ağında weightsAt() silaha yalnız ince bir şerit (r, +3 px yumuşak geçiş) verir ve rig'deki
başlık dairesini (it.c / it.cr: asa küresi, balta ağzı, çekiç başı) hiç ağırlıklandırmaz. Şeridin dışında kalan boyalı
silah pikselleri göğüs/kök/bacak kemiğine bağlanır; el hareket edince sap bükülür, başlık elden ayrılır veya esner.
Aday: yalnız listelenen rig'lerde, boyalı silah bölgesindeki ağ köşeleri tutan elin silah kemiğine (WP) tam rijit
bağlanır. Bacak, baş ve gövde çekirdeğindeki pikseller dışarıda bırakılır. Poz, atlas, hasar, menzil, zamanlama yok.
Giriş: M10 adayı 11ca4706…; geri dönüş: ters yama girişi bayt bayt geri verir.
Kullanım: python3 rigid_weapons.py GİRİŞ.html ÇIKIŞ.html
"""
from pathlib import Path
from hashlib import sha256
import sys, json

BASE = '11ca4706e78cfb16b174e9d7e84229922678351834e0723ea34e698a4e2d76ad'
# rig adı -> şerit payı (px, 256'lık rig dokusunda)
RIGS = json.loads(Path(__file__).with_name('rigid_weapons.json').read_text())

RULE = b'''  // Painted weapon shaft and head (it.c/it.cr) follow the holding hand rigidly. Opt-in per rig.
  if(R.afRigidW&&R.w)for(const it of R.w){if(it.box)continue;
    let d=1e9;for(let j=0;j<it.p.length-1;j++)d=Math.min(d,segD(x,y,it.p[j],it.p[j+1])[0]);
    const head=!!it.c&&Math.hypot(x-it.c[0],y-it.c[1])<=it.cr;
    if(!head&&d>it.r+R.afRigidW)continue;
    let lg=1e9;for(const S of ['L','R'])lg=Math.min(lg,segD(x,y,R['i'+S],R['k'+S])[0],segD(x,y,R['k'+S],R['f'+S])[0]);
    if(lg<R.lr*.9||Math.hypot(x-R.hd[0],y-R.hd[1])<R.hr||segD(x,y,R.nk,R.pv)[0]<R.ar*1.1)continue;
    return [WP[it.h==='L'?0:1],0,0,0,1,0,0,0];}
'''
ANCHOR = b'function weightsAt(R,x,y){\n  // M10: the painted blade beyond the right hand is rigid, not cloth or leg skin.\n  if(R.afM10BladeRigid&&x>=144&&y>=140&&y<=216)return [WP[1],0,0,0,1,0,0,0];\n'


def edits():
    out = [(ANCHOR, ANCHOR + RULE)]
    for name, pad in RIGS.items():
        a = ('"%s":{"f":1,' % name).encode()
        out.append((a, ('"%s":{"afRigidW":%s,"f":1,' % (name, pad)).encode()))
    return out


def patch(data, check=True):
    if check:
        assert sha256(data).hexdigest() == BASE, 'wrong base'
    before = data
    for a, b in edits():
        assert data.count(a) == 1 and data.count(b) == 0, a[:60]
        data = data.replace(a, b)
    rev = data
    for a, b in reversed(edits()):
        assert rev.count(b) == 1
        rev = rev.replace(b, a)
    assert rev == before
    return data


if __name__ == '__main__':
    data = patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2], 'xb') as f:
        f.write(data)
    print(sha256(data).hexdigest())
