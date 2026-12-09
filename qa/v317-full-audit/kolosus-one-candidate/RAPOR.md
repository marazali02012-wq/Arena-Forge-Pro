# Kolosus 2v2 · tek yeniden kurulabilir yerel QA adayı

Tarafsız boss hesaplaması, takım sonucu ve bağlantı dönüşü yamaları önce farklı test kopyalarındaydı. Bu iş, aktif daldaki doğrulanmış kaynakları ve yamaları sabit sırayla temiz bir kopyaya kurar. Girdi SHA256 farklıysa durur, mevcut çıktı dizinini veya kaynakları değiştirerek devam etmez. İki yeni kurulumun 25 dosyalık manifesti bayt bayt eşit: `72e9312a710c65d38dcc2ef143b753735c6d196ee4f841f796162cc5f0c12eb8`. Ayrı olumsuz sınama değiştirilmiş girdiyi reddetti ve var olan çıktı içeriğini korudu.

- 740×360 ve 800×360 tek adayda, exact `591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b` V317 motoru, dört ayrı Chromium oturumu. Gerçek kart hamlesi, Yer Sarsıntısı ve kontrollü +20,40832 can ile hasar 356,40832; ardından önce reddedilen SQLite yazımı, aynı karenin tekrarı, tek sonuç ve 4 koltuk kaydı.
- Kart kilidi kalktı, sonucu alan oyuncu otomatik bağlanınca aynı sonuç kaldı. 740'ta A, 800'de B; karşıt zafer/mağlubiyet. Sonraki kart ayrı röle kontrolünde bir kez işlendi. 0 sayfa hatası.
- [Savaş/sonuç kareleri](KANIT.webp) ve [ham birleşik bulgular](SONUC.json). Depodaki oyun, 1v1, APK/AAB, ekonomi ve canlı sunucu değişmedi.

Tekrar: `QA_WS_MODULE=<ws-modülü> CHROME=<Chromium-dosyası> bash verify.sh <exact-v317.html> <boş-çıktı-üst-dizini>`. Kurulum yalnız izole QA; gerçek dört insanın eşleşmesi, test hesabı kimliği, onaylı takım kuralı, gerçek ödül, fiziksel Android ve Play ayrı açık. Geri dönüş oluşturulan `candidate` kopyasını kaldırmaktır.
