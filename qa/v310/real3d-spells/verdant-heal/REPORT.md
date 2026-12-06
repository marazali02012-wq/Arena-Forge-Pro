# Arena Forge Pro V310 / Terrin: Yeşil Şifa (te_circle)

Yalnız bu kahraman büyüsünün savaş görseli. `experiment/v310-real3d-effects`, taban 10 büyü `613fcfd29cf397e1b3eb22d02766b38b7fe103fd`; ürün `restart/v310-original-baseline` `e19bc23033c7a80d22f2b4ec084283a6674b4b91` aynı. Ana dal/canlı/Play, karakter, HUD, portal, diğer büyüler ve ekonomi değişmedi; oyun sürümü yayınlanmadı.

## Kök neden ve görsel
- Önceki atlas, gerçek şifa alanlar ve sadece hız kazanan dostlar dahil büyü hedeflerine aynı açılışı gösteriyordu. ALT3: atlası büyütmek şifa makbuzunu ayırmaz; tam ekran dalga ve mat ton karakterleri kapatır; gerçek can kazanan ayakta birimin ayağından yukarı açılan hacimli yaprak ve tohumlar seçildi. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) okunaklı oyun durumu ve görsel kimlik referansı; harici varlık yok.
- Tek mantık bağlantısı `af327HealUnit` çağrısından dönen **fiili pozitif HP**. Çizim makbuzu WeakMap'te; efektif alıcı dışında veya gerçekten can kazanmayan tam canlı/gömülü birim için 3B yok. Hız kuralı, iyileşme sınırı ve yerleşik şifa göstergeleri değiştirilmedi. Native cast, hareket ve aynı-frame geri dönüşü ayrı.
- 664 normal / 260 düşük üçgen, 3 eksen ve yüz normalleri. 6 normal / 3 düşük eşzamanlı birim; cap veya WebGL yoksa önceki görsel aynen. 3B başlangıç makbuzdan .13 s sonra, 1.00 s sonra söner. Yapraklar zeminden yukarı açılır. İlk denemede çekiç dönüş ekseni yaprakları alta indiriyordu; yalnız yeni malzeme aralığı için düşey eksen etrafında dönüş kullanıldı. İlk atlas ve mevcut hız halkası korunur; bu halka şifa kanıtı değildir.

## Tekrar üretim ve geri dönüş
- `python patch.py old.html new.html`: önceki 10 büyülü HTML `8da2e0615e95922a0a8ba48a191c16e3c46adccc14fef13fc820f222570ef7f2` → `a489a95a3a6428137880ebc0f2304fe3fa91c35755af910714a2b493b40a58ed`. `--reverse` byte eşit. Temiz ürün + özel zstd farkı 30529 B SHA256 `0d990b6ee5810b6e81567e298b0d963a38766024f446982a6c8facfa527e7ee5`; Drive byte geri okuma ve restore. Full HTML/özel URL/Gizli bilgi Git'e eklenmedi.
- Chromium misafir döngüsü, ağ localhost, gerçek cast/resolve/heal/tick/Canvas; `B` Chromium, `NODE_PATH` Playwright. `MOVIE=1 bash run.sh`; `python compare.py old-0/result.json new-0/result.json`, düşük için 1; `bash fallback.sh`, `bash red.sh`, `bash previous.sh <büyü>`, `node mesh-check.cjs`, `python syntax.py new.html`.
- [Normal](NORMAL.webp) / [Düşük](LOW.webp) gerçek oyun kareleri. `proof.py` önce/sonra video, yavaş çekim.
- Fiziksel Android/FPS, tam çevrim içi maç ve kullanıcı görsel kabulü ayrı açık. Sırada Dallanan Şimşek (`te_thorns`).

## Sonuç
- [COMPARE.jsonl](COMPARE.jsonl): 68/68 eşli, 4.154 motor / 2.244 çizim adımı; 2.532 yeni mesh çizimi, 1.256 tek kompozit, 3.012 eski atlas çizimi korunmuş, 40 cap karesi. Normal/düşük, 740/800, iki takım/üç koridor; fiili HP, toplam şifa, hedef listesi, hız, ölüm, konum, portal ve bekleme izleri aynen.
- Sv1 22% (700 azami HP örneğinde 154); Sv4 aynı tabana seviye çarpanı ile 190.96 ve 5 sn haste; Sv7 30% taban ve çarpanla 310.8. Bir hastada eksik 5 HP ise sadece +5; tam canlıda 0 HP ama 4+ seviyede oyun kendi 5 sn hızını verir. Önceki güçlü/uzun hız süreleri korunur. Tam canlı ve gömülü, ölü/düşman/yan hat, hiç hedef yok, cooldown, tekrar atış, aktör yer değişimi, gerçek zehir temizleme, başka kaynaktan şifa ve iki takımda aynı kare ayrı kapsam. Portala veya tam canlıya yeni 3B yok.
- [FALLBACK.log](FALLBACK.log): gerçek context loss/restore, WebGL kapalı ve aynı kare kopya hatası; 3×42 adım. İlk atlas ve hasar/iyileşme aynen. [RED.log](RED.log): %22 → %12 mutasyonu eşli testçe reddedildi. 111 inline JS syntax, geri alma byte eşit.
- Önceki 10 büyünün [eşli geçişi](REGRESSION.log) gerçek çizim ve mekanik izlerinde byte byte aynı.
- Video: 720×792, 8.0 s, 128 kare, 628323 B, SHA256 `6023036951dd51b853f6400747810632d73862be8413fa275122a7abf26c3888`, tam decode ve Drive readback byte eşit. Kronolojik normal/düşük önce/sonra test kareleri. Sağlık çubukları, tam canlı birimde sadece asıl hız halkası ve şifa alan iki hedef ayrı okunuyor.
