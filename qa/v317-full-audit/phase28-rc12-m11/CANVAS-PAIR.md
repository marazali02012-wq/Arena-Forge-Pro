# RC1.2 · M11 Dövüş Ustası: karşı saldırı hedefi

- Kaynak: `40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e` (92.541.377 B), yayın referansı `2a8a3767a2113ee4b35483c781817e3f665e5a01`. Aday: `21a2da4fcb61565f00d2e212610a2bdfd228b376a5b5cad90ea49df51077a99b`, izole +25 B. Bu commit oyun dosyasını değiştirmez.
- Chromium Canvas: 740×360 ve 800×360, iki takım, üç koridor, üç senaryo; toplam 36 eski/yeni çift. Kaynaktan alınan gerçek hedefleyici, zamanlı olay ve karşı saldırı çizicisi kullanıldı. Konum ve hasar kaydı kontrollü adaptör; tam oyun veya doğal maç değil.
- İlk yakın hedef kaybolduğunda başka yakın hedef yoksa 12/12 yanlış menzilli hedef ve efekt kaldırıldı. Yakın alternatif varsa 12/12 efekt ve aynı nominal 16 hasar doğru yakın hedefe taşındı. İlk yakın hedef yaşıyorsa 12/12 kayıt, efekt sınırları ve piksel sayıları aynı.
- Ham JSON SHA-256 `0ab48315898f0f76bca1e942786d83decd9b8ae9b385f87ecb708f98de01739b`. Önceki iki tam HTML açılışı tarayıcı çökmesiyle ilk satırdan önce sonlandı; kök neden bilinmiyor. Bu küçük Canvas koşusu söz konusu engeli kapatmaz.
- **TEST BEKLİYOR:** tam savaşta gerçek HP, poz geçişi ve performans. Fiziksel Android, entegrasyon ve yayın onayı yok.
