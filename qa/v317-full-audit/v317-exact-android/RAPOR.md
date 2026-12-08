# Gerçek V317 Android: ayrılmış açılış koşusu

- Eski V309 debug denemesi, düzeltilmiş perde kontrolüyle [48113385334](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48113385334) teknik olarak geçti; V317 sonucu değildir.
- Yeni CI, [sabit V316 CI kaynağından](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/47939475564) alınan HTML'yi doğrulanmış tersinir yamayla üretir. Hem derleme girdisi hem APK içindeki HTML için beklenen değer 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc. Geçici checkout dışında sürüm dosyası veya Gradle bağımlılığı değişmez.
- Paket kimliği com.arenaforgepro.game.v317test ve kod 317; Fragment 1.2.1 denemesi. API 30 emülatörde ağ kapalı, iki ekran boyutunda iki ayrı başlatma. Yükleme ve hata örtüsü kabul edilmez; gerçek görüntüler ayrıca incelenecek. Google kimlik, misafir ilerleyişi, eğitim, fiziksel cihaz ve Play güncelleme ayrı doğrulanacak.
- Yalnız test kanıtı saklanır. APK/AAB dağıtımı, ana dal ve Play yüklemesi yok. Geri alma: bu CI eklemesini revert et.

## 48114955590 · İlk koşu
- Kaynak hash kontrolü, Fragment 1.0.0→1.2.1 çözümü ve gerçek :app:assembleDebug geçti. APK içindeki HTML SHA256 da tam `12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc`; paket `com.arenaforgepro.game.v317test`, kod 317. Bu, V317 uygulama derlemesi için kanıt; cihazda açılış sonucu değil.
- Android Emulator kurucusu `Error on ZipFile unknown archive` ile durdu. ADB'nin 5554 bağlantı reddi emülatör başlatılamadığı için; V317 kurulumu/çalıştırması gerçekleşmedi. Ekran görüntüsü yok. Aynı GitHub koşusunun başarısız işi temiz runner'da bir kez yeniden başlatıldı.
