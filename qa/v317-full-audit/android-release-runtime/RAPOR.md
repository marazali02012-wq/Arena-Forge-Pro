# C04 · V317 release bağımlılık denetimi (paket üretmeden)

9 Aralık 2026: Yerel V317 sarmalayıcı kopyası; sürüm kodu 317, Android SDK 36, gömülü kaynak SHA256 1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2. Çevrimdışı Gradle iki görevi geçti. Önceden doğrulanmış yerel Maven 44 dosyanın SHA256'sı tekrar geçti.

- releaseRuntimeClasspath üzerinden yalnız liste değil, 22 gerçek AAR/JAR dosyası açılarak SHA256 ölçüldü.
- Fragment 1.0.0 transitif talebi 1.2.1'e yükseldi; gerçek grafikte yalnız 1.2.1 dosyası var. Play App Update 2.1.0 aynı kaldı.
- Test yerel kopyadaki açık Fragment 1.2.1 satırına bağlı. Ana dal, recovery Android üretim dosyaları, sürüm, APK ve oyun varlıkları değiştirilmedi. Çözüm kayıtlıdır; üretim yapısına kendiliğinden geçmiş değildir.
- Kullanım: doğrulanan yerel kopyada `gradle --offline -I /yol/probe.init.gradle :app:v317InspectReleaseRuntime :app:dependencyInsight --configuration releaseRuntimeClasspath --dependency androidx.fragment:fragment`.
- Bu, üretim bağımlılık provasıdır; AAB üretimi, uygulama açılışı, gerçek cihaz kabulü veya Play yayını değildir.
