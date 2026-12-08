# C04 | Fragment 1.2.1 Android debug doğrulaması

- Gradle, Fragment 1.0.0 yerine 1.2.1 seçti (041982e); Play güncelleme bağımlılığı korundu.
- Yerelde tam Corretto 21 JDK indirildi, üretici SHA256 özeti ve javac 21.0.13.1 doğrulandı. Maven ağ erişimi ortam politikası tarafından durduruldu. Çevrimdışı ayrı koşu artık Gradle Java ön derleme adımına ulaştı; checkDebugAarMetadata, app-update ve Fragment dahil AAR'lar yerel önbellekte bulunmadığından başarısız. Yerel APK oluşmadı.
- İzole CI akışı sadece recovery/v317-full-audit dalında kendi workflow dosyası değişince tetiklenir. Fragment sürümünü yalnız runner çalışma kopyasında değiştirir. Eski depo varlıklarıyla debug derlemesi, bağımlılık çözümü ve gömülü HTML'nin byte eşitliği denetlenir. APK ve AAB yayınlanmaz; yalnız denetim kayıtları yüklenir. Bu koşu V317 paket kabulü değildir.
- Fiziksel cihaz açılışı ve gerçek Play içi güncelleme ayrıca açık. Geri alma: bu QA commit'ini revert et. Oyun ve yayın ayarları değişmedi.
