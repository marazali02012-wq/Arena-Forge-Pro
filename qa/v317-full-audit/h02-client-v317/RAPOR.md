# H02 · Gerçek V317 istemcisiyle yerel iki oturum, aynı odaya dönüş

- Exact V317 istemci SHA256 `54025e57e5bb647e29f7d74cfe2e37bba028cfa68120193c437afae3aac438e4`. Önceki B02 istemci yamaları bu HTML'de zaten 8/8 vardı; yeniden uygulanmadı. Tam sunucu adayı `da5b0381bff5d96b44f5728d2d949c651ed50fd2eda07f6161109818f1654c9d`; testte yalnız 127.0.0.1 dinler. Özel sunucu kodu bu depoya eklenmedi.
- İki ayrı Chromium oturumu, 740×360 ve 800×360. Test aynı oyun kuyruk işleyicisini çağırır, normal menünün bu aşaması kapsam dışıdır. WebSocket yönlendirmesi sadece test sırasında loopback'e yapılır; diğer ağ kapalı. Hesap ve SQL makbuzu yerel fixture; Google/Supabase canlı değil. İlk denemeler eğitim yönlendirmesi, yalıtım ve test başlatıcısı ayarı yüzünden başarısızdı; oyun kusuru olarak sayılmadı.
- İki koltuk aynı odaya girdi, bot yok. İkinci bağlantı testte kapatıldı; aynı oturum aynı odaya/koltuğa döndü. Koltuk 2 mevcut çıkış düğmesinden pes etti. Koltuk 1 hükmen bir zafer ve tek kupa makbuzu; 100 → 125. Koltuk 2 tek yetkili düşüş, 100 → 80; kredi ödülü yok. Yerel sunucu tek SQL çağrısı istedi; iki cihaz aynı işlem kimliğini birer kez kaydetti. [Görseller](KANIT.webp) · [Koşu verileri](SONUC.json).
- Açık: Pes edenin yerel mağlubiyet istatistiği bu koşuda artmadı; ayrı inceleme gerekir. Tam süreli doğal maç, maç sonuna yakın istemci kopması, gerçek SQL kalıcılığı, Android ve canlı koşu bu sonuçla tamamlanmış değildir. Oyuna, Play'e ve canlı sunucuya değişiklik yapılmadı.
- Tekrar: Önceki H02 tam WebSocket raporundaki özel sunucu ve mevcut yerel sahte Supabase karşılığıyla aynı süreç ortamında sunucuyu 127.0.0.1:27861 üzerinde başlat; ardından `CHROMIUM=/path/to/chromium python verify.py V317.html`. `verify-existing.py V317.html QA_KLASORU` sekiz istemci değişikliğinin varlığını kontrol eder.

## Ana üs kupa göstergesi, RED → GREEN

Pes edenin makbuzu başarıyla kaydedildiği anda stok istemcide profil 80, yeni ana üs 100 gösteriyordu. Klasik DOM sayaçları güncelleniyor ancak yeni ana üs ayrı shadow root içinde ve mevcut 2 saniyelik yenilemeyi bekliyordu. Var olan ana üs yenileyicisi, başarıyla yazılan makbuzun mevcut kupa değişikliği olayına bağlandı. Yeni veri yazımı, yeni sayaç veya düzen değişikliği yok.

[Önce/sonra](KUPA-ONCE-SONRA.webp) ve [iki koşu](SONUC.json): 100 → 80 ana üs değerinin makbuz anında değiştiği, her koşuda aynı odaya/koltuğa dönüş, karşı uçta 100 → 125, tek kayıt isteği ve pes edenin ödülsüz kaldığı doğrulandı. Yama SHA256 `76f12576e9a98ad276d4dd9222a79705113564c778b3e72c7c51adb5c4153bb3`. Geri dönüş: yalnız `apply.py` adımını atla.

A/B: `python apply.py V317.html candidate.html`; ayrı yerel sunucu süreçleriyle `QA_VARIANT=stock CHROMIUM=… python verify.py V317.html` ve `QA_VARIANT=fixed CHROMIUM=… python verify.py candidate.html`. Stok 80 kaydedip 100 gösterdiği için RED; aday 80'i anında gösterdiği için GREEN. Pes mağlubiyet istatistiği ayrıca açık.
