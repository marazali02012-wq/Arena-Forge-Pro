"""RC P2 ADAYI — iskelet-derili birim çiziminde filtre/gölge katmanını birimin kendi sınırına kırpma (yalnız çizim performansı).

DURUM: ADAY. Kullanıcı onayı olmadan yayın derlemesine girmez (build_rc.py --with-perf-p2 ile isteğe bağlı).

Kök neden (ölçüldü, 12.12.2026, gerçek zamanlı 36 birim / 59 tip, tuval zorla boşaltılarak):
`AF321.skin2D` (af318SkinDraw) kupa arenasında her birimi `ctx.filter='saturate(1.18) contrast(1.025)'` (afArenaTintFilter)
ve takım kontur gölgesiyle (`shadowBlur=.8`) çiziyor. Tuval API'si katman sınırı vermediği için tarayıcı her birim için
tüm tuval boyunda (1110×540) bir katman açıp filtreyi tamamına uyguluyor: kare maliyetinin ~%68'i (p50 125,5 → 40,5 ms
filtre kapatılınca). Atlas çözme (A13–A15) gerçek kare maliyetinde belirleyici değil.

Çözüm: çizimden hemen önce, aynı `save()` kapsamında, birimin önbellek tuvalinin dikdörtgenine (+ gölge/kenar payı, tuval
pikseli cinsinden 8 px + gölge ofseti + 3×bulanıklık) bir kırpma eklenir. Katman bu küçük alana iner. Filtre yalnız renk
matrisidir (saydam pikseller saydam kalır) ve pay içeriği tamamen kapsar; bu yüzden çıktı pikselleri aynı kalır
(tam kare A/B ile doğrulanır). Filtre, gölge rengi, ölçek, alfa, yumuşatma, poz, önbellek ve mekanik değişmez.
Kırpma `Path2D` ile yapılır; bağlamın mevcut yolu (path) bozulmaz. Filtre ve gölge yoksa hiçbir şey eklenmez.
"""
import sys


class Conflict(Exception):
    pass


ANCHOR = ("   if(outline){ctx.shadowColor='rgba('+Math.round(outline[0]*255)+','+Math.round(outline[1]*255)+','"
          "+Math.round(outline[2]*255)+','+outline[3]+')';ctx.shadowBlur=.8;}\n   ctx.drawImage(e.canvas,e.x0,e.y0);")

CLIP = ("if((ctx.filter&&ctx.filter!=='none')||ctx.shadowBlur>0||ctx.shadowOffsetX||ctx.shadowOffsetY){"
        "/* RC P2: filtre/gölge katmanı yalnız bu birimin sınırında açılsın (piksel aynı, yalnız performans) */"
        "const m=ctx.getTransform(),sx=Math.hypot(m.a,m.b)||1,sy=Math.hypot(m.c,m.d)||1,"
        "pad=8+Math.abs(ctx.shadowOffsetX)+Math.abs(ctx.shadowOffsetY)+ctx.shadowBlur*3,px=pad/sx,py=pad/sy,P=new Path2D();"
        "P.rect(e.x0-px,e.y0-py,e.canvas.width+2*px,e.canvas.height+2*py);ctx.clip(P);}")


def edits(s, test_toggle=False):
    clip = CLIP if not test_toggle else CLIP.replace("if((ctx.filter", "if(window.__afP2Off!==true&&((ctx.filter", 1).replace(
        "||ctx.shadowOffsetY){", "||ctx.shadowOffsetY)){", 1)
    new = ANCHOR.replace("\n   ctx.drawImage(e.canvas,e.x0,e.y0);", "\n   " + clip + "\n   ctx.drawImage(e.canvas,e.x0,e.y0);")
    return [(ANCHOR, new)]


def apply(data, test_toggle=False):
    s = data.decode('utf-8'); pairs = edits(s, test_toggle); out = s
    for old, new in pairs:
        c = out.count(old)
        if c != 1: raise Conflict(f'P2: çapa {c} kez: {old[:60]}')
        out = out.replace(old, new, 1)
    back = out
    for old, new in reversed(pairs): back = back.replace(new, old, 1)
    if back != s: raise Conflict('P2: geri dönüş birebir değil')
    return out.encode('utf-8'), len(pairs)


if __name__ == '__main__':
    src, dst = sys.argv[1:3]
    data, n = apply(open(src, 'rb').read(), test_toggle='--test-toggle' in sys.argv)
    open(dst, 'xb').write(data)
    import hashlib; print(hashlib.sha256(data).hexdigest(), n, 'edits')
