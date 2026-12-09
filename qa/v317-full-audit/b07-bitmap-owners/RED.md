# V317 · İkinci çizim önbelleğinin gerçek menü kaçağı (RED)

V317 7c745e69… yerel Chromium 800×360: iki doğal Doruk zaferi, ilkinde görünen Tekrar Oyna, ikincisinden sonra görünen DEVAM ile sonuçtan mod ekranına dönüş. Altı HD şeridi açık kaldı: 25.165.824 bayt oluşturuldu, 12.582.912 bayt açıkça serbest bırakıldı, bekleyen iş yok; DEVAM öncesi ve sonrası fark 12.582.912 bayt. Bu bitmap RGBA hesabı, toplam cihaz RAM'i değildir. Ayrı saldırı bitmap'leri ilk Tekrar Oyna'da gerçekten kapanıyor.

Kök neden: HD şeritlerin `hdImgsLive` kümesi, süreyi ancak yeni bir HD şerit çizildiğinde denetliyor. Mevcut maç çıkışı `afBatchBitmapPool` temizlerken bu ikinci kümeyi temizlemiyor. Bekleyen eski bitmap'e yalnız boyutla kimlik atamak da aynı boyutla yeniden girişte yanlış: iş kimliğinin de doğrulanması gerekiyor.

Kapsam: Bu commit yalnız RED test kanıtıdır. Yama adayının async yarış testleri ve gerçek menü/yeniden giriş testi ayrı yürütülüyor. Sağlam görüntü boyutlarını küçültme, canlı ve Play'e yazma veya fiziksel RAM sonucu çıkarma yok.
