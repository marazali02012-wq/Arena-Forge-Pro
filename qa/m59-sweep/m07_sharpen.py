"""M07 Toprak Yarıcı · kaynak atlas netleştirme (tasarım, kare, zamanlama ve boyut aynen).

Kök neden: M07, 256 hücre kullanan diğer afn minyonların aksine 80 px hücreli atlaslardan çizilir.
Yaklaşık 47 px boyundaki figür sahnede 3 kat büyütülür ve yumuşar. Özgün tasarımın yüksek çözünürlüklü
kare seti yok: A03 teslimi farklı bir tasarım, stok görsel ise tek poz.
Bu yama mevcut 6 atlası (earth-fbx + afn idle/walk/attack/hurt/death) aynı ölçüde tutar.
Saydam piksellere renk taşınır, böylece siyah saçak oluşmaz. RGB'ye hafif keskinleştirme
(unsharp r=.7, %80, eşik 1) uygulanır, alfa bayt bayt korunur, kayıpsız WebP yazılır.
Bellek, decode ve çizim maliyeti değişmez.
Kullanım: python3 m07_sharpen.py GİRİŞ.html ÇIKIŞ.html
"""
from pathlib import Path
from hashlib import sha256
import base64, io, sys
import numpy as np
from PIL import Image, ImageFilter

BASE = '8a4b7a2d4b2ae402c8f4350ced7b24d932581d3aed945644d5f005ba2540ee49'
OLD_FBX_SHA = b'1e09fad0195941adea3e7b13408795c4f32725452b06d7eaf9655e0344aa11bc'
KEYS = [b'"afn_toprak_yarici":{"m":7,', b'"afn_toprak_yarici/idle":"', b'"afn_toprak_yarici/walk":"',
        b'"afn_toprak_yarici/attack":"', b'"afn_toprak_yarici/hurt":"', b'"afn_toprak_yarici/death":"']


def bleed(rgba):
    """Fill RGB of transparent pixels from opaque neighbours (no dark halo after filtering)."""
    a = rgba[..., 3].astype(np.float32) / 255
    rgb = rgba[..., :3].astype(np.float32) * a[..., None]
    w = a.copy()
    for _ in range(6):
        pr = np.pad(rgb, ((1, 1), (1, 1), (0, 0)), mode='edge'); pw = np.pad(w, 1, mode='edge')
        srgb = sum(pr[1 + dy:pr.shape[0] - 1 + dy, 1 + dx:pr.shape[1] - 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
        sw = sum(pw[1 + dy:pw.shape[0] - 1 + dy, 1 + dx:pw.shape[1] - 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
        empty = w < 1e-3
        fill = sw > 1e-3
        m = empty & fill
        rgb[m] = srgb[m] / sw[m][:, None] * 1.0
        w = np.where(m, 1.0, w)
        rgb = np.where(m[..., None], rgb, rgb)
    out = rgba.copy()
    col = np.where(a[..., None] > 0, rgba[..., :3].astype(np.float32), rgb)
    out[..., :3] = np.clip(col, 0, 255).astype(np.uint8)
    return out


def sharpen(webp):
    im = Image.open(io.BytesIO(webp)).convert('RGBA')
    arr = np.array(im)
    alpha = arr[..., 3].copy()
    filled = Image.fromarray(bleed(arr), 'RGBA')
    rgb = filled.convert('RGB').filter(ImageFilter.UnsharpMask(radius=.7, percent=80, threshold=1))
    out = np.dstack([np.array(rgb), alpha])
    buf = io.BytesIO()
    Image.fromarray(out, 'RGBA').save(buf, 'WEBP', lossless=True, quality=100, method=6, exact=False)
    res = buf.getvalue()
    chk = np.array(Image.open(io.BytesIO(res)).convert('RGBA'))
    assert chk.shape == arr.shape and (chk[..., 3] == alpha).all()
    return res


def patch(data, check=True):
    if check:
        assert sha256(data).hexdigest() == BASE, 'wrong base'
    for k in KEYS:
        assert data.count(k) == 1, k
        i = data.index(k)
        j = data.index(b'data:image/webp;base64,', i) + len(b'data:image/webp;base64,')
        e = data.index(b'"', j)
        assert j - i < 400
        old = base64.b64decode(data[j:e])
        new = sharpen(old)
        if k.endswith(b'"m":7,'):
            assert data.count(OLD_FBX_SHA) == 1
            data = data.replace(OLD_FBX_SHA, sha256(new).hexdigest().encode())
            j = data.index(b'data:image/webp;base64,', i) + len(b'data:image/webp;base64,')
            e = data.index(b'"', j)
        data = data[:j] + base64.b64encode(new) + data[e:]
    return data


if __name__ == '__main__':
    out = patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2], 'xb') as f:
        f.write(out)
    print(sha256(out).hexdigest())
