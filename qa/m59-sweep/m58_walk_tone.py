"""M58 Gece Yırtıcısı · yürüyüş atlasındaki renk sıçraması (M29 ile aynı kusur sınıfı).

Kök neden: dört ayaklı yürüyüş atlası (afn_gece_yirticisi/walk, 1920x960) diğer bütün durumlardan soluk ve
mavi-gri. Ortalama doygunluk yürüyüşte 0.31; idle 0.46, saldırı 0.40, yetenek 0.45, hasar 0.41.
Yürü↔dur geçişinde mor renk sönüp geri geliyor.
Düzeltme: yürüyüş atlasının opak piksellerine, idle atlasının Lab ortalama ve sapmasına eşleyen tek bir
global renk aktarımı uygulanır. Alfa, boyut, kare düzeni ve zamanlama aynen kalır; kayıpsız WebP yazılır.
Kullanım: python3 m58_walk_tone.py GİRİŞ.html ÇIKIŞ.html  (giriş: m29_walk_tone.py çıktısı)
"""
from pathlib import Path
from hashlib import sha256
import base64, io, sys
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from m29_walk_tone import rgb2lab, lab2rgb

BASE = 'bcd51b2b56a2b3a08198c2ba324ee0cadca3c6804f5c46adb9e24093a88c9923'
PRE = b'data:image/webp;base64,'
WALK = b'"afn_gece_yirticisi/walk":"'
IDLE = b'"afn_gece_yirticisi/idle":"'


def span(data, key):
    assert data.count(key) == 1, key
    j = data.index(key) + len(key)
    assert data[j:j + len(PRE)] == PRE
    j += len(PRE)
    return j, data.index(b'"', j)


def stats(a):
    lab = rgb2lab(a[..., :3][a[..., 3] > 200] / 255.)
    return lab.mean(0), lab.std(0)


def patch(data, check=True):
    if check:
        assert sha256(data).hexdigest() == BASE, 'wrong base'
    i0, i1 = span(data, IDLE)
    idle = np.array(Image.open(io.BytesIO(base64.b64decode(data[i0:i1]))).convert('RGBA'))
    w0, w1 = span(data, WALK)
    walk = np.array(Image.open(io.BytesIO(base64.b64decode(data[w0:w1]))).convert('RGBA'))
    mi, si = stats(idle)
    mw, sw = stats(walk)
    out = walk.copy()
    m = out[..., 3] > 0
    lab = (rgb2lab(out[..., :3][m] / 255.) - mw) / sw * si + mi
    out[..., :3][m] = np.round(lab2rgb(lab) * 255).astype(np.uint8)
    assert (out[..., 3] == walk[..., 3]).all() and out.shape == (960, 1920, 4)
    buf = io.BytesIO()
    Image.fromarray(out, 'RGBA').save(buf, 'WEBP', lossless=True, method=6, exact=True)
    return data[:w0] + base64.b64encode(buf.getvalue()) + data[w1:]


if __name__ == '__main__':
    out = patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2], 'xb') as f:
        f.write(out)
    print(sha256(out).hexdigest())
