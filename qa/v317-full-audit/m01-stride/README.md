# Faz 28 M01 yürüyüş adayı

Mevcut 15 kemikli AF321 rig’i, ağırlıklı ağ, doku, mesafe fazı ve ayak IK’si kullanıldı. Yalnız M01’in görsel adım sınırı gövde yüksekliğinin `.125` katından `.155` katına çıkarıldı. Altı vakada 5,57–6,07 → 4,49–4,90 adım/s ölçüldü. Ortalama basış sapması stokta 0,022–0,069 CSS px, adayda 0,031–0,067 CSS px. Bir vakada ortalama arttı ve iki sürümde en büyük sapma 2,434 px kaldı. Ölçüm, render edilen ayak eklemine ait.

- Özel Cloud’da Chromium 156 / Playwright 1.52. 740×360 ve 800×360, iki takım, üç koridor, 40 ms. Altı normal ve iki kenar vakasında 658 eşli örnekte HP, X, yaşam ve isabet eşit. 740 üst koridorda gerçek öldürücü darbe ve tek mezar, 800 alt koridorda dört Yan Yana hasar olayı karşılaştırıldı. Seçili hareket, isabet ve ölüm kareleri incelendi. Yakın gövde örtüşmesi sürüyor.
- 12 bekleme, 48 yürüyüş, 16 saldırı ve 12 darbe pozu, lossless RGBA WebP atlas (`888×1573`) ve ortak çıpa manifesti. BATCH-VISUAL-QA ile alfa ve kırpılma kontrolü, kodlama sonrası birebir RGBA. Cache anahtarı tam kaynak, betik, Chromium ve Playwright sürümüne bağlı. İkinci koşu 88 PNG’nin hash’ini eşleyerek yeniden çizimi atladı. Atlas bağımsız üretim çıktısı ve orta koridor referans hızında. Harici FBX retarget, yeni el soketi ve inertial blend açık.

## Yeniden üretim

Faz 28 özel ZIP için `prepare_pair.py` kullanılır. Komutlar `qa/v317-full-audit` dizininden çalıştırılır. Sistem Chromium kullanıldığında `ARENA_CHROMIUM` ile yürütülebilir dosyanın yolu verilebilir.

```bash
python m01-stride/apply.py "$PRIVATE/base.html" "$PRIVATE/stride.html"
ARENA_TRACE_POSE=1 node remote_battle_capture.cjs "$PRIVATE/base.html" "$PRIVATE/before" full
ARENA_TRACE_POSE=1 node remote_battle_capture.cjs "$PRIVATE/stride.html" "$PRIVATE/after" full
python m01-stride/check.py "$PRIVATE/before/result.json" "$PRIVATE/after/result.json"
node remote_battle_capture.cjs "$PRIVATE/base.html" "$PRIVATE/edge-before" edge
node remote_battle_capture.cjs "$PRIVATE/stride.html" "$PRIVATE/edge-after" edge
python m01-stride/check.py "$PRIVATE/edge-before/result.json" "$PRIVATE/edge-after/result.json" --edge
node m01-stride/bake.cjs "$PRIVATE/stride.html" "$PRIVATE/cache"
python m01-stride/pack.py "$CACHE_ENTRY_FROM_BAKE" "$PRIVATE/atlas"
```

Aday SHA-256 `933c503121fca1a266200c14ed9b232448230d1c0f5e9f530eb064ba2951d3fc`. Atlas SHA-256 `26a2c7bd96d47ebc6b666396fbde68e460b3b21c141d56c607615c490028c65f`. Geri dönüş için `prepare_pair.py` çıktısı özgün `base.html` kullanılır. Görsel kabul, doğal maç, kalabalık savaş ve fiziksel Android açık. M02’ye geçilmedi.
