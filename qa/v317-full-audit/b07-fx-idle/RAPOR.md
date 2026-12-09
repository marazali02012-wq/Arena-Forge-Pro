# B07 · Menüde özel yetenek görsellerinin yaşam döngüsü

Önceki sürümde çizime giren yetenek şeritleri gerçek Devam sonrasında bir dakika boyunca uygulama dizisinde kalıyordu. Yeni yerel aday 12 saniyelik mevcut boşta kalma sınırını kullanır; sadece ana menü görünürken, savaş/sonuç/VS açık değilken referansları kaldırır. Hızlı tekrar ve aktif savaşta hazır kaynak korunur. 800×800 kaynak WebP, etki, animasyon ve süreler değişmedi.

Yerel Chromium 740×360 ve 800×360 doğal Doruk maçları: iki boyutta da iki zafer, Tekrar Oyna'da hazır şeritler korunur, gerçek Devam'dan 13,2 sn sonra 5→0. İlk iki maç boyunca test edilen 18 + 25 yeteneğin ilk çizim çağrısında kaynak çizildi. Her iki doğal üçüncü maçta beklenen olay tetiklenmedi, tam doğal test çıkışı 1; üçüncü maç başarılı sayılmadı.

Ayrı kontrollü gerçek oyun testi, yalnız tanı için Orman Okçusu etkisini oyunun normal çizim yolunda tetikler. Normal teyitli çıkış, hızlı geri giriş ve zamanlayıcı çalıştığında aktif savaş: aynı resim korunur. Gerçek çıkıştan 13,2 sn sonra referans eski adayda kaldı (beklenen RED), yeni adayda her iki ekran boyutunda yok. Soğuk girişte aynı WebP yeniden yüklendi; 350 ms ön hazırlıkla gerçek ilk çizim çağrısında çizildi. İki tarayıcı testi çıkış 0, sayfa hatası yok. Bu kontrol bütün 34 efektin veya fiziksel cihazın kabulü değildir.

Girdi 0ba71ffa… → 2ec02331… . Bu gözlem görüntü referansını ölçer, toplam RAM tasarrufunu değil. B07/H16 açık; canlı, ana dal, Play, AAB yok. Geri dönüş: yalnız bu SHA korumalı adımı atla.
