# A08 Zincir Kıran — tam dokulu QA kabulü

Kullanıcının 8,5/10 yeterlilik eşiğiyle A08 ayrı QA adayına kabul edildi. Miğfer açısı bazı pozlarda kol yönünden farklıdır; küçük kusur olarak kaydedildi. Görsel puan öznel değerlendirme olup kusursuzluk veya ölçülmüş FPS iddiası değildir.

- Girdi A07: SHA256 7e56c43e68cd26dbf6b3a924a22e7594099a706eff7a0eb56e4e50da44f803dd.
- Çıktı A08: SHA256 038e12d08c865cf2885186336f5c85e32bc3d85b421dab33f82f9004beaba1e9. Yerel ikinci üretim aynı hash; ters yama ile byte-exact geri dönüş doğrulandı.
- Atlas SHA256 b9bca2f1f8360130bda0df93667f627c4d20d37ae638a4a9a16e2d488d609267; manifest c4c19cd75433d2ea39c2b126ff533c761b40fa11403065dc053b0bf116c604d7.
- Önceki 740 dost üst koridor özel 34 adım; yeni 800 rakip alt koridor özel 34, 800 rakip orta koridor normal/yürüyüş 159, 740 dost alt koridor portal kenarı ölüm 66. Toplam 293/293 eş motor adımı. Özel iki yönde 27 HP; normal 24+24 HP. Mezar oluştu ve temizlendi. JS/motor hatası 0.
- Tam dokulu çevrimdışı bot maçı: kontrollü başlangıç eli, 9 geçerli kart komutu, 1 A08; 59,4 oyun saniyesi, portal zaferi, 337 çizim kaydı, 5 durum (idle/walk/normal/special/hurt), JS/motor hatası 0.
- R1.2: ASSET-GATE, mevcut mesafeye bağlı yürüyüş fazı, gerçek temas zamanlaması, A/B ve geri dönüş. Kanca soketleri görsel tahmindir; bağımsız piksel ankraj ölçümü yapılmadı.
- Özel Drive Faz 28 / 04: A08_Nihai_QA.zip, 6.428.078 bayt, SHA256 d4887879d2afaac75f2e57d529b9ccccc34e88b4b79cc9eda2da4e739a1c54ac. Drive metadata ve ZIP CRC doğrulandı. Atlas, manifest, kurucu, test programları, izler ve ekranlar içerir.
- Kurulum: python build.py A07.html A08_Atlas.png manifest.json A08.html. Girdi ve çıktı hash'lerini yukarıdaki değerlerle karşılaştır.
- Sınırlar: seçili takım/koridor kombinasyonları, 740/800 çevrimdışı Canvas, gözlem kancaları/depolama shim'i. Fiziksel Android, WebGL, canlı PvP ve tüm permütasyonlar açık. Üretim HTML, önceki QA kurucuları, ana dal, ortak entegrasyon, Play ve canlı servis değiştirilmedi. Sıradaki A09.
