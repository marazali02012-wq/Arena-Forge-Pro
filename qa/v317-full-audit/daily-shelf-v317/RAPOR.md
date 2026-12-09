# V317 · Günlük minyon teklifleri ayrı sekmede

Günlük minyon teklifleri Öne Çıkanlar'dan çıkarıldı; Mağaza > Günlük Teklifler bölümünde özgün 3 kart, fiyat, parça miktarı ve günlük yenilenme göstergesi aynen bulunuyor. Öne Çıkanlar'da ücretsiz günlük hediyenin ve vitrin kartlarının üstü açıldı. Yeni sekme yalnız mevcut teklif üreticisini çağırır; dağıtım, zaman, satın alma, ekonomi veya ödeme ayarları değişmedi.

740×360 ve 800×360 yerel Chromium dokunma testi: eski Öne Çıkanlar 3, yeni Öne Çıkanlar 0 günlük teklif; yeni sekmede aynı 3 teklif/fiyat/aksiyon; altı sekmenin tamamı dokunulabilir ve geri geçiş çalışır. Google Play ödeme sistemi kapalı kaldı. [Önizleme](ONIZLEME.webp) ve [ölçümler](SONUC.json). Canlı yayın, gerçek ödeme veya fiziksel cihaz testi yapılmadı.

Tekrar: python apply.py ONCEKI.html ADAY.html; CHROMIUM=... EXPECT_STYLE=0 python verify.py ONCEKI.html base; CHROMIUM=... python verify.py ADAY.html clean; python collect.py. Girdi SHA256 c03acdf63f1ae2675e433aa59f57e84701a6236f214450d86796632cb791d668. Yama uygulanmazsa eski yerleşim kalır.

Çıktı SHA256 86f3f2555d83e9714d3f3cb2b1d65293e8040dbe1d8b12b09b9adfe5ea8c3490.
