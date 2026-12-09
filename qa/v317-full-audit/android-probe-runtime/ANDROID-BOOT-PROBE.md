# Android 11 doğrulanmış sistem açılışı ve APK denetimi

APK SHA256 ca09805400627e57672a745e2fc94dbc3c65ab4cd063cba88f349bd9e9ae9fd6; gömülü V317 HTML 1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2. Oyun veya APK değişmedi.

- Yazılım emülatörü iki kez sys.boot_completed=1 döndürdü: ilk 300619 ms, kalıcı test diskiyle ikinci 223031 ms. API 30, WebView 83.0.4103.120. Bunlar cihaz performansı değil.
- İlk iki APK kontrolü kurulumdan önce durdu: `svc data disable` gerçek phone servisini bulamadı; buna rağmen paket yöneticisi android.hardware.telephony ve .gsm ilan ediyor. Gerçek servisin yokluğunu PM özellik etiketiyle kanıtlama yaklaşımı reddedildi. Henüz V317 uygulama başarısı veya hatası değil.
- Yeni test uçak modu + Wi-Fi + aktif ağ gözlemini ayrı kaydeder. Çevrimdışı olma kanıtı yoksa böyle etiketlenmez; APK kurulumuna yine devam edilir. Kabuk sözdizimi ve çevrimdışı/aktif ağ/radyo açık örneklerinde sınıflandırma 3/3 geçti; yeniden Android testi sürüyor.
- Başarısızlıkta eski kaynak korunur. Bu adım yayın, AAB, canlı ve fiziksel cihaz kabulü değildir.
