#!/usr/bin/env python3
"""Claude savaş motoru yamaları: çapa tabanlı, sıralı, geri alınabilir.
12.12.2026 RC1: C2 (kalabalık isabet yoğunluğu) güncel A15 tabanında RED edildiği, C5 v1 ise
boyutlar arası önbellek hatası nedeniyle QA C5 V2 (integration-phase28/c5/build-v2.py) ile
DEĞİŞTİRİLDİĞİ için bu dosyadan çıkarıldı; ikisi de git geçmişinde ve README kaydında durur.
Kullanım: python3 patch.py GIRDI.html CIKTI.html [--only C1,C2] [--revert]
          python3 patch.py GIRDI.html --check   (yazmadan çapa denetimi)
Her yama çapası girdi HTML'de TAM BİR KEZ bulunmalıdır; aksi halde hiçbir şey yazılmaz.
--revert: yamalı dosyadan özgün dosyayı birebir geri üretir."""
import sys, hashlib
PATCHES = []
def P(pid, desc, old, new):
    PATCHES.append((pid, desc, old, new))

# C1 — Yakın dövüşçü, gerçek vuruş menzilindeki hedefe önündeki dost gövde yüzünden
# sonsuza dek vurmadan bekliyordu (blockedMeleePass + fiziksel ilerleyememe).
# Yalnız birim gerçekten sıkıştığında (>=0,5 sn hareket isteyip ilerleyememe) ya da
# yuva mesafesine zaten ulaşmışken (ilerleme isteği 0, aynı taraf dost yüzünden kilit) ve
# hedef birimin KENDİ strikeRange'i içindeyken engel kalkar; aynı hedefte kilit tutulur.
# Menzil, hasar, süre, hedef seçimi değişmez.
P('C1', 'menzilde bekleme kilidi',
  "&&Math.abs(target.x-u.x)-meleeSlotGap*.98<=.003&&af378D(u,target)<=strikeRange+1e-6)blockedMeleePass=false;",
  "&&Math.abs(target.x-u.x)-meleeSlotGap*.98<=.003&&af378D(u,target)<=strikeRange+1e-6)blockedMeleePass=false;"
  "/*CLAUDE-C1*/if(blockedMeleePass&&af378D(u,target)<=strikeRange+1e-6&&((+u._afCrowdWait||0)>=.5||Math.abs(target.x-u.x)-meleeSlotGap*.98<=.003||u._afC1Rel===target)){blockedMeleePass=false;u._afC1Rel=target;}else if(!blockedMeleePass&&u._afC1Rel&&u._afC1Rel!==target)u._afC1Rel=null;")


# C3 — Kalabalıkta öndeki minyon arkadakinin altında kalıyordu. Çizim sırası koridor
# içinde yalnız x'e göreydi; oysa yan yuva / kalabalık geçişi / portal yuvası birimleri
# dikeyde kaydırıyor (af304LaneDY). Ressam sırası artık zemin ayak y'sine göre
# (koridor merkezi + aynı yan ofset, zıplama/poz hariç, 1 px kova), eşitlikte eski x sırası.
# Sahada boss varken (Solo Kolosus G03 katman sırası ve M01 komşu takası x-sırasına dayanır) eski
# (koridor, x) sıralaması birebir korunur. Yalnız çizim; konum, çarpışma, hedef, hasar değişmez.
P('C3', 'kalabalık derinlik sırası',
  "const af320Order=units.slice().sort((a,b)=>((a.lane|0)-(b.lane|0))||(a.x-b.x));",
  "const af320Order=units.slice();/*CLAUDE-C3*/const c3Boss=units.some(u=>u&&u.hp>0&&(u.isBoss||u.enemyType==='boss'||u._af205Boss));"
  "if(!c3Boss)for(const u of af320Order){let gy=0;try{const px=(u._vis&&u._vis.px)||H*.12;gy=laneY(u.lane,laneX(u.x))+af304LaneDY((u._afSkeletonCloneSide||0)*px*.15+af34034MeleeFlankOffset(u,px));}catch(_){gy=0;}u._c3Y=Number.isFinite(gy)?Math.round(gy):0;}"
  "af320Order.sort((a,b)=>((a.lane|0)-(b.lane|0))||(c3Boss?0:(a._c3Y-b._c3Y))||(a.x-b.x));")

def main():
    a = sys.argv[1:]
    revert = '--revert' in a
    check = '--check' in a
    only = None
    if '--only' in a:
        only = set(a[a.index('--only')+1].split(','))
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and not (i > 0 and a[i-1] == '--only')]
    src = pos[0]; dst = pos[1] if len(pos) > 1 else None
    s = open(src, encoding='utf-8').read()
    sel = [p for p in PATCHES if only is None or p[0] in only]
    if revert: sel = list(reversed(sel))
    if check:
        ok = True
        for pid, desc, old, new in sel:
            n_old, n_new = s.count(old), s.count(new)
            st = 'UYGULANABILIR' if n_old == 1 and n_new == 0 else ('ZATEN UYGULU' if n_new == 1 else f'CAPA {n_old} KEZ')
            ok &= st != f'CAPA {n_old} KEZ'
            print(pid, desc, '->', st)
        sys.exit(0 if ok else 2)
    for pid, desc, old, new in sel:
        f, t = (new, old) if revert else (old, new)
        n = s.count(f)
        if n != 1:
            sys.exit(f'{pid} ({desc}): çapa {n} kez bulundu, 1 olmalı; hiçbir şey yazılmadı')
        s = s.replace(f, t)
    open(dst, 'w', encoding='utf-8').write(s)
    print(hashlib.sha256(s.encode()).hexdigest(), dst, ' '.join(p[0] for p in sel), 'revert' if revert else 'apply')
if __name__ == '__main__':
    main()
