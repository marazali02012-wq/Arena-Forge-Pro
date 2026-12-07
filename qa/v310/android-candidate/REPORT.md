# V310 Android paket doğrulaması

Ayrı aday dalı: `release-candidate/v310-android`, paket tarifi ve V310 test etiketi commit'i `8754bba0034f0fe510edd43464a4b8d952efa7f0`. Oyun `a24d8a58a3a4f95d64edae083f2ee4e5c6e886a2`; tamamlanan [18 yerel maç](../nine-mode-engine/REPORT.md) ayrı Chromium kanıtıdır. Paketlemede test oyununa yalnız iki sürüm işareti 309→310 değişti. Sürüm işareti geri çevrilince kaynak baytları aynı.

## Yerel derleme

Gradle 8.13 SHA doğrulandı. Temurin JDK 17 ve Google Android SDK 36 ile `:app:assembleDebug :app:bundleRelease` geçti; 83 görev. İlk yerel denemelerde salt okunur Java kullanıcı dizini, tam olmayan Java kurulumu ve Java'nın varsayılan sertifika deposu/proxy ayarları giderildi; oyun/SDK bağımlılığı değiştirilmedi. İlk hosted CI koşusu `sdkmanager` yokken durdu; ayrı resmi SDK kurulum adımı eklendi. İlk yerel paket denetiminde Android 36 aapt2'nin yeni `minSdkVersion` alanı ve eski debug başlatıcı etiketi yakalandı; test etiketi ve doğrulayıcı düzeltilip yeniden derlendi.

- V310 test APK: `com.arenaforgepro.game.v310test`, hata ayıklama imzası doğrulandı; zipalign ve CRC geçti. Play'deki mevcut paketin yerine geçmez.
- V310 imzasız AAB: `com.arenaforgepro.game`, bundletool validate geçti, paket ve Google giriş geri dönüş şeması korunuyor. İmzalı yayın dosyası değildir.
- İki pakette aynı HTML SHA-256 `2bbfed09642e5a62271b62f50a27698de9534a6eef1d9696730562fb2a5d5151`, hedef API 36, minimum API 24, yerel .so yok. Ayrıntı [verification.json](verification.json).
- Eski `androidx.fragment:fragment` 1.0.0 çıktıda mevcut; bu paket doğrulaması Play SDK denetimi veya onayı değildir. Yayından önce Console uyarıları ve en yüksek yüklenmiş sürüm kodu kontrol edilmeli.
- Yerel doğrulamada fiziksel Android, Google girişi ve canlı maç oynanmadı. Hosted emülatör açılış testi ayrı. Play'e yükleme, canlı yayın, üretim dalı değişikliği ve ana dala birleştirme yapılmadı.
