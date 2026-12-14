"""V328 · M23 Kehribar Şövalye · saldırı karelerinde boy sıçraması (Ajan 3).

Kök neden: afA04Draw her durum sayfasını kendi ilk karesinin boyuna göre px'e ölçekliyor
(scale = px / (boxes[0][3]-boxes[0][1])). Saldırı sayfasının ilk karesi çömelmiş bir duruş; ayakta duran
idle ile aynı toplam boya çekilince gövde, zırh ve kılıç ~1,3 kat büyük çiziliyor. Hazırlık (wind-up),
vuruş ve vuruş sonrası karelerde şövalye bir anda şişip sonra küçülüyor.
Aday: yalnız bu çizicide, yalnız saldırı sayfasının pikselleri 0,87 katsayıyla çizilir (kafa ve gövde idle ile
aynı boyda okunur; çömelme alçak kalır). Döndürülen üst nokta ve silah ucu (can çubuğu, efektler) R4 ile aynı kalır. Hasar, menzil, zamanlama, isabet, atlas ve diğer minyonlar değişmez.
Giriş: R4 c4170a64… veya M28 adayı be885027…; geri dönüş: ters yama girişi bayt bayt geri verir.
Kullanım: python3 m23_kehribar_olcek.py GİRİŞ.html ÇIKIŞ.html
"""
from pathlib import Path
from hashlib import sha256
import sys

BASES = {'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743',  # R4
         'be885027566fec27ef263c7976181cc55e9737848127758a2f0023c7801eda05'}  # R4 + M28
K = '.87'
ANCHOR = (b'  ctx.drawImage(image, frame % cols * w, Math.floor(frame / cols) * h, w, h,\n'
          b'    -w * scale / 2, -sole * scale, w * scale, h * scale);\n  if (phase) {')
RULE = (b'  /* V328 M23: crouched attack sheet drawn at the standing body size (pixels only; top, muzzle, HUD unchanged) */\n'
        b'  const ds = scale * (state === \'attack\' ? ' + K.encode() + b' : 1);\n'
        b'  ctx.drawImage(image, frame % cols * w, Math.floor(frame / cols) * h, w, h,\n'
        b'    -w * ds / 2, -sole * ds, w * ds, h * ds);\n  if (phase) {')


def edits():
    return [(ANCHOR, RULE)]


def patch(data, check=True):
    if check:
        assert sha256(data).hexdigest() in BASES, 'wrong base'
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
