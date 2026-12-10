# G10 — Altın Nöbet: edda52e ortak aday üzerine eşli onarım

Canonical `c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e`; izole dev aday `0fd1a8f3b2d9bc984e03b9485e1b73cecf26ff827bdbaee86c96c26610c50f1e`. Aynı eski G10 Çelik Siper `gold_burst` değil. Önceki exact V320 deneyi ayrı kayıt; bu koşu aynı ortak oyun temelinde yeni RED/GREEN.

- Ortak adayda 4 tok altın kubbe varken 10×16 CSS px gövde örneğinde maksimum bileşik alfa 206/255; gövdeye görsel örtü güçlü. Kesilen bölüm yalnız Altın Nöbet'in mevcut kalkan görselinin alfası. Yoğun adayda 108–109/255, %55'ten fazla pikseller 160→0. Var olan kenar/kırılma görünümleri korundu, yeni desen veya sahte efekt yok. Bir kaynak bölgesi değişti ve geri çıkarma byte-byte canonical eşit.
- 740×360 ve 800×360, iki takım, 4×145=580 eş kontrollü savaş adımı. HP, iyileştirme, emilim, zaman, RNG, portal, kubbe sayısı, atlas örneği, çizim geometrisi aynı. 740×360 ayrı tek altın ve tek Ayaz mavi, ek 290 eş adım; alfası ve çatlak/kırılma atlas kareleri 8–15 birebir. Kalabalık örnekte çatlak değil oluşma, bekleme ve kırılma gözlendi. Sekiz gerçek kırpım gözle onaylandı; fiziksel/GL, FPS ve canlı açık.
- Bu birleştirilmemiş QA aday kaydı; entegrasyon sahibine ayrı aktarılmıştır. Geri dönüş için bu tek adımı uygulama. Oyun dosyasını yayınlamadı.

`python g10-canonical-patch.py canonical.html candidate.html`; `G10_MODES=stock python g10-domecluster-verify.py [HTML] [out]` iki kez; `G10_MODES=single,blue QUICK=1 python g10-domecluster-controls.py [HTML] [ctrlout]` iki kez; `python g10-canonical-compare.py red green ctrl-red ctrl-green`. Chromium yolu `CHROMIUM` değişkeniyle.
[Özel Drive görseli](https://drive.google.com/file/d/1oT66ATPPFoU2nFiUWDW0bRCcO2RvMvwg/view) SHA256 `a72ab1f3971cb1aff72910b137c5f0711cea0f999c003bc6fbb2916c1ace7f65` geri okundu.
