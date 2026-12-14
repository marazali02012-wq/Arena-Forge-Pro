# V328 M10 + M34 + M59 — ayrı kaynak adayı

Aday SHA-256 `9e3423c1fe6e7d1419cdcd753ca012184bdeacae5e7d26db2e35c49c937814a6`, 121584428 bayt. Kaynak `af55c35500020bde51a38e9bae5d718d4b695f978a066132bdf9e56d6eabf8d8`. Dört benzersiz, çakışmayan bayt aralığı; üç değişen JavaScript bloğunun tamamı öncesi/sonrası parse edildi ve birebir geri alma doğrulandı. `node compose.cjs` exact özel kaynak stdin; `--emit` adayı stdout. Tam HTML veya özel görsel depoya eklenmedi.

- M10: eski özel toparlanma pozunu tutan Canvas CPU önbelleği; 4/4 açık bütçe, 12/12 sınır regresyonu. İki normal vuruş ve 39 bitmap üretimi aynı.
- M34: doğrulanmış isabet halkası genel render filtresince bastırılıyordu. 740/800, iki yön, üç koridor, 48 kontrollü olay; 24 doğru vuruşa mevcut halka, 24 geçersiz vuruşa sıfır. Aynalı ağ seri dönüşünde 24 doğru halka. Atış çizgisi atış anına bağlı kalır, hareketli hedefe taşınmadı; hasar, süre ve ağ biçimi değişmedi.
- M59: aynı simülasyon anında ikinci ekran projeksiyonu sonraki yürüyüşü ve efekt çıkışını etkiliyordu. 420 kontrollü karşılaştırmada sonraki normal çizimler aynı kaldı, önceki sapma en fazla 3,43 CSS px. Kalıcı ekran değişimi, gerçek Canvas/GL ve doğal maç ayrı.

Bu, ayrı kaynak bileşimidir; oynanabilir V328 ana HTML'sine/yayına alınmadı. Fiziksel Android ve gerçek maç kabulü yok. M03 çizim aynalaması ve M41 yoğun efekt sorunu beklemede; M06'nın söz konusu ayak kayması yanlış ölçümdü. Aktif oyun kuralları, ekonomi, atlaslar/efektler ve R4 korunur.
