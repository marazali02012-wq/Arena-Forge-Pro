# V320: Canvas / SwiftShader WebGL, dört eşli kontrollü ölçüm
Exact HTML SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Aynı seed, 24 birim, 3 koridor, iki takım, 6 ısınma + 24 sabit oyun saati çizimi. 740×360 ve 800×360, DPR 1 giriş / 1.5 oyun tuvali. Dış istekler kapalı. Yalnız test kopyası Canvas'ı zorlar veya SwiftShader için mevcut yazılımsal GL reddinden geçer; ürün kuralı değiştirilmedi. Canlı/Play dosyası yok.

| CSS boyutu | Yol | Sahne hazır (ms) | Draw medyan/p95 (ms) | Renderer RSS KiB, son örnek | Renderer / GPU CPU ms, kısa örnek |
| --- | --- | ---: | ---: | ---: | ---: |
| 740×360 | Canvas | 709.7 | 1.9 / 10.8 | 570204 | 70 / 50 |
| 740×360 | SwiftShader GL | 1438.1 | 1.7 / 7.9 | 547108 | 50 / 50 |
| 800×360 | SwiftShader GL | 1080.2 | 5.3 / 14.0 | 547856 | 110 / 110 |
| 800×360 | Canvas | 672.9 | 3.9 / 14.9 | 575692 | 100 / 170 |

Canvas iki ölçümde 0 GL draw call; GL iki ölçümde 72 draw call ve sıfır olmayan flush. 96 çizimde mod değişmedi, testin yakaladığı çizim/sayfa hatası yok. Kısa sabit-adım draw süreleri GPU sunum FPS’i değildir; CPU değerleri süreç sayaç farkı, RSS tek örnek ve paylaşılan sayfaları içerebilir. Bu sayılar cihaz optimizasyonu veya bellek sızıntısı kanıtı değil. Az örnek, bulut yükü ve yazılım GL nedeniyle iki yol arasında hız sıralaması yapılmadı.

Ön 740 Canvas ekran resmi gözle kontrol edildi: devler sık dizilimde yan birimleri örtüyor, görsel kabul yok. GL compositor ekran resmi ön koşuda zaman aşımına uğradı; başarılı dört satır bu yan etkiden ayrıldı ve mekanik/tam maç olarak sunulmadı. Fiziksel Realme C55, WebView/gerçek GPU, uzun maç/GC ve yamalı adayın gerçek ortam karşılaştırması açık.

Yeniden üretim: Ubuntu/Python Playwright ve Chromium; `CHROMIUM=/path/to/chromium python bench-fixed.py v320.html out`. Dört satıra ait ham dosya `renderer-v320.json`. Kullanılan görsel V320 exact kaynak üretimi önceki QA yamalarında kayıtlı.
