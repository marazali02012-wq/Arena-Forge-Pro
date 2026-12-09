# Q06 + B07 · Tek geri alınabilir V317 test adayı

- Kaynaklar: ortak 920f72f, son savaş 18f77ce, son yeniden oynatma belleği 5b3ae686. Her yandaki altı kaynak değişikliği ayrı, kesişme yok. Dosyalar SHA256 ile sabit, iki uygulama sırası aynı; bileşenlerden biri çıkarılınca diğer aday bayt bayt geri geliyor. Görsel varlık satırı değişmedi.
- Birleşik SHA256: `488f27a7c6956699b9785b4e1b90e04a7076f62c101736207859954965336602`.
- 740×360/800×360: 24 kontrollü hasar örneği tekil Q06 ile aynı; gerçek HP kaybı olmadan sahte sarsılma yok. Node ayrı iki takımda Alize'nin ek çizim kaydırması sıfır ve normal kılıçlı sınır içinde.
- 18 kontrollü mod koşusunda boss hareket koordinatları, normal/özel isabet, can ve sonuç eski Q06 ile aynı. Sky 740'ta üç karede görsel yürüyüş harmanı farklı; tüm doğal yürüyüşler kabul edilmiş değil.
- İki doğal Doruk 1. kat maçında gerçek “Tekrar Oyna”: her iki koşu +244 kredi ve yalnız bir kat ilerledi, kupa aynı. Bellekteki kullanılabilir saldırı atlası tahmini 5.982.912 / 4.903.488 bayttan 0'a indi. Bu sayaç toplam RAM veya fiziksel cihaz FPS ölçümü değildir.
- Yeni AAB veya yayın yok. Fiziksel telefon, gerçek çevrim içi ve dokuz doğal mod birleşik regresyonu açık.

Yerel üretim: `python assemble.py <920f72f HTML> <18f77ce HTML> <5b3ae686 HTML> candidate.html`.
Test: komşu Q06/B07 QA dizinleri ve Playwright/Chromium ile `bash run.sh`; ayrıca `node ../q06-boss-contact/audit.cjs candidate.html boss` (çıkış kodu `boss.exit`), `node guard.cjs candidate.html`, `python collect.py`. Kontrol karşılaştırması için eski QA'nın üretilmiş ham sonuçları gerekir.
