# A10 Kırık Saat Efendisi — tam dokulu QA kabulü

A10, 8,5/10 yeterlilik eşiği kapsamında ayrı QA adayında kabul edildi. Puan görsel değerlendirmedir; dört kareli hareketlerin sınırlı akıcılığı kabul edilen kusurdur. Saat parçaları ve ayaksız süzülme korunur.

- A09 girdi SHA256: 3a0e1b150a166fd39b2d395ad2244480c2a2ff431bc8a94b723c862875e5ed6c.
- A10 çıktı SHA256: 433e2eea4767c9b3545e058cb6e9a85cd151f24e0f8adb3885191d10270e55c5. İkinci üretim cmp ile bayt eş, ters yama geri dönüşü bayt eş.
- Atlas SHA256 abf6dcac20f2a74dc3a2443026105a9973bfcc475f3fb8ecdec7fc5e4d72eb0a; manifest 22f522463eabe74cdc02120d505e9fd1b4d4c18df299d94dc138eb3edaff8aeb.
- Tam dokulu Canvas A/B: 740 dost üst özel 89, 800 rakip alt özel 89, 800 rakip orta normal/süzülme 157, 740 dost alt portal ölüm 66. Toplam 401/401 mekanik iz eş; normal 24+24 HP, ölüm/mezar oluşumu ve temizlenmesi eş. İki yönde saat alanı 2,6 sn ve aynı hedef durumları. Özel doğrudan hasar yok. Görsel konum ve animasyon denetimi mekanik eşliğin dışında.
- İlk adayda saat alanı kurulumu animasyonun son pozuna bağlanmamıştı. V2, gerçek alan kaydına aynı cast nesnesiyle bağlandı. Her iki takımda 14. kare alan mevcutken 5 kez çizildi. Normal saldırı mermi çıkış kaydına bağlı. Hover hesaplanan 9,95–10,78 px; bağımsız raster alt boşluk ölçülmedi.
- Tam dokulu çevrimdışı bot maçı: kontrollü başlangıç eli, 2 geçerli kart komutu, 1 A10, 39,6 oyun saniyesinde doğal portal mağlubiyeti, 19 çizim kaydı; idle/normal/hurt/special. Süzülme kontrollü A/B'de doğrulandı; doğal maçta görülmedi. JS/motor hatası 0. Gözlem kancaları, depolama shim'i ve test kart komutları testle sınırlı. İlk yükleme zaman aşımı tekrar denemede giderildi.
- R1.2: ASSET-GATE, mevcut hareket fazı, gerçek yetenek kaydı, A/B, geri dönüş. INERTIAL-BLEND bağımsız uygulanmadı; dört kareli animasyon korunuyor. Yeni mekanik kural veya bağımlılık yok.
- Özel Drive Faz 28 / 04: A10_Nihai_QA.zip, 6.845.560 bayt, SHA256 86c2a594520a72763ab1bd84d1ad66406f340481b96033c4ddcf54631d79cad7. Drive metadata ile yerel SHA256 ve ZIP CRC eş. Paket kurucu, çizici, atlas, manifest, test izleri ve ekranlar içerir.
- Kurulum: python build.py A09.html A10_Atlas.png manifest.json A10.html. Girdi/çıktı SHA256 değerlerini karşılaştır. Üretim HTML, ana dal, ortak entegrasyon, Play ve canlı servis değiştirilmedi. Fiziksel Android, WebGL, canlı PvP, tüm koridor/takım kombinasyonları ve gerçek cihaz performansı açık. Sıradaki A11 Donuk Mızrakçı.
