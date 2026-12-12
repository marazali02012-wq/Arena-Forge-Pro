# A07 Buz Elementali — tam dokulu QA kabulü

A07, kullanıcının 8,5/10 yeterlilik sınırıyla ayrı QA adayında kabul edildi. Küçük dört kareli yürüyüş tutukluğu kabul edildi; görsel puan öznel değerlendirmedir. Önceki azaltılmış doku testi nihai kabul değildi; bu kayıt tam dokulu denetimle onun açık kapısını kapatır.

- A06 girdi SHA256: ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604.
- A07 çıktı SHA256: 7e56c43e68cd26dbf6b3a924a22e7594099a706eff7a0eb56e4e50da44f803dd. İkinci yerel üretim aynı SHA256, geri dönüş bayt eş.
- Atlas SHA256 d918e15278fa6cd72037a899e8c4d12a97cf5d081ebedb7bf79115c5e18c3b12; manifest 7045e87ed299255fe131ee190cd4302587e6a27af9d4550e43488ba071726b1e; build.py 868c402eb42a5ae7458af0c4f53097abd29404a6a7f7d788515e5368b70b9803; draw.js 1c4d8f2716d345ae912d88d78cb26ca79d841f23c5d7b7db613dac884e54a95c.
- Tam dokulu kaynak testinde 740 dost üst koridor özel 32/32, 800 rakip orta koridor normal/yürüyüş 175/175, 800 rakip alt koridor ölüm 66/66; toplam 273/273 motor izi eş. Önceki 273 azaltılmış doku adımı ayrıca toplama katılmadı.
- Tam dokulu yerel bot maçı: kontrollü A07 başlangıç eli, 9 geçerli kart komutu, 1 A07, 57,9 oyun saniyesi, portal zaferi, 322 çizim kaydı ve 5 durum (idle/walk/normal/special/hurt), sıfır JS/motor hatası. Test gözlem kancaları ve depolama shim'i kullanıldı.
- Özel Drive Faz 28 / 04: A07_Nihai_QA.zip, 5.641.368 bayt, SHA256 cd613e277d6d124ab2323dd776dc507cc4f3e94d691680f15ffe62151b3143db. ZIP CRC, yerel paket ve Drive SHA256 eş. Atlas, manifest, kurucu, test kodu, izler ve ekranlar pakette. Kurulum: python build.py A06.html A07_Atlas.png manifest.json A07.html; girdi ve çıktı hash'leri yukarıda.
- R1.2: ASSET-GATE, mesafeye bağlı animasyon fazı, A/B, gerçek temas ve geri dönüş. Test ortamı bellek sorunu yükleme yöntemiyle giderildi; üretim motoru veya varlıkları sadeleştirilmedi.
- Sınırlar: seçili takım/koridor kombinasyonları, iki çözünürlük, çevrimdışı Canvas. Fiziksel Android, WebGL, canlı PvP ve tüm permütasyonlar doğrulanmadı. Üretim HTML, ana dal, ortak entegrasyon, Play ve canlı servis değiştirilmedi. Sıradaki A08 Zincir Kıran.
