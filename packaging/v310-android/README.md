# Arena Forge Pro V310 Android adayı

Kaynak: dokuz mod × iki grafik ayarında doğrulanmış oyun, test HEAD `a24d8a58a3a4f95d64edae083f2ee4e5c6e886a2`. APK/AAB paketlemesinden önce HTML'de yalnız başlık ve sürüm meta etiketi 309→310 değişir. Oyun, test fikstürleri, görseller, ağ protokolü ve Android kimlikleri yeniden yazılmaz.

- Test APK: `com.arenaforgepro.game.v310test`, mevcut Play kurulumunun üzerine yazmaz.
- AAB: `com.arenaforgepro.game`, API 36 hedef, minimum 24. `IMZASIZ` dosyası Play'e yüklenmez.
- Bu dal Actions çıktısı üretir; yayın veya otomatik Play gönderimi yoktur. Play'e geçmeden Console'daki en yüksek sürüm kodunu ve yükleme sertifikasını doğrula. İmzalı dosya yalnız mevcut sertifikayla eşleşen yapılandırılmış anahtarla ve emülatör açılış testi geçince oluşur.
- [Motor testi sonuçları](../../qa/v310/nine-mode-engine/REPORT.md). Fiziksel Android, gerçek hesap ve 2'ye 2 Kolosus ayrı kabul testleridir.
- Geri dönüş: bu izole dalı kullanma; ürün ve test dalları değişmez. Eski paket yeniden adlandırılarak kullanılmaz.

İlk CI turunda exact kaynak doğrulandı; runner’da `sdkmanager` olmadığından derleme başlamadı. Ayrı adımda SHA-256 doğrulanan resmi Android SDK komut araçları kuruluyor.
