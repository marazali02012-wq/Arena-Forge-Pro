# A09 Kırık Kuklacı — tam dokulu QA kabulü

Kullanıcının 8,5/10 yeterlilik sınırı kapsamında A09 ayrı QA adayına kabul edildi. Görsel puan öznel değerlendirmedir. Dört kareli hareketlerin sınırlı akıcılığı ve el soketi tahmini kabul edilen küçük kusurlardır.
- A08 girdi SHA256: 038e12d08c865cf2885186336f5c85e32bc3d85b421dab33f82f9004beaba1e9.
- A09 çıktı SHA256: 3a0e1b150a166fd39b2d395ad2244480c2a2ff431bc8a94b723c862875e5ed6c. İkinci yerel üretim cmp ile bayt eş; ters yama geri dönüşü bayt eş.
- Atlas SHA256 6aaa0cec103fa955cdcb5a960412a0f6a9104059976fa864e891b95fc2f759a2; manifest 838c0ba160f42f61a8a182ae70cf5b8b4ad9ef1b7b4302874c6fa7fb1c6fb83b.
- Önceki 740 dost üst koridor özel 32 adım; yeni 800 rakip alt özel 32, 800 rakip orta normal/yürüyüş 140, 740 dost alt portal ölüm 66. Toplam 270/270 mekanik iz eş; normal 21+21 HP, özel doğrudan hasar yok, 0,063 normalize konum çekme, 0,28 sn. Mezar oluşturuldu ve temizlendi. JS/motor hatası 0.
- Yeni ip gözleminde her iki yön 32 adım, çekme evresinde 16/16 çizim başlangıcı tanımlı el soketiyle 0 px fark. Uçuşun son kısmı eski motorun kırpılmış uçuş segmenti olduğu için elden ayrılıyor; tasarım korunur. Gerçek raster el koordinatı bağımsız ölçülmedi. Bu ek gözlem adımları mekanik A/B toplamına katılmadı.
- Tam dokulu çevrimdışı Canvas bot maçı, kontrollü başlangıç eli, 12 geçerli kart komutu, 1 A09, 66,6 oyun saniyesinde portal zaferi, 409 çizim kaydı, idle/walk/normal/special/hurt; JS/motor hatası 0. Depolama shim'i ve gözlem kancaları yalnız testte kullanıldı.
- R1.2 yöntemleri: ASSET-GATE, mevcut yürüyüş fazı, gerçek hasara bağlı poz, A/B, geri dönüş. Yeni bağımlılık veya mekanik kural yok.
- Özel Drive Faz 28 / 04: A09_Nihai_QA.zip, 9.211.207 bayt, SHA256 04390a4abd7db244784f85a6e8cbcfe910538cce69842ed0acc80d7016ec051a. Drive metadata ile yerel SHA256 ve ZIP CRC eş. Paket kurucu, çizici, atlas, manifest, test izleri ve ekranlar içerir.
- Kurulum: python build.py A08.html A09_Atlas.png manifest.json A09.html; girdi/çıktı SHA256 değerlerini karşılaştır. Üretim HTML, ana dal, ortak entegrasyon, Play ve canlı değiştirilmedi. Fiziksel Android, WebGL, PvP ve tüm takım/koridor kombinasyonları açık. Sıradaki A10 Kırık Saat Efendisi.
