"""V328 Ajan 4 · M40 Mavi Büyücü asa başı rijitliği.

Kusur: saldırıda asanın mavi kristali ve altın pençesi uzun bir bıçak ya da tırpan gibi yana çekiliyor.
Kök neden: R4'teki rijit silah kuralı (afRigidW) kristali yalnız 20 px'lik bir daireyle kapsıyor. Kristalin
parıltısı ve altın pençe bu dairenin dışında kalıyor; o köşeler başka kemiklere bağlı olduğu için asa
dönünce aradaki üçgenler geriliyor.
Düzeltme: (1) M40 asa başı dairesi 20 → 35 px. (2) Ortak rijit kuralda şapka kutusu (R.hat) içindeki pikseller
silaha bağlanmaz; yoksa geniş daire şapka kenarını asaya yapıştırıp özel harekette sivri bir uç çıkarıyor.
(2) yalnız hem afRigidW hem hat taşıyan rig'leri etkiler: M34'te şapka ile silah üst üste gelmiyor (taramada aynı
kareler), M21'de şapka yok.
Poz, atlas, hasar, menzil, zamanlama, isabet kutusu, efekt çıkış noktası (it.c) değişmez; yalnız çizim ağırlığı.
Girdi R4 (c4170a64…) ise çıktı aşağıdaki R4_OUT olur. M35 yamasıyla sırası fark etmeden birleşir.
Kullanım: python3 m40_staff_head.py GİRİŞ.html ÇIKIŞ.html [--revert]
"""
from pathlib import Path
from hashlib import sha256
import sys

EDITS = [
    (b'if(lg<R.lr*.9||Math.hypot(x-R.hd[0],y-R.hd[1])<R.hr||segD(x,y,R.nk,R.pv)[0]<R.ar*1.1)continue;',
     b'if(lg<R.lr*.9||Math.hypot(x-R.hd[0],y-R.hd[1])<R.hr||(R.hat&&x>=R.hat[0]&&x<=R.hat[2]&&y>=R.hat[1]&&y<=R.hat[3])||segD(x,y,R.nk,R.pv)[0]<R.ar*1.1)continue;'),
    (b'"t":"staff","p":[[155,225],[172,147],[185,85]],"r":5,"c":[186,74],"cr":20}]',
     b'"t":"staff","p":[[155,225],[172,147],[185,85]],"r":5,"c":[186,74],"cr":35}]'),
]


def apply(data, revert=False):
    src = data
    for a, b in EDITS:
        if revert: a, b = b, a
        assert data.count(a) == 1 and data.count(b) == 0, a[:60]
        data = data.replace(a, b)
    back = data
    for a, b in EDITS:
        if not revert: a, b = b, a
        back = back.replace(a, b)
    assert back == src
    return data


if __name__ == '__main__':
    out = apply(Path(sys.argv[1]).read_bytes(), '--revert' in sys.argv)
    with open(sys.argv[2], 'xb') as f: f.write(out)
    print(sha256(out).hexdigest())
