# C04 | Android derleme ortamı ve Fragment denemesi

- Gradle 8.13 arşivi deponun sabit SHA256'sıyla; Platform 36 rev.2 ve Build Tools 36.0.0 arşivleri Google SDK dizinindeki özetleriyle eşleşti. Gradle 8.13 yazılabilir kendi önbelleğinde çalıştı; yerel android.jar API 36 ve aapt2 sürümü doğrulandı. Android komut satırı aracı kuruldu; paket kurulum komutu yazılamayan sistem yolunda durduğu için doğrulanmış resmi SDK arşivleri doğrudan çalışma alanına açıldı.
- Ayrı deneme kopyasına doğrulanan V317 aday HTML (SHA256 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc) ve Git blob'ları tek tek eşleştirilen Java/Android kaynakları alındı. Sadece laboratuvar kopyasında Fragment 1.2.1 eklendi. Gradle sürüm dosyası güncellenmedi: olası APK yalnız debug denemesidir, V317 teslimatı değildir.
- Fragment 1.2.1'in gerçek [Google Maven POM'u](https://dl.google.com/dl/android/maven2/androidx/fragment/fragment/1.2.1/fragment-1.2.1.pom) okunabildi. Fragment yükseltmesi activity ve lifecycle kitaplıklarına da etki edebilir; cihaz testi olmadan onaylanmaz.
- RED: Android bağımlılık kontrolü ilk koşuda Gradle eklentisini çözemedi. Sonraki koşu eklentiyi yükledi ancak varsayılan Android kullanıcı dizini salt okunur çıktı. Deneme kopyasında kullanıcı dizini ayrıldı; bu kez Gradle'ın Maven bağlantısı reddedildi. Gradle'ın “BUILD SUCCESSFUL” satırına rağmen bağımlılık “FAILED” olduğu için APK adımı çalıştırılmadı. Yeniden deneme yerel yazılabilir SDK/Android ayar dizinleriyle başlatıldı; bu kayıt anında kabul edilen APK yoktu.
- Kabul: hem çözülen Fragment sürümünü hem başarısız bağımlılık olmadığını doğrula, ardından debug APK derle ve Android açılışını test et. Play güncelleme akışının gerçek testi yetkili bir test kanalında ayrı kalır. Ana dal, oyun kodu ve Play değiştirilmedi.

## Yeniden deneme sonucu
- Gerçek Android Gradle projesinin releaseRuntimeClasspath çözümü geçti. Gradle iki geçişli yolu da gösterdi; Fragment 1.0.0 talebi 1.2.1 olarak çözüldü ve app-update 2.1.0 kaldı. Kanıt: fragment-resolution.txt.
- Ayrı debug derleme komutu başladı. Bu ekleme aşamasında APK veya cihaz testi doğrulanmadı. Play değişmedi.
