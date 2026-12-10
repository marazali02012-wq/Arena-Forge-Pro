# G09 — Orta/alt koridor eşzamanlı portal hasar sayıları

Exact V320 yerel Canvas, 740×360 ve 800×360, iki takım portalı. 12 gerçek saldırgan orta ve alt koridora eş zamanlı yerleştirildi, diğer üç aktör üst şeritte kontrol; oyun motoru kendi saldırılarını/hasarını üretir. Bu önceki üst koridor çalışmasının tekrarı değil. Doğal tam maç veya cihaz testi değil.

432 motor adımı (108×4). Her senaryoda 49 gerçek portal isabeti, maçın ortak portal canıyla birebir eşleşen 26.789 (müttefik saldırı) ve 27.104 (rakip saldırı) gerçek hasar. Tek karede 3–4 gerçek eşzamanlı olay ve en fazla 9 görünür sayı. Toplam 2.430 Canvas yazı çizimi (ayrı saldırı sayısı değildir); çizgi kalınlığı dahil sayılar arası çakışma ve ekran dışı kırpılma 0. Dört yüksek yoğunluklu gerçek kare gözle incelendi. Var olan yerleştirici korundu; kaynak, denge, etiket/kılavuz ve hasar davranışı değişmedi. Çizerin olağan görsel kapasite sınırında saklayabileceği sayılar, diğer arayüz örtüşmeleri, gerçek WebGL/telefon ayrı kalır.

`CHROMIUM=… python g09-dual-verify.py v320.html g09-dual-stock`, ardından `python g09-dual-compare.py g09-dual-stock`.
[Özel Drive görseli](https://drive.google.com/file/d/1H7ndfHCwgm04gGlgZ-dF_bsTdwaXwd1d/view) SHA256 `6cd4a2ce68e47c5337c1785f8e370710dc2fe59423553b5ae43bc99b08145099`.
