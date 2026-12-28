# Arena Forge Pro 3.60.348: imzasız AAB

- Android kabuğu `8477f062` (331 ile aynı Java, manifest ve kaynaklar). Değişen yalnız oyun HTML'i, sürüm numarası ve 330/331'de kullanılan bağımlılık satırları.
- Oyun HTML'i: Arena-Forge-Pro2 `qa/v334-gorunum`, SHA-256 `0e31354fe17ba44ffeabd614a714884aec02b720c88b6b4c336acd8394a7cc7c`.
- Derleme: SDK 36, build-tools 36.0.0, AGP 8.13.2, Gradle 8.13, JDK 21. Komut: `./gradlew --no-daemon :app:bundleRelease :app:assembleDebug`.
- AAB `ArenaForgePro-3.60.348-IMZASIZ.aab`, 28.374.474 bayt, SHA-256 `6b5fac53209e875776b431c7357875ba9918488b06f3cf83e6f472ed1abe6999`.
- Test APK `ArenaForgePro-3.60.348-TEST.apk`, 30.138.496 bayt, SHA-256 `d486704fe77129417f8f7ddb16fb82b07bb6bda59dcc7bdd454b0be340638bd2`. Hata ayıklama anahtarıyla imzalı, paket adı `com.arenaforgepro.game.v348test`; kurulu oyunun yanına kurulur. Play'e yüklenmez.
- İkili dosyalar bu depoda `.gitignore` ile dışarıda; Arena-Forge-Pro2 `qa/v348-teslim/android/` içinde.

| Kontrol | Durum |
|---|---|
| Gradle release derlemesi (lintVital dahil) | PASS |
| bundletool 1.18.2 validate, ZIP CRC | PASS |
| Gömülü HTML özeti | PASS, 348 oyuncu dosyası |
| Paket com.arenaforgepro.game, 3.60.348, kod 348, hedef 36, en düşük 24 | PASS |
| AAB'de imza yok | PASS |
| Satışlar kapalı (`GROWTH_SALES`, `RELEASE_ENABLED` false) | PASS |
| Emülatör, gerçek telefon, Google girişi, satın alma, imza, Play yüklemesi | NOT RUN |
