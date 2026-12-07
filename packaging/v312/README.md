# V312 temiz sürüm adayı

Yayındaki Play sürümü veya sunucu burada değiştirilmez. Çıktı rekonstrüksiyonu V310 kaynağından doğrulanmış V311 savaş düzeltmelerini sırayla uygulayıp yeni sürüm kodu **312**, sürüm adı **3.60.312** üretir. Kaynak veya son oyun HTML özeti farklıysa derleme durur.

Bu aday önceki test dalındaki mezar taşı, açılış geçişi, yürüyüş/temas, kalabalık savaş yazıları, bot ve 2B kol çizimi çalışmalarını birleştirir. FBX eklenmedi. Her oyun modunu tamamlayan tarayıcı testleri ve Android emülatör açılışı ayrı iş olarak çalışır. Bu kontroller telefon FPS'i, canlı iki cihaz eşleşmesi veya her olası hata için onay değildir.

`IMZASIZ.aab` yalnızca Play yükleme anahtarıyla imzalanmak içindir. `TEST.apk` ayrı paket adına sahip ve doğrudan test için. AAB yapısı, ZIP CRC, manifest sürümü, gerçek paket adı, APK imzası ve ikisindeki HTML baytları doğrulanır. `SHA256SUMS` indirmeyi doğrular. Üretim imzalama anahtarı veya Play kimlik bilgisi kullanılmaz.
