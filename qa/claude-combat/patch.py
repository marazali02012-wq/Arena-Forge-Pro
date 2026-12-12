#!/usr/bin/env python3
"""Claude savaş motoru yamaları: çapa tabanlı, sıralı, geri alınabilir.
Kullanım: python3 patch.py GIRDI.html CIKTI.html [--only C1,C2] [--revert]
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

def main():
    a = sys.argv[1:]
    revert = '--revert' in a
    only = None
    if '--only' in a:
        only = set(a[a.index('--only')+1].split(','))
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and not (i > 0 and a[i-1] == '--only')]
    src, dst = pos[:2]
    s = open(src, encoding='utf-8').read()
    sel = [p for p in PATCHES if only is None or p[0] in only]
    if revert: sel = list(reversed(sel))
    for pid, desc, old, new in sel:
        f, t = (new, old) if revert else (old, new)
        n = s.count(f)
        if n != 1:
            sys.exit(f'{pid} ({desc}): çapa {n} kez bulundu, 1 olmalı; hiçbir şey yazılmadı')
        s = s.replace(f, t)
    open(dst, 'w', encoding='utf-8').write(s)
    print(hashlib.sha256(s.encode()).hexdigest(), dst, ' '.join(p[0] for p in sel), 'revert' if revert else 'apply')
main()
