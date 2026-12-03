# V310 05E · Ödüllü reklam denetimi ve açık engel

- Aktif taban `dfdd910fb22aa2c4c17cce3837d7def95533b452`, oyun HTML SHA256 `a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf`.
- Mevcut Android Gradle bağımlılıklarında Play uygulama güncelleme kütüphanesi var; reklam SDK'sı yok. Android manifest ve Java köprüsünde ödüllü reklam bağlayıcısı / yapılandırması saptanmadı. Aktif oyun kaynağındaki normale bağlı sandık sayacı ve sandık odası yerel Chromium'da çalışıyor; ödüllü reklam düğmesi ya da reklam tamamlanınca −30 dakika işlevi yok.
- **Açık:** Reklam sağlayıcısı ve Android test ortamı olmadan gerçek video/ödül tamamlanması doğrulanmadı. Test için üretim reklam kimliği gerekli değildir; üretim açılışı için seçilen sağlayıcının uygulama ve ödüllü reklam birimi yapılandırması gerekir. APK/AAB adımı listede en sonda kalır. Reklam izlemeden süreyi düşüren veya başarıyı taklit eden buton eklenmedi.
- Bitirme ölçütü: Resmî test reklamıyla gerçek Android geri çağrısı; yalnız başarıda seçili sandıktan en çok 30 dakika, iptal/başarısızlık/çift bildirimde ek indirim yok; yeniden açınca kalan süre aynı. Normal sayaç süresi ve mevcut ödül dengesi korunur.
