# Arena Forge Pro 3.60.349: imzasız AAB

- Android kabuğu `8477f062` (331 ile aynı Java, manifest ve kaynaklar). Değişen yalnız oyun HTML'i, sürüm numarası ve 330/331'de kullanılan bağımlılık satırları.
- Oyun HTML'i: Arena-Forge-Pro2 `qa/v334-gorunum`, SHA-256 `0e83ef4b7e18fd6fbcebba7ba1ec002f47c91c74c6a6edfdd6c0c2329c8294d1`.
- Derleme: SDK 36, build-tools 36.0.0, AGP 8.13.2, Gradle 8.13, JDK 21. Komut: `./gradlew --no-daemon :app:bundleRelease :app:assembleDebug`.
- AAB `ArenaForgePro-3.60.349-IMZASIZ.aab`, 28.183.554 bayt, SHA-256 `4c82e00732b05239606b339b1c6cac7453471b28c2783ddf0207eaac96b302e7`.
- Test APK `ArenaForgePro-3.60.349-TEST.apk`, 29.948.412 bayt, SHA-256 `b38ca0aa31d2159f0f348f64af4d9af121bff59a13ecc1996a8e1185356db986`. Hata ayıklama anahtarıyla imzalı, paket adı `com.arenaforgepro.game.v349test`; kurulu oyunun yanına kurulur. Play'e yüklenmez.
- İkili dosyalar bu depoda `.gitignore` ile dışarıda; Arena-Forge-Pro2 `qa/v349-teslim/android/` içinde.

| Kontrol | Durum |
|---|---|
| Gradle release derlemesi (lintVital dahil) | PASS |
| bundletool 1.18.2 validate, ZIP CRC | PASS |
| Gömülü HTML özeti | PASS, 349 oyuncu dosyası |
| Paket com.arenaforgepro.game, 3.60.349, kod 349, hedef 36, en düşük 24 | PASS |
| AAB'de imza yok | PASS |
| Satışlar kapalı (`GROWTH_SALES`, `RELEASE_ENABLED` false) | PASS |
| Emülatör, gerçek telefon, Google girişi, satın alma, imza, Play yüklemesi | NOT RUN |
