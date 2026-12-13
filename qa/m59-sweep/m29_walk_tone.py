"""M29 Kök Titanı · yürüyüş karelerindeki renk sıçraması (kaynak atlas tonu).

Kök neden: afA02Atlas'ta yürüyüş hücreleri (8–15) diğer bütün durumlardan soluk ve gri.
Ortalama doygunluk yürüyüşte 0.39; idle 0.55, saldırı 0.52, yetenek 0.55, hasar 0.50.
Bu yüzden her yürü↔dur geçişinde renk sıçrıyor.
Düzeltme: yalnız bu 8 hücreye, idle hücrelerinin Lab ortalama ve sapmasına eşleyen tek bir global
renk aktarımı uygulanır. Hücreler arasında tutarlıdır; alfa, poz, sınır kutuları, atlas boyutu ve
zamanlama aynen kalır. Atlas kayıpsız WebP olarak yazılır.
Kullanım: python3 m29_walk_tone.py GİRİŞ.html ÇIKIŞ.html  (giriş: m07_sharpen.py çıktısı)
"""
from pathlib import Path
from hashlib import sha256
import base64, io, sys
import numpy as np
from PIL import Image

BASE = 'ccacd2814e582dafe39b6efe7f4f09012200f7cfc76d9a4de1e15c2cf5422552'
KEY = b'const afA02Atlas = {"src":"data:image/webp;base64,'
CELL = 128
IDLE, WALK = range(0, 8), range(8, 16)


def _lin(c):
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)


def _gam(c):
    return np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, None) ** (1 / 2.4) - .055)


M = np.array([[.4124564, .3575761, .1804375], [.2126729, .7151522, .0721750], [.0193339, .1191920, .9503041]])
WP = np.array([.95047, 1., 1.08883])


def rgb2lab(rgb):
    xyz = _lin(rgb) @ M.T / WP
    f = np.where(xyz > (6 / 29) ** 3, np.cbrt(xyz), xyz / (3 * (6 / 29) ** 2) + 4 / 29)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def lab2rgb(lab):
    fy = (lab[..., 0] + 16) / 116
    f = np.stack([fy + lab[..., 1] / 500, fy, fy - lab[..., 2] / 200], -1)
    xyz = np.where(f > 6 / 29, f ** 3, 3 * (6 / 29) ** 2 * (f - 4 / 29)) * WP
    return np.clip(_gam(xyz @ np.linalg.inv(M).T), 0, 1)


def cells(a, idx):
    return [a[(f // 8) * CELL:(f // 8 + 1) * CELL, (f % 8) * CELL:(f % 8 + 1) * CELL] for f in idx]


def stats(a, idx):
    px = np.concatenate([c[..., :3][c[..., 3] > 200] for c in cells(a, idx)]) / 255
    lab = rgb2lab(px)
    return lab.mean(0), lab.std(0)


def retone(webp):
    a = np.array(Image.open(io.BytesIO(webp)).convert('RGBA'))
    mi, si = stats(a, IDLE)
    mw, sw = stats(a, WALK)
    out = a.copy()
    for f in WALK:
        y, x = (f // 8) * CELL, (f % 8) * CELL
        c = out[y:y + CELL, x:x + CELL]
        m = c[..., 3] > 0
        lab = rgb2lab(c[..., :3][m] / 255.)
        lab = (lab - mw) / sw * si + mi
        c[..., :3][m] = np.round(lab2rgb(lab) * 255).astype(np.uint8)
    assert (out[..., 3] == a[..., 3]).all()
    buf = io.BytesIO()
    Image.fromarray(out, 'RGBA').save(buf, 'WEBP', lossless=True, method=6, exact=True)
    return buf.getvalue()


def patch(data, check=True):
    if check:
        assert sha256(data).hexdigest() == BASE, 'wrong base'
    assert data.count(KEY) == 1
    j = data.index(KEY) + len(KEY)
    e = data.index(b'"', j)
    return data[:j] + base64.b64encode(retone(base64.b64decode(data[j:e]))) + data[e:]


if __name__ == '__main__':
    out = patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2], 'xb') as f:
        f.write(out)
    print(sha256(out).hexdigest())
