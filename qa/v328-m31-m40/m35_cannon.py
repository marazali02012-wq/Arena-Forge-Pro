"""V328 Ajan 4 · M35 Savaş Mühendisi top namlusu rijitliği.

Kusur: saldırı ve özel harekette top namlusu ezilip yırtılıyor (namlu turuncu-gri bir paçavraya dönüşüyor).
Kök neden: rig'in sağ omuz/dirsek/el noktaları (sR eR hR) boyalı topun üstüne düşüyor; silah şeridi (r=14)
namlunun üst yarısını kapsamıyor. Namlu pikselleri üst kol, ön kol, göğüs ve el kemiklerine bölünüyor; kol
dönünce her parça başka yere gidiyor.
Düzeltme: yalnız bu rig'te, boyalı namlu ve onu tutan sağ yumruk kutuları tek kemiğe tam rijit bağlanır
(R.afRigidBox: [x0,y0,x1,y1,kemik]). Kabul edilen kemik 'c' = göğüs: top gövdenin nefes, eğilme ve geri tepme
salınımıyla birlikte, tek parça hareket eder. 'w' (tutan elin silah kemiği) denendi ve reddedildi: rig'in el noktası
topun üstünde olduğu için özel harekette namlu 90 derece yukarı ve sonra geriye dönüyordu.
Poz, atlas, hasar, menzil, zamanlama, isabet kutusu, mermi çıkış noktası değişmez; yalnız çizim ağırlığı.
Girdi R4 (c4170a64…) ise çıktı 9f6db62d… olur. Çapalar başka tabanda da tam bir kez bulunmalı.
Kullanım: python3 m35_cannon.py GİRİŞ.html ÇIKIŞ.html [--revert]
"""
from pathlib import Path
from hashlib import sha256
import sys, os

BOXES = os.environ.get('M35_BOXES', '[[148,86,236,138,"c"],[148,136,178,166,"c"]]')
R4 = 'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
R4_OUT = '9f6db62d5724cd638009cf190c32149f81a16b0a96b5bafaaa894004795cc94b'
ANCHOR = b'function weightsAt(R,x,y){\n'
RULE = (b'  // V328 M35: painted cannon and the fist holding it move as one rigid piece (opt-in boxes per rig).\n'
        b'  if(R.afRigidBox)for(const b of R.afRigidBox)if(x>=b[0]&&y>=b[1]&&x<=b[2]&&y<=b[3])'
        b'return [b[4]==="c"?CHEST:WP[1],0,0,0,1,0,0,0];\n')
RIG = b'"af37_savas_muhendisi":{"f":1,'


def edits():
    return [(ANCHOR, ANCHOR + RULE), (RIG, b'"af37_savas_muhendisi":{"afRigidBox":' + BOXES.encode() + b',"f":1,')]


def apply(data, revert=False):
    src = data
    for a, b in edits():
        if revert: a, b = b, a
        assert data.count(a) == 1 and (revert or data.count(b) == 0), a[:60]
        data = data.replace(a, b)
    back = data
    for a, b in reversed(edits()):
        if not revert: a, b = b, a
        back = back.replace(a, b)
    assert back == src
    return data


if __name__ == '__main__':
    out = apply(Path(sys.argv[1]).read_bytes(), '--revert' in sys.argv)
    with open(sys.argv[2], 'xb') as f: f.write(out)
    print(sha256(out).hexdigest())
