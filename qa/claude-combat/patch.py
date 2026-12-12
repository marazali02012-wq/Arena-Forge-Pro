#!/usr/bin/env python3
"""Claude savaş motoru yamaları: çapa tabanlı, sıralı, geri alınabilir.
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

# C2 — Kalabalık savaşta isabet efektleri (özellikle altın heavy_impact: gövdenin 1,2 katı,
# opak 'source-over'; punch_shock: altın halka, 'lighter') aynı göğüs noktasına üst üste
# basılıp minyonları kapatıyordu. Efekt yine gerçek hasar olayında (dealt>0) doğar.
# Aynı noktada (0,6 gövde) taze iki isabet efekti varsa yenisi atlanır; bir tane varsa
# %62 saydamlık ve 0,85 boyutla çizilir (heavy_impact 1,2 yerine 1,0). Seyrek savaşta birebir aynı.
P('C2', 'kalabalık isabet efekti yoğunluğu',
  "emit(key,cx,cy,px*(key==='heavy_impact'?1.20:1),{minor:true,flip:u.x>target.x,alpha:.86});",
  "/*CLAUDE-C2*/let c2n=0;for(const e of active)if(e.hitFx&&elapsed-e.start<e.duration*.7&&Math.abs(e.x-cx)<px*.6&&Math.abs(e.y-cy)<px*.6)c2n++;"
  "if(c2n>=2)return;"
  "emit(key,cx,cy,px*(key==='heavy_impact'?(c2n?1:1.20):1)*(c2n?.85:1),{minor:true,flip:u.x>target.x,alpha:.86*(c2n?.62:1),hitFx:true});")

# C3 — Kalabalıkta öndeki minyon arkadakinin altında kalıyordu. Çizim sırası koridor
# içinde yalnız x'e göreydi; oysa yan yuva / kalabalık geçişi / portal yuvası birimleri
# dikeyde kaydırıyor (af304LaneDY). Ressam sırası artık zemin ayak y'sine göre
# (koridor merkezi + aynı yan ofset, zıplama/poz hariç, 1 px kova), eşitlikte eski x sırası.
# Yalnız çizim; konum, çarpışma, hedef, hasar değişmez.
P('C3', 'kalabalık derinlik sırası',
  "const af320Order=units.slice().sort((a,b)=>((a.lane|0)-(b.lane|0))||(a.x-b.x));",
  "const af320Order=units.slice();/*CLAUDE-C3*/for(const u of af320Order){let gy=0;try{const px=(u._vis&&u._vis.px)||H*.12;gy=laneY(u.lane,laneX(u.x))+af304LaneDY((u._afSkeletonCloneSide||0)*px*.15+af34034MeleeFlankOffset(u,px));}catch(_){gy=0;}u._c3Y=Number.isFinite(gy)?Math.round(gy):0;}"
  "af320Order.sort((a,b)=>((a.lane|0)-(b.lane|0))||(a._c3Y-b._c3Y)||(a.x-b.x));")



# C5 — Yan yuva tarafı değiştiğinde (ör. +1 → −1) dikey çizim ofseti blend zaten 1 olduğu
# için tek karede 2×k (≈13 px) sıçrıyordu; 30 sn kalabalıkta 198 sıçramanın %95'i bu.
# af34034MeleeFlankOffset dönüşü zamana bağlı üstel yumuşatılır (τ≈70 ms), aynı elapsed için
# önbellekli (drawHero, legacy çizici ve C3 sıralaması aynı değeri görür). Duraklamada donar;
# ilk görünüş, 0,5 sn'den uzun boşluk veya 0,9 gövdeden büyük fark anında uygulanır. Yalnız çizim.
P('C5', 'yan yuva ofseti yumuşatma',
  "    offset+=u._afCrowdPassSide*Math.min(px*.34,H*.028)*cb;\n  }\n  return offset;\n}",
  "    offset+=u._afCrowdPassSide*Math.min(px*.34,H*.028)*cb;\n  }\n"
  "  /*CLAUDE-C5*/if(u._c5T===elapsed&&Number.isFinite(u._c5O))return u._c5O;"
  "{let o=u._c5O;const dt=elapsed-(Number.isFinite(u._c5T)?u._c5T:elapsed);"
  "if(!Number.isFinite(o)||dt<0||dt>.5||Math.abs(offset-o)>px*.9)o=offset;else o+=(offset-o)*Math.min(1,dt*14);"
  "u._c5T=elapsed;u._c5O=o;return o;}\n}")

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
main()
