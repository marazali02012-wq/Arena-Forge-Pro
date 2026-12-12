"""RC1 P1 — sprite-sheet hücre önbelleği (yalnız çizim performansı). DURUM: GERİ ALINDI (12.12.2026), derlemede kullanılmıyor.

GERİ ALMA NEDENİ (ölçüldü): Aşağıdaki "kök neden" ölçümleri JS içindeki drawImage kayıt süresiydi. Chrome tuval işlemlerini kaydedip
kare sonunda rasterleştirir; büyük atlas çizimi kaydı erken boşaltmaya zorladığı için o anki tüm kare maliyeti atlas çağrısına
yazılıyordu. Tuval her karede zorla boşaltılarak ölçülen gerçek maliyet RC1 ~111–115 ms → P1 ~103–108 ms (yalnız %3–10); gerçek
darboğaz skin2D filtre/gölge katmanı (bkz. perf_p2.py). ImageBitmap hücreleri ayrıca piksel-aynı değil (656 durumun 128'i aynı;
fark ImageBitmap'in tarayıcının görüntü çözme/ölçekleme yolundan farklı örneklenmesinden; PNG'den çözülen hücre Image'ı ise birebir).

Kök neden (ölçüldü, 12.12.2026): A13/A14/A15 canlı atlasları (1536×2304, 256/384 px hücre), AFP298 yetenek sayfaları (34 × 800×800)
ve AF285 kütüphane efektleri büyük, tembel çözülen `Image` kaynaklarından alt kare + birim başı ölçekle çiziliyor. Çok tipli kalabalıkta
tarayıcının çözülmüş görüntü önbelleği taşıyor; her çizim tüm sayfayı yeniden çözüp (yüksek kalitede) mipmap üretiyor:
60 sn / 36 birim / 59 tip yazılımsal Canvas'ta çizim başına A15 36,5 ms, A14 28,5 ms, A13 7,7 ms, yetenek sayfası 14,7 ms.
Tam atlas ImageBitmap'i denendi ve yetersiz kaldı (A15 60,9 ms: büyük kaynağın mipmap'i bütçeye sığmıyor).

Çözüm: aynı sayfanın HÜCRELERİ değişmez (immutable) ImageBitmap'lere bir kez dilimlenir; çizim aynı hedef dikdörtgenine
(dx,dy,dw,dh), aynı dönüşüm/alfa/yumuşatma durumuyla yapılır. Kare seçimi, animasyon zamanlaması, mekanik, mezar ve atlas
içeriği değişmez. Bitmap hazır değilse veya hücre boyu tamsayı değilse eski atlas çizimi aynen kullanılır.
Bellek: çözülmüş hücreler için cihaz belleğine bağlı bütçe (navigator.deviceMemory×24 MB, 48–128 MB, bilinmiyorsa 64 MB),
en eski kullanılan sayfa önce bırakılır (bitmap.close()).
"""
import sys

HELPER = (
    "window.__afP1Cell=window.__afP1Cell||(function(){"
    "const map=new WeakMap(),live=new Set();let bytes=0;"
    "const dm=+navigator.deviceMemory||0,BUDGET=dm?Math.max(48e6,Math.min(128e6,dm*24e6)):64e6;"
    "function evict(keep){while(bytes>BUDGET&&live.size>1){let o=null;for(const e of live)if(e!==keep&&(!o||e.t<o.t))o=e;if(!o)break;"
    "live.delete(o);for(const b of o.cells)if(b&&b.close)b.close();bytes-=o.bytes;o.cells=null;o.bytes=0;o.state=0;}}"
    "const api=function(im,idx,cols,cw,ch){"
    "if(!im||!im.complete||!im.naturalWidth||typeof createImageBitmap!=='function')return null;"
    "let e=map.get(im);if(!e){e={state:0,cells:null,t:0,bytes:0};map.set(im,e);}e.t=performance.now();"
    "if(e.state===2)return e.cells[idx]||null;"
    "if(e.state===0){if(!(Number.isInteger(cw)&&Number.isInteger(ch)&&cw>0&&ch>0&&cols>0)){e.state=3;return null;}"
    "const rows=Math.floor(im.naturalHeight/ch),n=rows*cols;if(!(n>0)||cols*cw>im.naturalWidth){e.state=3;return null;}"
    "e.state=1;const arr=new Array(n);let left=n,bad=false;"
    "const done=()=>{if(--left)return;if(bad){arr.forEach(b=>b&&b.close&&b.close());e.state=3;return;}"
    "e.cells=arr;e.bytes=n*cw*ch*4;bytes+=e.bytes;e.state=2;live.add(e);evict(e);};"
    "createImageBitmap(im).then(full=>{let rest=n;const fin=()=>{if(--rest===0&&full.close)full.close();};"
    "for(let i=0;i<n;i++)createImageBitmap(full,(i%cols)*cw,Math.floor(i/cols)*ch,cw,ch).then(b=>{arr[i]=b;fin();done();},()=>{bad=true;fin();done();});},"
    "()=>{e.state=3;});}"
    "return null;};"
    "api.stats=()=>({bytes,budget:BUDGET,sheets:live.size});return api;})();"
)

def edits(s):
    """(old,new) pairs; each old must occur exactly once."""
    out = []
    atlas = {
        'A13': ("ctx.drawImage(afA13Sprite,frame%4*256,Math.floor(frame/4)*256,256,256,-128*scale,-230*scale,256*scale,256*scale)", 256,
                "-128*scale,-230*scale,256*scale,256*scale"),
        'A14': ("ctx.drawImage(afA14Sprite,frame%4*384,Math.floor(frame/4)*384,384,384,-190*scale,-340*scale,384*scale,384*scale)", 384,
                "-190*scale,-340*scale,384*scale,384*scale"),
        'A15': ("ctx.drawImage(afA15Sprite,frame%4*384,Math.floor(frame/4)*384,384,384,-190*scale,-340*scale,384*scale,384*scale)", 384,
                "-190*scale,-340*scale,384*scale,384*scale"),
    }
    first = True
    for X, (call, C, dst) in atlas.items():
        anchor = f"\nconst af{X}Bounds="
        warm = ("(function(){const w=()=>{try{window.__afP1Cell(af%sSprite,0,4,%d,%d)}catch(_){}};"
                "if(af%sSprite.complete&&af%sSprite.naturalWidth)w();else af%sSprite.addEventListener('load',w,{once:true});})();" % (X, C, C, X, X, X))
        out.append((anchor, "\n/*CLAUDE-P1 hücre önbelleği*/" + HELPER + warm + anchor)); first = False
        out.append((call + ";", "{const b=window.__afP1Cell(af%sSprite,frame,4,%d,%d);if(b)ctx.drawImage(b,0,0,%d,%d,%s);else %s;};" % (X, C, C, C, C, dst, call)))
    sheet = "ctx.drawImage(im, sx, sy, cw, ch, dx, dy, w, h)"
    a1 = sheet + "; ctx.restore(); return;"
    b1 = "{const b=window.__afP1Cell(im,fr,4,cw,ch);if(b)ctx.drawImage(b,0,0,cw,ch,dx,dy,w,h);else " + sheet + ";} ctx.restore(); return;"
    a2 = sheet + ";\n  ctx.restore();\n};"
    b2 = "{const b=window.__afP1Cell(im,fr,4,cw,ch);if(b)ctx.drawImage(b,0,0,cw,ch,dx,dy,w,h);else " + sheet + ";}\n  ctx.restore();\n};"
    out += [(a1, b1), (a2, b2)]
    pre = "function afp298Preload(type) { const L = AFP298_MAP[type]; if (L) for (const e of L) afp298Img(e.s); }"
    out.append((pre, "function afp298Preload(type) { const L = AFP298_MAP[type]; if (L) for (const e of L) { const im = afp298Img(e.s); "
                     "const w = img => { try { if (window.__afP1Cell) window.__afP1Cell(img, 0, 4, img.naturalWidth / 4, img.naturalHeight / 4); } catch (_) {} }; "
                     "if (im) w(im); else { const raw = AFP298_IMG[e.s]; if (raw) raw.addEventListener('load', () => w(raw), {once: true}); } } }"))
    fx = "if(!e.img){e.img=new Image();e.img.decoding='async';e.img.src=e.src;}"
    out.append((fx, "if(!e.img){e.img=new Image();e.img.decoding='async';const im0=e.img,M0=e.meta;"
                    "im0.addEventListener('load',()=>{try{if(window.__afP1Cell)window.__afP1Cell(im0,0,M0.cols,M0.fw,M0.fh)}catch(_){}},{once:true});e.img.src=e.src;}"))
    keys = "var AF285_LIBKEYS=Object.keys(AF285_FXLIB);"
    out.append((keys, keys + "setTimeout(()=>{try{for(const k of AF285_LIBKEYS)af285FxImg(k)}catch(_){}},0);"))
    lib = "ctx.drawImage(im,(f%M.cols)*M.fw,Math.floor(f/M.cols)*M.fh,M.fw,M.fh,-w*M.center,-h*M.ground,w,h);"
    out.append((lib, "{const b=window.__afP1Cell(im,f,M.cols,M.fw,M.fh);if(b)ctx.drawImage(b,0,0,M.fw,M.fh,-w*M.center,-h*M.ground,w,h);else " + lib + "}"))
    return out

class Conflict(Exception): pass

def apply(data):
    s = data.decode('utf-8'); pairs = edits(s); out = s
    for old, new in pairs:
        c = out.count(old)
        if c != 1: raise Conflict(f'P1: çapa {c} kez: {old[:60]}')
        out = out.replace(old, new, 1)
    back = out
    for old, new in reversed(pairs): back = back.replace(new, old, 1)
    if back != s: raise Conflict('P1: geri dönüş birebir değil')
    return out.encode('utf-8'), len(pairs)

if __name__ == '__main__':
    src, dst = sys.argv[1:3]
    data, n = apply(open(src, 'rb').read())
    open(dst, 'xb').write(data)
    import hashlib; print(hashlib.sha256(data).hexdigest(), n, 'edits')
