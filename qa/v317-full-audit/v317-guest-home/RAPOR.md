# V317 misafir, ana üs ve kapatıp açma

- [48118125229](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48118125229) geçti. V317 exact HTML SHA256 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc, debug paket kodu 317. Native Android API 30 emülatör, ağ kapalı.
- 740×360'da ilk iki erişilebilirlik dökümü gelmedi; yeni okuyucu yeniden deneyerek gerçek ekranı aldı. 740×360 ve 800×360'da giriş görünür, gerçek misafir dokunuşu ana üsse ulaştı (2/2). Görsel kanıt V317-MISAFIR.webp: solda üs, sağda kapatıp açma sonrası giriş. Fatal AndroidRuntime satırı yok.
- Force-stop sonrası iki seferde de uygulama tekrar açıldı ama otomatik ana üs yerine giriş ekranı gösterdi. Misafir tekrar seçilince aynı ilerlemenin dönmesi bu testte ölçülmedi. Eğitim ekranı görünmedi; eğitim tamamlandı iddiası yok. Google hesabı ve gerçek cihaz test edilmedi.
- Play’e yükleme, AAB ve oyun kaynağı değişikliği yok. Sonraki Android adımı: yeniden misafir seçme ve gerçek yerel profil işaretiyle kalıcılığı doğrulama, sonra eğitim adımını ayrı izleme.
