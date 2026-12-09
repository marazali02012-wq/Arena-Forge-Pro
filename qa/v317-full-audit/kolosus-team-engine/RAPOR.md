# H10 · İki rakip takıma ait gerçek minyonların vuruşu

Bekleyen kart komutu dört tarayıcı kontrolünden geldi. A koltukları V317'nin mevcut ally yolunu, B koltukları sağa aynalanarak mevcut enemy kart yolunu kullandı. Her B komutuna ayrı el ve enerji bağlandı; işlemden sonra orijinal yerel bağlam geri yüklendi. QA denemesinde otomatik bot kart kararı kapalıdır. Saldırı formülü, hasar, menzil ve mevcut Kolosus varlığı değiştirilmedi.

740×360 ve 800×360'ta dört kart girişi ve iki koridora ters yönlü çıkış doğrulandı. Gerçek motorun isabet hattı iki yönde de karşı tarafın canını düşürdü: 740'ta 5 ve 5; 800'de 12 ve 12. Değerler testte gelen karta göre farklı; denge ayarı değildir. Kendi tarafına doğrulanmış bir vuruş yok. Dört el/enerji ayrımı, bağlantı dönüşü ve tekrarlanan komut testleri de geçti. Sayfa hatası 0. İlk testte yerel enemy sayacı dört oyuncunun kartlarına ek başka bir konuşlanmayı da saydı. Kanıt için artık gerçek motorca çıkarılan, sahipliği etiketli birimler ve bu dört kartın ayrı sayacı kullanılıyor. Sonuç JSON'unda isabet, koltuk ve hasar değeri kayıtlıdır.

VURUS.webp gerçek oyun motorunun önce/sonra görüntüsüdür. Kolosus mevcut düşman tarafında kaldı; iki takıma karşı tarafsız boss, ortak boss canının gerçek vuruşlara bağlanması, takım sonu/ödül ve canlı oynanış henüz doğrulanmadı. Üretim HTML'i, Play, canlı ve 1v1 değiştirilmedi. Geri dönüş yalnız bu QA klasörünü kaldır.

Test: `node side-check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800.
