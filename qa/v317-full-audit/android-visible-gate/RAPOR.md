# V316 → V317 Android: eğitim düğmesi için gerçek ekran kapısı

Önceki [48397006483](../android-progressed-upgrade/CI-48397006483-SONUC.md) ölçümünde erişilebilirlik ağacı “AL VE SAVAŞA BAŞLA” düğmesini gösterdi ama ekran ana üsteydi. Düğme varmış gibi verilen dokunma eğitimi başlatmadı. Testi yeşil yapmak için kayıt, kaynak veya dokunma yolu değiştirilmez.

- Exact V316 ve V317 release biçimi, aynı emülatör test imzası. Android 11 ve 14 ayrı çalışır, 800×360; iki Android sürümünde gerçek görünüm karşılaştırılır. Emülatör fiziksel cihaz değildir.
- XML'de erişilebilir düğme bulunduğunda iki ekran (XML öncesi ve sonrası) ve ham XML kaydedilir. Son ekranın belirtilen düğme konumunda metin okunmadan dokunulmaz. Yanlış veya okuyamadığı karede OCR test sonucunu kapatır, başarı ilan etmez.
- Eski Android karesi / bildirilen merkez **320,166** reddedildi. Ayrı referans gerçek Android V317 karesinde görünür merkez **400,235** doğru okundu; aynı referans karesinde yanlış merkez **320,166** yine reddedildi. Bu, V316 penceresinin neden çizilmediğini tek başına kanıtlamaz.
- Dokunma yapılırsa gerçek V316 kart sürükleme, zafer, kalıcı ödül ve eğitim tamamlanması şarttır. Sadece sonra `install -r` ve iki soğuk açılış. Her koşuda WebView, ekran boyutu ve gözlem zamanları saklanır. Oturum/oyun kaydı enjeksiyonu veya V316 HTML değişimi yok. Kullanıcıya APK/AAB teslimi, imza, Play veya canlıya müdahale yok.
