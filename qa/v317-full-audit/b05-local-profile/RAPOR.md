# V317 B05 | Misafir ve hesapların yerel kayıt ayrımı

- Dal: recovery/v317-full-audit. Kaynak kaydı: 1af764e031287904d053cc0ed4a78774aa9624d4.
- Oyun adayının SHA256 değeri: 7897faa621ea22cabbeb1c8410ca0650a975fefd79616cad02ee1e02afaa47d0.
- Yöntem: oyun adayının gerçek hesap ve yerel kayıt betikleri, Chromium'da 740×360 ve 800×360. Deneme kimlikleri ve yerel kayıtlar sentetik; Google/Supabase ağına bağlantı yok. Tam oyun veya fiziksel cihaz testi değil.
- Sonuç: 22/22. Yeni A ve B hesapları, misafir kopyasını reddedince 250 kredi ve seviye 1 ile açıldı. A ve B ayrı ilerlemelerini geri aldı; çıkışta misafir 917 kredi/seviye 8 ile geri geldi. B'nin aktif kaydı yokken kendi yedeğinden kurtarıldı. Açıkça onaylanan C kopyası, C'de yapılan değişiklikten sonra misafir kaydını değiştirmedi.
- Oyun kodu değiştirilmedi. profile-test.py ve result.json testin tekrarı için saklandı. Ayrı görsel değişiklik veya tam oyun görüntüsü yok.
- Açık: buluta yedekle/geri yükle işleminin ve bağlantı kopmasının izole testi; gerçek Google/Android ve canlı eşitleme kabulü. Play ve canlı değiştirilmedi.
